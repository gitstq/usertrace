"""
Terminal output module for usertrace.

Provides ANSI color codes and formatted output for the terminal.
Pure ANSI implementation with no third-party dependencies.
Cross-platform compatible (detects Windows and enables ANSI support).
"""

import os
import sys
import time


# ============================================================
# ANSI Color Codes
# ============================================================

class Colors:
    """ANSI color code constants."""

    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    UNDERLINE = "\033[4m"

    # Foreground colors
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"
    GRAY = "\033[90m"

    # Background colors
    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_YELLOW = "\033[43m"
    BG_BLUE = "\033[44m"
    BG_MAGENTA = "\033[45m"
    BG_CYAN = "\033[46m"
    BG_WHITE = "\033[47m"


# Track whether color output is enabled
_color_enabled = True


def enable_colors(enabled=True):
    """
    Enable or disable colored output globally.

    Args:
        enabled: True to enable colors, False to disable.
    """
    global _color_enabled
    _color_enabled = enabled


def supports_color():
    """
    Check if the current terminal supports ANSI colors.

    Returns:
        bool: True if colors are supported.
    """
    if os.environ.get("NO_COLOR"):
        return False
    if os.environ.get("TERM") in ("dumb", ""):
        return False
    if sys.platform == "win32":
        return os.environ.get("ANSICON") is not None or \
               os.environ.get("WT_SESSION") is not None or \
               "256color" in os.environ.get("TERM", "")
    return True


def colorize(text, color_code):
    """
    Wrap text with an ANSI color code.

    Args:
        text: The text to colorize.
        color_code: ANSI color code string.

    Returns:
        str: Colorized text (or plain text if colors are disabled).
    """
    if not _color_enabled:
        return text
    return f"{color_code}{text}{Colors.RESET}"


def bold(text):
    """Return bold text."""
    return colorize(text, Colors.BOLD)


def red(text):
    """Return red text."""
    return colorize(text, Colors.RED)


def green(text):
    """Return green text."""
    return colorize(text, Colors.GREEN)


def yellow(text):
    """Return yellow text."""
    return colorize(text, Colors.YELLOW)


def blue(text):
    """Return blue text."""
    return colorize(text, Colors.BLUE)


def cyan(text):
    """Return cyan text."""
    return colorize(text, Colors.CYAN)


def magenta(text):
    """Return magenta text."""
    return colorize(text, Colors.MAGENTA)


def dim(text):
    """Return dimmed text."""
    return colorize(text, Colors.DIM)


def gray(text):
    """Return gray text."""
    return colorize(text, Colors.GRAY)


# ============================================================
# Status Icons
# ============================================================

ICON_FOUND = "\u2705"       # check mark
ICON_NOT_FOUND = "\u274c"   # cross mark
ICON_ERROR = "\u26a0\ufe0f"  # warning sign
ICON_PENDING = "\u23f3"     # hourglass
ICON_RUNNING = "\U0001f50d"  # magnifying glass


def status_icon(status):
    """
    Get a status icon for the given check status.

    Args:
        status: One of "found", "not_found", "error".

    Returns:
        str: Colored status icon string.
    """
    if status == "found":
        return green(ICON_FOUND)
    elif status == "not_found":
        return red(ICON_NOT_FOUND)
    elif status == "error":
        return yellow(ICON_ERROR)
    return dim(ICON_PENDING)


# ============================================================
# Progress Bar
# ============================================================

