"""
Core detection engine for usertrace.

Uses ThreadPoolExecutor + urllib.request for concurrent HTTP checks.
Zero third-party dependencies.
"""

import socket
import urllib.request
import urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Callable, Dict, List, Optional

from usertrace.proxy import build_opener, parse_proxy
from usertrace.utils import format_url

# Default HTTP request headers
DEFAULT_USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/120.0.0.0 Safari/537.36"
)


def check_single_site(
    site_key: str,
    site_config: dict,
    username: str,
    timeout: int = 10,
    user_agent: str = DEFAULT_USER_AGENT,
    proxy_config: Optional[dict] = None,
    retry_count: int = 1,
    on_progress: Optional[Callable] = None,
) -> dict:
    """
    Check a single site for the given username.

    Args:
        site_key: Unique identifier for the site.
        site_config: Site configuration dict from sites.py.
        username: Username to search for.
        timeout: Request timeout in seconds.
        user_agent: User-Agent header string.
        proxy_config: Proxy configuration dict, or None.
        retry_count: Number of retries on failure.
        on_progress: Optional callback(progress_dict) for progress updates.

    Returns:
        dict: Result with keys:
            - site_key: Site identifier
            - site_name: Display name
            - url: Checked URL
            - status: "found", "not_found", "error"
            - http_status: HTTP status code (or None)
            - error: Error message (or None)
            - category: Site category
            - tags: Site tags
    """
    url = format_url(site_config["url"], username)
    result = {
        "site_key": site_key,
        "site_name": site_config["name"],
        "url": url,
        "status": "error",
        "http_status": None,
        "error": None,
        "category": site_config.get("category", "other"),
        "tags": site_config.get("tags", []),
    }

    opener = build_opener(proxy_config)

    for attempt in range(retry_count + 1):
        try:
            request = urllib.request.Request(
                url,
                headers={"User-Agent": user_agent},
            )
            response = opener.open(request, timeout=timeout)
            http_status = response.getcode()
            body = response.read().decode("utf-8", errors="ignore")
            result["http_status"] = http_status

            check_type = site_config.get("check_type", "status_code")

            if check_type == "status_code":
                expected = site_config["check_value"]
                if http_status == expected:
                    result["status"] = "found"
                elif http_status in (301, 302, 303, 307, 308):
                    # Redirects often mean the user doesn't exist
                    result["status"] = "not_found"
                elif http_status == 404:
                    result["status"] = "not_found"
                else:
                    result["status"] = "not_found"

            elif check_type == "content":
                check_value = site_config["check_value"]
                check_mode = site_config.get("check_mode", "not_found")
                if check_value in body:
                    if check_mode == "not_found":
                        result["status"] = "not_found"
                    else:
                        result["status"] = "found"
                else:
                    if check_mode == "not_found":
                        result["status"] = "found"
                    else:
                        result["status"] = "not_found"

            elif check_type == "header":
                # Header-based check (reserved for future use)
                check_value = site_config["check_value"]
                headers = dict(response.headers)
                if check_value in str(headers):
                    result["status"] = "found"
                else:
                    result["status"] = "not_found"

            # Success - break out of retry loop
            break

        except urllib.error.HTTPError as e:
            result["http_status"] = e.code
            check_type = site_config.get("check_type", "status_code")

            if check_type == "status_code":
                expected = site_config["check_value"]
                if e.code == expected:
                    result["status"] = "found"
                elif e.code == 404:
                    result["status"] = "not_found"
                else:
                    result["status"] = "not_found"
            else:
                # For content-based checks, try to read the error body
                try:
                    body = e.read().decode("utf-8", errors="ignore")
                    check_value = site_config["check_value"]
                    check_mode = site_config.get("check_mode", "not_found")
                    if check_value in body:
                        if check_mode == "not_found":
                            result["status"] = "not_found"
                        else:
                            result["status"] = "found"
                    else:
                        if check_mode == "not_found":
                            result["status"] = "found"
                        else:
                            result["status"] = "not_found"
                except Exception:
                    result["status"] = "error"
                    result["error"] = f"HTTP {e.code}"
            break

        except urllib.error.URLError as e:
            if attempt < retry_count:
                continue
            if "timed out" in str(e.reason).lower():
                result["error"] = "Timeout"
            elif isinstance(e.reason, socket.gaierror):
                result["error"] = "DNS resolution failed"
            else:
                result["error"] = str(e.reason)[:100]
            break

        except socket.timeout:
            if attempt < retry_count:
                continue
            result["error"] = "Timeout"
            break

        except Exception as e:
            if attempt < retry_count:
                continue
            result["error"] = str(e)[:100]
            break

    if on_progress:
        on_progress(result)

    return result


def check_username(
    username: str,
    sites: dict,
    workers: int = 10,
    timeout: int = 10,
    timeout_found: int = 5,
    user_agent: str = DEFAULT_USER_AGENT,
    proxy_url: Optional[str] = None,
    retry_count: int = 1,
    on_progress: Optional[Callable] = None,
) -> List[dict]:
    """
    Check a username across multiple sites concurrently.

    Args:
        username: Username to search for.
        sites: Dict of site configurations {site_key: site_config}.
        workers: Number of concurrent workers.
        timeout: Request timeout in seconds for not-found checks.
        timeout_found: Request timeout for already-found accounts (faster).
        user_agent: User-Agent header string.
        proxy_url: Proxy URL string, or None.
        retry_count: Number of retries on failure.
        on_progress: Optional callback(result_dict) for each completed check.

    Returns:
        list: List of result dicts from check_single_site.
    """
    proxy_config = parse_proxy(proxy_url)
    results = []

    with ThreadPoolExecutor(max_workers=workers) as executor:
        future_to_site = {}
        for site_key, site_config in sites.items():
            future = executor.submit(
                check_single_site,
                site_key=site_key,
                site_config=site_config,
                username=username,
                timeout=timeout,
                user_agent=user_agent,
                proxy_config=proxy_config,
                retry_count=retry_count,
                on_progress=on_progress,
            )
            future_to_site[future] = site_key

        for future in as_completed(future_to_site):
            try:
                result = future.result()
                results.append(result)
            except Exception as e:
                site_key = future_to_site[future]
                results.append({
                    "site_key": site_key,
                    "site_name": sites[site_key].get("name", site_key),
                    "url": format_url(sites[site_key]["url"], username),
                    "status": "error",
                    "http_status": None,
                    "error": str(e)[:100],
                    "category": sites[site_key].get("category", "other"),
                    "tags": sites[site_key].get("tags", []),
                })

    # Sort results by site_key for consistent output
    results.sort(key=lambda r: r["site_key"])
    return results
