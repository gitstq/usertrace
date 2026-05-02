"""
Report generator module for usertrace.

Generates reports in JSON, CSV, and HTML formats.
"""

import csv
import io
import json
from datetime import datetime, timezone


def generate_json(results, username):
    """
    Generate a JSON report.

    Args:
        results: List of result dicts from checker.
        username: The username that was checked.

    Returns:
        str: JSON formatted string.
    """
    report = {
        "query": {
            "username": username,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "tool": "usertrace",
            "version": "1.0.0",
        },
        "summary": {
            "total": len(results),
            "found": sum(1 for r in results if r["status"] == "found"),
            "not_found": sum(1 for r in results if r["status"] == "not_found"),
            "errors": sum(1 for r in results if r["status"] == "error"),
        },
        "results": results,
    }
    return json.dumps(report, indent=2, ensure_ascii=False)


def generate_csv(results, username):
    """
    Generate a CSV report.

    Args:
        results: List of result dicts from checker.
        username: The username that was checked.

    Returns:
        str: CSV formatted string.
    """
    output = io.StringIO()
    writer = csv.writer(output)

    # Header row
    writer.writerow([
        "Site Key", "Site Name", "URL", "Status",
        "HTTP Status", "Error", "Category", "Tags",
    ])

    # Data rows
    for r in results:
        writer.writerow([
            r["site_key"],
            r["site_name"],
            r["url"],
            r["status"],
            r.get("http_status", ""),
            r.get("error", ""),
            r.get("category", ""),
            ",".join(r.get("tags", [])),
        ])

    return output.getvalue()