class ProgressBar:
    """
    A simple terminal progress bar.

    Args:
        total: Total number of items.
        width: Width of the progress bar in characters.
    """

    def __init__(self, total, width=40):
        self.total = total
        self.width = width
        self.completed = 0
        self.start_time = time.time()

    def update(self, completed=None):
        """
        Update the progress bar.

        Args:
            completed: Current number of completed items.
                       If None, increments by 1.
        """
        if completed is not None:
            self.completed = completed
        else:
            self.completed += 1

        ratio = self.completed / self.total if self.total > 0 else 0
        filled = int(self.width * ratio)
        empty = self.width - filled

        bar = colorize("\u2588" * filled, Colors.GREEN)
        bar += colorize("\u2591" * empty, Colors.GRAY)

        percent = f"{ratio * 100:.0f}%"
        elapsed = time.time() - self.start_time
        if self.completed > 0:
            eta = elapsed / self.completed * (self.total - self.completed)
            eta_str = f"ETA: {eta:.0f}s"
        else:
            eta_str = "ETA: --"

        line = f"\r  [{bar}] {percent} ({self.completed}/{self.total}) {eta_str}"
        sys.stdout.write(line)
        sys.stdout.flush()

        if self.completed >= self.total:
            sys.stdout.write("\n")

    def finish(self):
        """Mark the progress bar as complete."""
        self.update(self.total)


# ============================================================
# Table Output
# ============================================================

def print_table(results, username):
    """
    Print results in a formatted table.

    Args:
        results: List of result dicts from checker.
        username: The username that was checked.
    """
    # Header
    print()
    print(bold(f"  UserTrace Results for '{cyan(username)}'"))
    print(bold("  " + "=" * 60))
    print()

    # Column widths
    col_status = 4
    col_site = 22
    col_url = 40
    col_info = 20

    # Table header
    header = (
        f"  {'Status':<{col_status}}  "
        f"{'Site':<{col_site}}  "
        f"{'URL':<{col_url}}  "
        f"{'Info':<{col_info}}"
    )
    print(dim(header))
    print(dim("  " + "-" * (col_status + col_site + col_url + col_info + 12)))

    # Table rows
    for r in results:
        icon = status_icon(r["status"])
        site_name = r["site_name"][:col_site - 2]
        url = r["url"][:col_url - 2]

        if r["status"] == "found":
            info = green("FOUND")
        elif r["status"] == "not_found":
            info = dim("Not found")
        elif r["status"] == "error":
            error_msg = r.get("error", "Unknown") or "Unknown"
            info = yellow(error_msg[:col_info - 2])
        else:
            info = dim("Unknown")

        row = (
            f"  {icon}  "
            f"{site_name:<{col_site}}  "
            f"{dim(url):<{col_url}}  "
            f"{info:<{col_info}}"
        )
        print(row)

    print()


def print_summary(results, elapsed_time):
    """
    Print a summary of the check results.

    Args:
        results: List of result dicts from checker.
        elapsed_time: Total elapsed time in seconds.
    """
    found = sum(1 for r in results if r["status"] == "found")
    not_found = sum(1 for r in results if r["status"] == "not_found")
    errors = sum(1 for r in results if r["status"] == "error")
    total = len(results)

    print(bold("  " + "-" * 60))
    print(f"  {bold('Summary')}:")
    print(f"    Total sites checked: {bold(str(total))}")
    print(f"    {green('Found')}: {bold(str(found))}")
    print(f"    {red('Not found')}: {bold(str(not_found))}")
    if errors > 0:
        print(f"    {yellow('Errors')}: {bold(str(errors))}")
    print(f"    Time elapsed: {bold(f'{elapsed_time:.2f}s')}")
    print()

    if found > 0:
        print(bold(f"  Found on {found} platform(s):"))
        for r in results:
            if r["status"] == "found":
                print(f"    {green(ICON_FOUND)} {cyan(r['site_name'])}: {r['url']}")
        print()


def print_banner():
    """Print the usertrace banner."""
    banner = r"""
  ╔═══════════════════════════════════════════╗
  ║          _   _            ____  _         ║
  ║         | | | | ___  __ _| __ )(_) ___    ║
  ║         | |_| |/ _ \/ _` |  _ \| |/ _ \   ║
  ║         |  _  |  __/ (_| | |_) | |  __/   ║
  ║         |_| |_|\___|\__,_|____/|_|\___|   ║
  ║                                           ║
  ║   Lightweight Username Tracker v1.0.0     ║
  ╚═══════════════════════════════════════════╝
"""
    print(cyan(banner))
