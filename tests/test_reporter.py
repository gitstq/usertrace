"""
Tests for the reporter module.
"""

import json
import os
import tempfile
import unittest

from usertrace.reporter import (
    generate_csv,
    generate_html,
    generate_json,
    get_report,
    save_report,
)


class SampleResultsMixin:
    """Mixin providing sample results for testing."""

    def setUp(self):
        self.username = "testuser"
        self.results = [
            {
                "site_key": "github",
                "site_name": "GitHub",
                "url": "https://github.com/testuser",
                "status": "found",
                "http_status": 200,
                "error": None,
                "category": "developer",
                "tags": ["code"],
            },
            {
                "site_key": "twitter",
                "site_name": "Twitter/X",
                "url": "https://x.com/testuser",
                "status": "not_found",
                "http_status": 404,
                "error": None,
                "category": "social",
                "tags": ["social"],
            },
            {
                "site_key": "reddit",
                "site_name": "Reddit",
                "url": "https://www.reddit.com/user/testuser",
                "status": "error",
                "http_status": None,
                "error": "Timeout",
                "category": "social",
                "tags": ["social", "forum"],
            },
        ]


class TestGenerateJSON(SampleResultsMixin, unittest.TestCase):
    """Test cases for JSON report generation."""

    def test_json_is_valid(self):
        """Test that generated JSON is valid."""
        output = generate_json(self.results, self.username)
        data = json.loads(output)
        self.assertIsInstance(data, dict)

    def test_json_has_query_section(self):
        """Test that JSON report has query metadata."""
        output = generate_json(self.results, self.username)
        data = json.loads(output)
        self.assertIn("query", data)
        self.assertEqual(data["query"]["username"], self.username)
        self.assertIn("timestamp", data["query"])
        self.assertEqual(data["query"]["tool"], "usertrace")

    def test_json_has_summary(self):
        """Test that JSON report has correct summary counts."""
        output = generate_json(self.results, self.username)
        data = json.loads(output)
        self.assertEqual(data["summary"]["total"], 3)
        self.assertEqual(data["summary"]["found"], 1)
        self.assertEqual(data["summary"]["not_found"], 1)
        self.assertEqual(data["summary"]["errors"], 1)

    def test_json_has_results(self):
        """Test that JSON report contains all results."""
        output = generate_json(self.results, self.username)
        data = json.loads(output)
        self.assertEqual(len(data["results"]), 3)


class TestGenerateCSV(SampleResultsMixin, unittest.TestCase):
    """Test cases for CSV report generation."""

    def test_csv_has_header(self):
        """Test that CSV has a header row."""
        output = generate_csv(self.results, self.username)
        lines = output.strip().split("\n")
        self.assertIn("Site Key", lines[0])
        self.assertIn("Site Name", lines[0])
        self.assertIn("URL", lines[0])
        self.assertIn("Status", lines[0])

    def test_csv_has_data_rows(self):
        """Test that CSV has correct number of data rows."""
        output = generate_csv(self.results, self.username)
        lines = output.strip().split("\n")
        # Header + 3 data rows
        self.assertEqual(len(lines), 4)

    def test_csv_contains_site_names(self):
        """Test that CSV contains site names."""
        output = generate_csv(self.results, self.username)
        self.assertIn("GitHub", output)
        self.assertIn("Twitter/X", output)
        self.assertIn("Reddit", output)


class TestGenerateHTML(SampleResultsMixin, unittest.TestCase):
    """Test cases for HTML report generation."""

    def test_html_has_doctype(self):
        """Test that HTML starts with DOCTYPE."""
        output = generate_html(self.results, self.username)
        self.assertTrue(output.strip().startswith("<!DOCTYPE html>"))

    def test_html_has_username(self):
        """Test that HTML contains the username."""
        output = generate_html(self.results, self.username)
        self.assertIn("testuser", output)

    def test_html_has_site_names(self):
        """Test that HTML contains site names."""
        output = generate_html(self.results, self.username)
        self.assertIn("GitHub", output)
        self.assertIn("Twitter/X", output)
        self.assertIn("Reddit", output)

    def test_html_has_inline_css(self):
        """Test that HTML has inline CSS."""
        output = generate_html(self.results, self.username)
        self.assertIn("<style>", output)

    def test_html_has_table(self):
        """Test that HTML has a results table."""
        output = generate_html(self.results, self.username)
        self.assertIn("<table>", output)
        self.assertIn("</table>", output)

    def test_html_utf8(self):
        """Test that HTML declares UTF-8 encoding."""
        output = generate_html(self.results, self.username)
        self.assertIn("UTF-8", output)


class TestGetReport(unittest.TestCase):
    """Test cases for the get_report function."""

    def setUp(self):
        self.results = [
            {
                "site_key": "test",
                "site_name": "Test",
                "url": "https://test.com/testuser",
                "status": "found",
                "http_status": 200,
                "error": None,
                "category": "other",
                "tags": [],
            }
        ]

    def test_json_format(self):
        """Test JSON format output."""
        output = get_report("json", self.results, "testuser")
        data = json.loads(output)
        self.assertIsInstance(data, dict)

    def test_csv_format(self):
        """Test CSV format output."""
        output = get_report("csv", self.results, "testuser")
        self.assertIsInstance(output, str)
        self.assertIn("Site Key", output)

    def test_html_format(self):
        """Test HTML format output."""
        output = get_report("html", self.results, "testuser")
        self.assertIn("<!DOCTYPE html>", output)

    def test_invalid_format_raises(self):
        """Test that invalid format raises ValueError."""
        with self.assertRaises(ValueError):
            get_report("xml", self.results, "testuser")


class TestSaveReport(unittest.TestCase):
    """Test cases for the save_report function."""

    def test_save_creates_file(self):
        """Test that save_report creates a file."""
        content = "test content"
        with tempfile.NamedTemporaryFile(mode="w", suffix=".txt",
                                         delete=False) as f:
            filepath = f.name

        try:
            save_report(content, filepath)
            with open(filepath, "r") as f:
                self.assertEqual(f.read(), "test content")
        finally:
            os.unlink(filepath)

    def test_save_utf8(self):
        """Test that save_report handles UTF-8 content."""
        content = "test - 中文测试"
        with tempfile.NamedTemporaryFile(mode="w", suffix=".txt",
                                         delete=False) as f:
            filepath = f.name

        try:
            save_report(content, filepath)
            with open(filepath, "r", encoding="utf-8") as f:
                self.assertEqual(f.read(), "test - 中文测试")
        finally:
            os.unlink(filepath)


if __name__ == "__main__":
    unittest.main()
