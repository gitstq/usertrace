"""
Tests for the checker module.
"""

import unittest
from unittest.mock import patch, MagicMock

from usertrace.checker import check_single_site, check_username


class TestCheckSingleSite(unittest.TestCase):
    """Test cases for the single site checker."""

    def _make_site(self, check_type="status_code", check_value=200,
                   check_mode=None):
        """Create a minimal site config for testing."""
        config = {
            "name": "TestSite",
            "url": "https://example.com/{username}",
            "check_type": check_type,
            "check_value": check_value,
            "category": "other",
            "tags": ["test"],
        }
        if check_mode is not None:
            config["check_mode"] = check_mode
        return config

    @patch("usertrace.checker.build_opener")
    def test_status_code_found(self, mock_opener):
        """Test status_code check when user is found (200)."""
        mock_response = MagicMock()
        mock_response.getcode.return_value = 200
        mock_response.read.return_value = b"User profile page"
        mock_response.headers = {}

        mock_open = MagicMock(return_value=mock_response)
        mock_opener.return_value.open = mock_open

        site = self._make_site()
        result = check_single_site("test", site, "testuser", timeout=5)

        self.assertEqual(result["status"], "found")
        self.assertEqual(result["http_status"], 200)

    @patch("usertrace.checker.build_opener")
    def test_status_code_not_found_404(self, mock_opener):
        """Test status_code check when user is not found (404)."""
        mock_open = MagicMock()
        mock_open.side_effect = Exception("HTTP Error 404")
        # We need to simulate HTTPError properly
        from urllib.error import HTTPError
        mock_resp = MagicMock()
        mock_resp.code = 404
        mock_resp.read.return_value = b"Not found"
        mock_open.side_effect = HTTPError(
            "https://example.com/testuser", 404, "Not Found", {}, mock_resp
        )
        mock_opener.return_value.open = mock_open

        site = self._make_site()
        result = check_single_site("test", site, "testuser", timeout=5)

        self.assertEqual(result["status"], "not_found")
        self.assertEqual(result["http_status"], 404)

    @patch("usertrace.checker.build_opener")
    def test_content_check_not_found(self, mock_opener):
        """Test content check with not_found mode."""
        mock_response = MagicMock()
        mock_response.getcode.return_value = 200
        mock_response.read.return_value = b"This account doesn't exist"
        mock_response.headers = {}

        mock_open = MagicMock(return_value=mock_response)
        mock_opener.return_value.open = mock_open

        site = self._make_site(
            check_type="content",
            check_value="This account doesn't exist",
            check_mode="not_found",
        )
        result = check_single_site("test", site, "testuser", timeout=5)

        self.assertEqual(result["status"], "not_found")

    @patch("usertrace.checker.build_opener")
    def test_content_check_found(self, mock_opener):
        """Test content check with not_found mode when user exists."""
        mock_response = MagicMock()
        mock_response.getcode.return_value = 200
        mock_response.read.return_value = b"Welcome to the profile of testuser"
        mock_response.headers = {}

        mock_open = MagicMock(return_value=mock_response)
        mock_opener.return_value.open = mock_open

        site = self._make_site(
            check_type="content",
            check_value="This account doesn't exist",
            check_mode="not_found",
        )
        result = check_single_site("test", site, "testuser", timeout=5)

        self.assertEqual(result["status"], "found")

    @patch("usertrace.checker.build_opener")
    def test_error_handling_timeout(self, mock_opener):
        """Test error handling on timeout."""
        import socket
        mock_open = MagicMock(side_effect=socket.timeout("timed out"))
        mock_opener.return_value.open = mock_open

        site = self._make_site()
        result = check_single_site("test", site, "testuser", timeout=1, retry_count=0)

        self.assertEqual(result["status"], "error")
        self.assertEqual(result["error"], "Timeout")

    def test_result_structure(self):
        """Test that result dict has all expected keys."""
        expected_keys = {
            "site_key", "site_name", "url", "status",
            "http_status", "error", "category", "tags",
        }

        site = self._make_site()
        # Use a mock that raises to quickly get a result
        with patch("usertrace.checker.build_opener") as mock_opener:
            import socket
            mock_open = MagicMock(side_effect=socket.timeout("timed out"))
            mock_opener.return_value.open = mock_open

            result = check_single_site("test", site, "testuser", timeout=1, retry_count=0)

        self.assertEqual(set(result.keys()), expected_keys)


class TestCheckUsername(unittest.TestCase):
    """Test cases for the multi-site checker."""

    def test_check_username_returns_list(self):
        """Test that check_username returns a list."""
        sites = {
            "site1": {
                "name": "Site1",
                "url": "https://example1.com/{username}",
                "check_type": "status_code",
                "check_value": 200,
                "category": "other",
                "tags": [],
            },
            "site2": {
                "name": "Site2",
                "url": "https://example2.com/{username}",
                "check_type": "status_code",
                "check_value": 200,
                "category": "other",
                "tags": [],
            },
        }

        with patch("usertrace.checker.check_single_site") as mock_check:
            mock_check.return_value = {
                "site_key": "site1",
                "site_name": "Site1",
                "url": "https://example1.com/testuser",
                "status": "found",
                "http_status": 200,
                "error": None,
                "category": "other",
                "tags": [],
            }

            results = check_username("testuser", sites, workers=2, timeout=5)

        self.assertIsInstance(results, list)
        self.assertEqual(len(results), 2)

    def test_check_username_sorted(self):
        """Test that results are sorted by site_key."""
        sites = {
            "zebra": {
                "name": "Zebra",
                "url": "https://zebra.com/{username}",
                "check_type": "status_code",
                "check_value": 200,
                "category": "other",
                "tags": [],
            },
            "alpha": {
                "name": "Alpha",
                "url": "https://alpha.com/{username}",
                "check_type": "status_code",
                "check_value": 200,
                "category": "other",
                "tags": [],
            },
        }

        with patch("usertrace.checker.check_single_site") as mock_check:
            mock_check.return_value = {
                "site_key": "test",
                "site_name": "Test",
                "url": "https://test.com/testuser",
                "status": "found",
                "http_status": 200,
                "error": None,
                "category": "other",
                "tags": [],
            }

            results = check_username("testuser", sites, workers=2, timeout=5)

        keys = [r["site_key"] for r in results]
        self.assertEqual(keys, sorted(keys))


if __name__ == "__main__":
    unittest.main()
