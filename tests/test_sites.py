"""
Tests for the sites module.
"""

import unittest

from usertrace.sites import (
    SITES,
    get_all_sites,
    get_categories,
    get_site_count,
    get_sites_by_category,
    get_sites_by_tag,
    get_tags,
)


class TestSites(unittest.TestCase):
    """Test cases for the site database."""

    def test_site_count(self):
        """Verify that the database contains at least 50 sites."""
        count = get_site_count()
        self.assertGreaterEqual(count, 50,
                                f"Expected at least 50 sites, got {count}")

    def test_all_sites_have_required_fields(self):
        """Verify all sites have the required fields."""
        required_fields = ["name", "url", "check_type", "check_value", "category", "tags"]
        for key, site in SITES.items():
            for field in required_fields:
                self.assertIn(field, site,
                              f"Site '{key}' is missing required field '{field}'")

    def test_all_sites_have_username_placeholder(self):
        """Verify all site URLs contain the {username} placeholder."""
        for key, site in SITES.items():
            self.assertIn("{username}", site["url"],
                          f"Site '{key}' URL is missing {{username}} placeholder")

    def test_all_sites_have_valid_check_type(self):
        """Verify all sites use a valid check_type."""
        valid_types = ["status_code", "content", "header"]
        for key, site in SITES.items():
            self.assertIn(site["check_type"], valid_types,
                          f"Site '{key}' has invalid check_type: {site['check_type']}")

    def test_content_sites_have_check_mode(self):
        """Verify content-based sites have a check_mode field."""
        for key, site in SITES.items():
            if site["check_type"] == "content":
                self.assertIn("check_mode", site,
                              f"Content-based site '{key}' is missing check_mode")

    def test_all_categories_valid(self):
        """Verify all sites have a valid category."""
        valid_categories = {"social", "developer", "forum", "china", "other"}
        for key, site in SITES.items():
            self.assertIn(site["category"], valid_categories,
                          f"Site '{key}' has invalid category: {site['category']}")

    def test_get_all_sites(self):
        """Test get_all_sites returns the full database."""
        sites = get_all_sites()
        self.assertEqual(sites, SITES)

    def test_get_sites_by_category(self):
        """Test filtering by category."""
        social = get_sites_by_category("social")
        self.assertGreater(len(social), 0)
        for site in social.values():
            self.assertEqual(site["category"], "social")

    def test_get_sites_by_tag(self):
        """Test filtering by tag."""
        code_sites = get_sites_by_tag("code")
        self.assertGreater(len(code_sites), 0)
        for site in code_sites.values():
            self.assertIn("code", site["tags"])

    def test_get_categories(self):
        """Test get_categories returns a non-empty list."""
        cats = get_categories()
        self.assertIsInstance(cats, list)
        self.assertGreater(len(cats), 0)

    def test_get_tags(self):
        """Test get_tags returns a non-empty list."""
        tags = get_tags()
        self.assertIsInstance(tags, list)
        self.assertGreater(len(tags), 0)

    def test_no_duplicate_keys(self):
        """Verify there are no duplicate site keys."""
        self.assertEqual(len(SITES), len(set(SITES.keys())))

    def test_china_sites_present(self):
        """Verify Chinese platform sites are present."""
        expected_china = ["weibo", "zhihu", "bilibili", "douban", "csdn", "juejin", "gitee", "oschina"]
        for site_key in expected_china:
            self.assertIn(site_key, SITES,
                          f"Expected China site '{site_key}' not found in database")

    def test_social_sites_present(self):
        """Verify major social media sites are present."""
        expected_social = ["twitter", "instagram", "facebook", "reddit", "tiktok"]
        for site_key in expected_social:
            self.assertIn(site_key, SITES,
                          f"Expected social site '{site_key}' not found in database")

    def test_developer_sites_present(self):
        """Verify major developer sites are present."""
        expected_dev = ["github", "gitlab", "bitbucket", "stackoverflow", "npm"]
        for site_key in expected_dev:
            self.assertIn(site_key, SITES,
                          f"Expected developer site '{site_key}' not found in database")


if __name__ == "__main__":
    unittest.main()