def generate_html(results, username):
    """
    Generate an HTML report with inline CSS styling.

    Args:
        results: List of result dicts from checker.
        username: The username that was checked.

    Returns:
        str: HTML formatted string.
    """
    found_count = sum(1 for r in results if r["status"] == "found")
    not_found_count = sum(1 for r in results if r["status"] == "not_found")
    error_count = sum(1 for r in results if r["status"] == "error")

    # Build result rows
    rows_html = ""
    for r in results:
        if r["status"] == "found":
            status_class = "status-found"
            status_text = "FOUND"
            icon = "&#9989;"
        elif r["status"] == "not_found":
            status_class = "status-not-found"
            status_text = "Not Found"
            icon = "&#10060;"
        else:
            status_class = "status-error"
            status_text = "Error"
            icon = "&#9888;&#65039;"

        error_info = ""
        if r.get("error"):
            error_info = f'<br><span class="error-detail">{r["error"]}</span>'

        http_info = ""
        if r.get("http_status"):
            http_info = f'<br><span class="http-code">HTTP {r["http_status"]}</span>'

        rows_html += f"""
        <tr>
            <td class="td-status {status_class}">{icon} {status_text}</td>
            <td class="td-site">{r["site_name"]}</td>
            <td class="td-url"><a href="{r['url']}" target="_blank">{r['url']}</a></td>
            <td class="td-info">{http_info}{error_info}</td>
            <td class="td-category">{r.get('category', '')}</td>
        </tr>"""

    # Build found sites list
    found_sites_html = ""
    for r in results:
        if r["status"] == "found":
            found_sites_html += f"""
            <div class="found-item">
                <span class="found-icon">&#9989;</span>
                <a href="{r['url']}" target="_blank" class="found-link">{r['site_name']}</a>
            </div>"""

    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>UserTrace Report - {username}</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto,
                         'Helvetica Neue', Arial, sans-serif;
            background: #0d1117;
            color: #c9d1d9;
            line-height: 1.6;
            padding: 20px;
        }}
        .container {{
            max-width: 1100px;
            margin: 0 auto;
        }}
        .header {{
            text-align: center;
            padding: 40px 20px;
            background: linear-gradient(135deg, #161b22 0%, #1a1f2e 100%);
            border-radius: 12px;
            border: 1px solid #30363d;
            margin-bottom: 24px;
        }}
        .header h1 {{
            font-size: 2em;
            color: #58a6ff;
            margin-bottom: 8px;
        }}
        .header .subtitle {{
            color: #8b949e;
            font-size: 0.95em;
        }}
        .header .username {{
            color: #f0f6fc;
            font-size: 1.3em;
            font-weight: 600;
            margin-top: 12px;
        }}
        .stats {{
            display: flex;
            gap: 16px;
            margin-bottom: 24px;
            flex-wrap: wrap;
        }}
        .stat-card {{
            flex: 1;
            min-width: 150px;
            background: #161b22;
            border: 1px solid #30363d;
            border-radius: 8px;
            padding: 20px;
            text-align: center;
        }}
        .stat-card .stat-number {{
            font-size: 2em;
            font-weight: 700;
        }}
        .stat-card .stat-label {{
            color: #8b949e;
            font-size: 0.85em;
            margin-top: 4px;
        }}
        .stat-found .stat-number {{ color: #3fb950; }}
        .stat-not-found .stat-number {{ color: #f85149; }}
        .stat-error .stat-number {{ color: #d29922; }}
        .stat-total .stat-number {{ color: #58a6ff; }}

        .section {{
            background: #161b22;
            border: 1px solid #30363d;
            border-radius: 8px;
            margin-bottom: 24px;
            overflow: hidden;
        }}
        .section-header {{
            padding: 16px 20px;
            border-bottom: 1px solid #30363d;
            font-weight: 600;
            font-size: 1.1em;
            color: #f0f6fc;
        }}
        .table-wrapper {{
            overflow-x: auto;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
        }}
        th {{
            background: #1c2129;
            padding: 12px 16px;
            text-align: left;
            font-weight: 600;
            color: #8b949e;
            font-size: 0.85em;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }}
        td {{
            padding: 10px 16px;
            border-top: 1px solid #21262d;
            font-size: 0.9em;
        }}
        tr:hover {{
            background: #1c2129;
        }}
        .td-status {{
            font-weight: 600;
            white-space: nowrap;
        }}
        .status-found {{ color: #3fb950; }}
        .status-not-found {{ color: #8b949e; }}
        .status-error {{ color: #d29922; }}
        .td-site {{
            font-weight: 500;
            color: #f0f6fc;
        }}
        .td-url a {{
            color: #58a6ff;
            text-decoration: none;
            word-break: break-all;
        }}
        .td-url a:hover {{
            text-decoration: underline;
        }}
        .error-detail {{
            color: #d29922;
            font-size: 0.8em;
        }}
        .http-code {{
            color: #8b949e;
            font-size: 0.8em;
        }}
        .td-category {{
            color: #8b949e;
        }}
        .found-list {{
            padding: 16px 20px;
        }}
        .found-item {{
            padding: 8px 0;
            border-bottom: 1px solid #21262d;
        }}
        .found-item:last-child {{
            border-bottom: none;
        }}
        .found-icon {{
            color: #3fb950;
            margin-right: 8px;
        }}
        .found-link {{
            color: #58a6ff;
            text-decoration: none;
            font-weight: 500;
        }}
        .found-link:hover {{
            text-decoration: underline;
        }}
        .footer {{
            text-align: center;
            padding: 20px;
            color: #484f58;
            font-size: 0.8em;
        }}
        @media (max-width: 768px) {{
            .stats {{
                flex-direction: column;
            }}
            .header h1 {{
                font-size: 1.5em;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>UserTrace Report</h1>
            <div class="subtitle">Cross-platform username detection report</div>
            <div class="username">@{username}</div>
            <div class="subtitle" style="margin-top: 8px;">Generated: {timestamp}</div>
        </div>

        <div class="stats">
            <div class="stat-card stat-total">
                <div class="stat-number">{len(results)}</div>
                <div class="stat-label">Total Checked</div>
            </div>
            <div class="stat-card stat-found">
                <div class="stat-number">{found_count}</div>
                <div class="stat-label">Found</div>
            </div>
            <div class="stat-card stat-not-found">
                <div class="stat-number">{not_found_count}</div>
                <div class="stat-label">Not Found</div>
            </div>
            <div class="stat-card stat-error">
                <div class="stat-number">{error_count}</div>
                <div class="stat-label">Errors</div>
            </div>
        </div>

        {"<div class='section'><div class='section-header'>Found Accounts</div><div class='found-list'>" + found_sites_html + "</div></div>" if found_count > 0 else ""}

        <div class="section">
            <div class="section-header">Detailed Results</div>
            <div class="table-wrapper">
                <table>
                    <thead>
                        <tr>
                            <th>Status</th>
                            <th>Site</th>
                            <th>URL</th>
                            <th>Info</th>
                            <th>Category</th>
                        </tr>
                    </thead>
                    <tbody>
                        {rows_html}
                    </tbody>
                </table>
            </div>
        </div>

        <div class="footer">
            Generated by <strong>UserTrace v1.0.0</strong> &mdash;
            Lightweight cross-platform username tracker
        </div>
    </div>
</body>
</html>"""
    return html


def save_report(content, filepath):
    """
    Save report content to a file.

    Args:
        content: The report content string.
        filepath: Output file path.
    """
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)


def get_report(format_type, results, username):
    """
    Generate a report in the specified format.

    Args:
        format_type: Output format - "json", "csv", or "html".
        results: List of result dicts from checker.
        username: The username that was checked.

    Returns:
        str: Report content string.

    Raises:
        ValueError: If the format is not supported.
    """
    format_type = format_type.lower()
    if format_type == "json":
        return generate_json(results, username)
    elif format_type == "csv":
        return generate_csv(results, username)
    elif format_type == "html":
        return generate_html(results, username)
    else:
        raise ValueError(
            f"Unsupported format: {format_type}. "
            f"Supported formats: json, csv, html"
        )
