"""
Utility functions for usertrace.
"""

import re


def is_valid_username(username):
    """
    Check if the given username is valid.

    A valid username should:
    - Be 1-39 characters long
    - Contain only alphanumeric characters, hyphens, and underscores
    - Not start or end with a hyphen

    Args:
        username: The username string to validate.

    Returns:
        bool: True if the username is valid, False otherwise.
    """
    if not username or len(username) > 39 or len(username) < 1:
        return False
    pattern = r'^[a-zA-Z0-9]([a-zA-Z0-9_-]*[a-zA-Z0-9])?$'
    return bool(re.match(pattern, username))


def format_url(url_template, username):
    """
    Format a URL template with the given username.

    Args:
        url_template: URL string containing {username} placeholder.
        username: The username to insert.

    Returns:
        str: The formatted URL.
    """
    return url_template.format(username=username)


def truncate_text(text, max_length=80):
    """
    Truncate text to a maximum length, appending '...' if truncated.

    Args:
        text: The text to truncate.
        max_length: Maximum length of the output string.

    Returns:
        str: The truncated text.
    """
    if len(text) <= max_length:
        return text
    return text[: max_length - 3] + "..."


def safe_filename(username):
    """
    Convert a username to a safe filename string.

    Args:
        username: The username to convert.

    Returns:
        str: A filesystem-safe string.
    """
    return re.sub(r'[^\w\-_.]', '_', username)
