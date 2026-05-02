"""
Proxy management module for usertrace.

Provides proxy configuration parsing and urllib opener setup.
"""

import urllib.request


def parse_proxy(proxy_url):
    """
    Parse a proxy URL and return a dict suitable for urllib.

    Args:
        proxy_url: Proxy URL string (e.g., 'http://127.0.0.1:8080',
                   'socks5://127.0.0.1:1080').

    Returns:
        dict: A dict with proxy handler configuration, or None if invalid.
    """
    if not proxy_url:
        return None

    # Normalize socks5h to socks5 (urllib uses socks5 handler)
    url_lower = proxy_url.lower()
    if url_lower.startswith("socks5://") or url_lower.startswith("socks5h://"):
        # SOCKS5 support requires PySocks; return None for zero-dependency mode
        # but still attempt to set up if available
        try:
            import socks  # noqa: F401
            # PySocks is available, can use socks5
            return {"type": "socks5", "url": proxy_url}
        except ImportError:
            print("Warning: SOCKS5 proxy requires 'PySocks' package. "
                  "Install with: pip install PySocks")
            return None

    if url_lower.startswith("http://") or url_lower.startswith("https://"):
        return {"type": "http", "url": proxy_url}

    # Default: treat as HTTP proxy
    return {"type": "http", "url": proxy_url}


def build_opener(proxy_config=None):
    """
    Build a urllib opener with optional proxy support.

    Args:
        proxy_config: Proxy configuration dict from parse_proxy(), or None.

    Returns:
        urllib.request.OpenerDirector: Configured opener.
    """
    handlers = []

    if proxy_config:
        if proxy_config["type"] == "socks5":
            try:
                import socks
                from sockshandler import SocksiPyHandler
                proxy_url = proxy_config["url"]
                # Parse socks5://host:port
                cleaned = proxy_url.replace("socks5h://", "").replace("socks5://", "")
                if ":" in cleaned:
                    host, port = cleaned.rsplit(":", 1)
                    port = int(port)
                else:
                    host = cleaned
                    port = 1080
                handlers.append(SocksiPyHandler(socks.SOCKS5, host, port))
            except ImportError:
                pass
        elif proxy_config["type"] == "http":
            handlers.append(urllib.request.ProxyHandler({
                "http": proxy_config["url"],
                "https": proxy_config["url"],
            }))

    if handlers:
        return urllib.request.build_opener(*handlers)
    return urllib.request.build_opener()
