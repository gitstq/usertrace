"""
Command-line interface for usertrace.

Usage:
    usertrace <username> [options]
"""

import argparse
import sys
import time
import threading

from usertrace import __version__
from usertrace.checker import check_username
from usertrace.reporter import get_report, save_report
from usertrace.sites import (
    get_all_sites,
    get_categories,
    get_sites_by_category,
    get_sites_by_tag,
    get_site_count,
    get_tags,
)
from usertrace.terminal import (
    ProgressBar,
    enable_colors,
    print_banner,
    print_summary,
    print_table,
    supports_color,
)
from usertrace.utils import is_valid_username


def build_parser():
    """
    Build and return the argument parser.

    Returns:
        argparse.ArgumentParser: Configured argument parser.
    """
    parser = argparse.ArgumentParser(
        prog="usertrace",
        description="Lightweight cross-platform username tracker. "
                    "Detects whether a username exists on multiple websites.",
        epilog="Examples:\n"
               "  usertrace johndoe\n"
               "  usertrace johndoe --output json\n"
               "  usertrace johndoe --category social --workers 5\n"
               "  usertrace johndoe --output html --output-file report.html\n",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    parser.add_argument(
        "username",
        nargs="?",
        help="Username to search for",
    )

    parser.add_argument(
        "--timeout",
        type=int,
        default=10,
        metavar="SECONDS",
        help="Request timeout in seconds (default: 10)",
    )

    parser.add_argument(
        "--workers",
        type=int,
        default=10,
        metavar="NUMBER",
        help="Number of concurrent workers (default: 10)",
    )

    parser.add_argument(
        "--proxy",
        type=str,
        default=None,
        metavar="URL",
        help="Proxy URL (e.g., http://127.0.0.1:8080, socks5://127.0.0.1:1080)",
    )

    parser.add_argument(
        "--category",
        type=str,
        default=None,
        metavar="CATEGORY",
        help="Filter by category (social/developer/forum/china/other)",
    )

    parser.add_argument(
        "--tag",
        type=str,
        default=None,
        metavar="TAG",
        help="Filter by tag",
    )

    parser.add_argument(
        "--output",
        type=str,
        default="table",
        metavar="FORMAT",
        choices=["table", "json", "csv", "html"],
        help="Output format: table, json, csv, html (default: table)",
    )

    parser.add_argument(
        "--output-file",
        type=str,
        default=None,
        metavar="PATH",
        help="Save output to file",
    )

    parser.add_argument(
        "--no-color",
        action="store_true",
        default=False,
        help="Disable colored output",
    )

    parser.add_argument(
        "--timeout-found",
        type=int,
        default=5,
        metavar="SECONDS",
        help="Timeout for already-found account checks (default: 5)",
    )

    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        default=False,
        help="Verbose output",
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"usertrace {__version__}",
    )

    parser.add_argument(
        "--list-sites",
        action="store_true",
        default=False,
        help="List all supported sites and exit",
    )

    parser.add_argument(
        "--list-categories",
        action="store_true",
        default=False,
        help="List all categories and exit",
    )

    parser.add_argument(
        "--list-tags",
        action="store_true",
        default=False,
        help="List all tags and exit",
    )

    parser.add_argument(
        "--retry",
        type=int,
        default=1,
        metavar="COUNT",
        help="Number of retries on failure (default: 1)",
    )

    return parser


def list_sites():
    """Print all supported sites and exit."""
    sites = get_all_sites()
    categories = {}

    for key, site in sites.items():
        cat = site.get("category", "other")
        if cat not in categories:
            categories[cat] = []
        categories[cat].append((key, site))

    for cat in sorted(categories.keys()):
        print(f"\n  [{cat.upper()}]")
        for key, site in sorted(categories[cat], key=lambda x: x[0]):
            print(f"    {key:20s} {site['name']}")

    print(f"\n  Total: {len(sites)} sites\n")


def list_categories():
    """Print all categories and exit."""
    cats = get_categories()
    print("\n  Available categories:")
    for cat in cats:
        print(f"    - {cat}")
    print()


def list_tags():
    """Print all tags and exit."""
    tags = get_tags()
    print("\n  Available tags:")
    for tag in tags:
        print(f"    - {tag}")
    print()


def main():
    """Main entry point for the CLI."""
    parser = build_parser()
    args = parser.parse_args()

    # Handle color settings
    if args.no_color:
        enable_colors(False)
    elif not supports_color():
        enable_colors(False)

    # Handle list commands
    if args.list_sites:
        list_sites()
        return 0

    if args.list_categories:
        list_categories()
        return 0

    if args.list_tags:
        list_tags()
        return 0

    # Validate username
    if not args.username:
        parser.print_help()
        print("\n  Error: Username is required.\n")
        return 1

    username = args.username.strip()

    if not is_valid_username(username):
        print(f"\n  Error: Invalid username '{username}'.")
        print("  Usernames must be 1-39 characters and contain only")
        print("  alphanumeric characters, hyphens, and underscores.\n")
        return 1

    # Select sites to check
    if args.category:
        sites = get_sites_by_category(args.category)
        if not sites:
            print(f"\n  Error: No sites found for category '{args.category}'.")
            print("  Use --list-categories to see available categories.\n")
            return 1
    elif args.tag:
        sites = get_sites_by_tag(args.tag)
        if not sites:
            print(f"\n  Error: No sites found for tag '{args.tag}'.")
            print("  Use --list-tags to see available tags.\n")
            return 1
    else:
        sites = get_all_sites()

    # Print banner
    print_banner()

    # Print scan info
    print(f"  Target: {username}")
    print(f"  Sites:  {len(sites)}")
    if args.category:
        print(f"  Filter: category={args.category}")
    elif args.tag:
        print(f"  Filter: tag={args.tag}")
    print(f"  Workers: {args.workers}")
    print(f"  Timeout: {args.timeout}s")
    if args.proxy:
        print(f"  Proxy:  {args.proxy}")
    print()

    # Progress tracking
    progress_bar = ProgressBar(len(sites))
    progress_lock = threading.Lock()
    completed_count = [0]

    def on_progress(result):
        """Callback for each completed site check."""
        with progress_lock:
            completed_count[0] += 1
            progress_bar.update(completed_count[0])

    # Run the checks
    start_time = time.time()

    try:
        results = check_username(
            username=username,
            sites=sites,
            workers=args.workers,
            timeout=args.timeout,
            timeout_found=args.timeout_found,
            proxy_url=args.proxy,
            retry_count=args.retry,
            on_progress=on_progress,
        )
    except KeyboardInterrupt:
        print("\n\n  Interrupted by user.\n")
        return 130

    elapsed = time.time() - start_time

    # Output results
    if args.output == "table":
        print_table(results, username)
        print_summary(results, elapsed)
    else:
        # Machine-readable output
        try:
            report = get_report(args.output, results, username)
        except ValueError as e:
            print(f"\n  Error: {e}\n")
            return 1

        if args.output_file:
            save_report(report, args.output_file)
            print(f"\n  Report saved to: {args.output_file}\n")
        else:
            print(report)

        # Also print a brief summary to terminal
        found = sum(1 for r in results if r["status"] == "found")
        errors = sum(1 for r in results if r["status"] == "error")
        print(f"\n  Done. Found: {found}, Errors: {errors}, Time: {elapsed:.2f}s\n")

    return 0


if __name__ == "__main__":
    sys.exit(main())
