"""
Site database for usertrace.

Contains 50+ popular websites for username detection.
Each site entry defines how to check if a username exists.

Site fields:
    name: Display name of the site
    url: URL template with {username} placeholder
    check_type: Detection method - "status_code", "content", or "header"
    check_value: Expected value for the check
        - For status_code: expected HTTP status code when user EXISTS
        - For content: string to search in response body
    check_mode: (for content type only)
        - "not_found": if check_value is found, user does NOT exist
        - "found": if check_value is found, user EXISTS
    category: Site category for filtering
    tags: List of tags for filtering
"""

SITES = {
    # ================================================================
    # Social Media
    # ================================================================
    "twitter": {
        "name": "Twitter/X",
        "url": "https://x.com/{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "social",
        "tags": ["social", "microblog"],
    },
    "instagram": {
        "name": "Instagram",
        "url": "https://www.instagram.com/{username}/",
        "check_type": "content",
        "check_value": "Sorry, this page isn't available",
        "check_mode": "not_found",
        "category": "social",
        "tags": ["social", "photo"],
    },
    "facebook": {
        "name": "Facebook",
        "url": "https://www.facebook.com/{username}",
        "check_type": "content",
        "check_value": "This isn't available on Facebook",
        "check_mode": "not_found",
        "category": "social",
        "tags": ["social"],
    },
    "reddit": {
        "name": "Reddit",
        "url": "https://www.reddit.com/user/{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "social",
        "tags": ["social", "forum"],
    },
    "tiktok": {
        "name": "TikTok",
        "url": "https://www.tiktok.com/@{username}",
        "check_type": "content",
        "check_value": "Couldn't find this account",
        "check_mode": "not_found",
        "category": "social",
        "tags": ["social", "video"],
    },
    "linkedin": {
        "name": "LinkedIn",
        "url": "https://www.linkedin.com/in/{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "social",
        "tags": ["social", "professional"],
    },
    "pinterest": {
        "name": "Pinterest",
        "url": "https://www.pinterest.com/{username}/",
        "check_type": "status_code",
        "check_value": 200,
        "category": "social",
        "tags": ["social", "photo"],
    },
    "tumblr": {
        "name": "Tumblr",
        "url": "https://{username}.tumblr.com/",
        "check_type": "status_code",
        "check_value": 200,
        "category": "social",
        "tags": ["social", "blog"],
    },
    "mastodon": {
        "name": "Mastodon",
        "url": "https://mastodon.social/@{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "social",
        "tags": ["social", "microblog"],
    },
    "threads": {
        "name": "Threads",
        "url": "https://www.threads.net/@{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "social",
        "tags": ["social", "microblog"],
    },

    # ================================================================
    # Developer Platforms
    # ================================================================
    "github": {
        "name": "GitHub",
        "url": "https://github.com/{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "developer",
        "tags": ["code", "developer"],
    },
    "gitlab": {
        "name": "GitLab",
        "url": "https://gitlab.com/{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "developer",
        "tags": ["code", "developer"],
    },
    "bitbucket": {
        "name": "Bitbucket",
        "url": "https://bitbucket.org/{username}/",
        "check_type": "status_code",
        "check_value": 200,
        "category": "developer",
        "tags": ["code", "developer"],
    },
    "stackoverflow": {
        "name": "Stack Overflow",
        "url": "https://stackoverflow.com/users/?q={username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "developer",
        "tags": ["code", "qa"],
    },
    "devto": {
        "name": "Dev.to",
        "url": "https://dev.to/{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "developer",
        "tags": ["code", "blog"],
    },
    "hackernews": {
        "name": "Hacker News",
        "url": "https://news.ycombinator.com/user?id={username}",
        "check_type": "content",
        "check_value": "No such user",
        "check_mode": "not_found",
        "category": "developer",
        "tags": ["code", "news"],
    },
    "npm": {
        "name": "npm",
        "url": "https://www.npmjs.com/~{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "developer",
        "tags": ["code", "package"],
    },
    "pypi": {
        "name": "PyPI",
        "url": "https://pypi.org/user/{username}/",
        "check_type": "status_code",
        "check_value": 200,
        "category": "developer",
        "tags": ["code", "package"],
    },
    "dockerhub": {
        "name": "Docker Hub",
        "url": "https://hub.docker.com/u/{username}/",
        "check_type": "status_code",
        "check_value": 200,
        "category": "developer",
        "tags": ["code", "docker"],
    },
    "codepen": {
        "name": "CodePen",
        "url": "https://codepen.io/{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "developer",
        "tags": ["code", "frontend"],
    },

    # ================================================================
    # Forums & Content Platforms
    # ================================================================
    "medium": {
        "name": "Medium",
        "url": "https://medium.com/@{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "forum",
        "tags": ["blog", "writing"],
    },
    "quora": {
        "name": "Quora",
        "url": "https://www.quora.com/profile/{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "forum",
        "tags": ["qa", "knowledge"],
    },
    "steam": {
        "name": "Steam",
        "url": "https://steamcommunity.com/id/{username}",
        "check_type": "content",
        "check_value": "The specified profile could not be found",
        "check_mode": "not_found",
        "category": "forum",
        "tags": ["gaming"],
    },
    "twitch": {
        "name": "Twitch",
        "url": "https://www.twitch.tv/{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "forum",
        "tags": ["streaming", "gaming"],
    },
    "youtube": {
        "name": "YouTube",
        "url": "https://www.youtube.com/@{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "forum",
        "tags": ["video"],
    },
    "vimeo": {
        "name": "Vimeo",
        "url": "https://vimeo.com/{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "forum",
        "tags": ["video"],
    },
    "soundcloud": {
        "name": "SoundCloud",
        "url": "https://soundcloud.com/{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "forum",
        "tags": ["music", "audio"],
    },
    "spotify": {
        "name": "Spotify",
        "url": "https://open.spotify.com/user/{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "forum",
        "tags": ["music"],
    },
    "lastfm": {
        "name": "Last.fm",
        "url": "https://www.last.fm/user/{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "forum",
        "tags": ["music"],
    },
    "discord": {
        "name": "Discord",
        "url": "https://discord.com/users/{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "forum",
        "tags": ["chat", "gaming"],
    },

    # ================================================================
    # Chinese Platforms
    # ================================================================
    "weibo": {
        "name": "Weibo",
        "url": "https://weibo.com/{username}",
        "check_type": "content",
        "check_value": "抱歉，您所访问的账号不存在",
        "check_mode": "not_found",
        "category": "china",
        "tags": ["social", "microblog"],
    },
    "zhihu": {
        "name": "Zhihu",
        "url": "https://www.zhihu.com/people/{username}",
        "check_type": "content",
        "check_value": "没有找到该用户",
        "check_mode": "not_found",
        "category": "china",
        "tags": ["qa", "knowledge"],
    },
    "bilibili": {
        "name": "Bilibili",
        "url": "https://space.bilibili.com/{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "china",
        "tags": ["video"],
    },
    "douban": {
        "name": "Douban",
        "url": "https://www.douban.com/people/{username}/",
        "check_type": "content",
        "check_value": "页面不存在",
        "check_mode": "not_found",
        "category": "china",
        "tags": ["social", "review"],
    },
    "csdn": {
        "name": "CSDN",
        "url": "https://blog.csdn.net/{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "china",
        "tags": ["code", "blog"],
    },
    "juejin": {
        "name": "Juejin",
        "url": "https://juejin.cn/user/{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "china",
        "tags": ["code", "blog"],
    },
    "gitee": {
        "name": "Gitee",
        "url": "https://gitee.com/{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "china",
        "tags": ["code", "developer"],
    },
    "oschina": {
        "name": "Open Source China",
        "url": "https://my.oschina.net/{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "china",
        "tags": ["code", "blog"],
    },

    # ================================================================
    # Other Platforms
    # ================================================================
    "aboutme": {
        "name": "About.me",
        "url": "https://about.me/{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "other",
        "tags": ["personal"],
    },
    "gravatar": {
        "name": "Gravatar",
        "url": "https://gravatar.com/{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "other",
        "tags": ["avatar"],
    },
    "keybase": {
        "name": "Keybase",
        "url": "https://keybase.io/{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "other",
        "tags": ["identity"],
    },
    "patreon": {
        "name": "Patreon",
        "url": "https://www.patreon.com/{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "other",
        "tags": ["creator"],
    },
    "wordpress": {
        "name": "WordPress",
        "url": "https://{username}.wordpress.com/",
        "check_type": "status_code",
        "check_value": 200,
        "category": "other",
        "tags": ["blog"],
    },
    "wordpressorg": {
        "name": "WordPress.org",
        "url": "https://profiles.wordpress.org/{username}/",
        "check_type": "status_code",
        "check_value": 200,
        "category": "other",
        "tags": ["blog"],
    },
    "flickr": {
        "name": "Flickr",
        "url": "https://www.flickr.com/people/{username}/",
        "check_type": "status_code",
        "check_value": 200,
        "category": "other",
        "tags": ["photo"],
    },
    "imgur": {
        "name": "Imgur",
        "url": "https://imgur.com/user/{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "other",
        "tags": ["image"],
    },
    "archiveorg": {
        "name": "Internet Archive",
        "url": "https://archive.org/details/@{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "other",
        "tags": ["archive"],
    },
    "slideshare": {
        "name": "SlideShare",
        "url": "https://www.slideshare.net/{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "other",
        "tags": ["presentation"],
    },
    "replit": {
        "name": "Replit",
        "url": "https://replit.com/@{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "developer",
        "tags": ["code", "ide"],
    },
    "hashnode": {
        "name": "Hashnode",
        "url": "https://hashnode.com/@{username}",
        "check_type": "status_code",
        "check_value": 200,
        "category": "developer",
        "tags": ["blog", "code"],
    },
    "itchio": {
        "name": "itch.io",
        "url": "https://{username}.itch.io/",
        "check_type": "status_code",
        "check_value": 200,
        "category": "other",
        "tags": ["gaming", "indie"],
    },
    "bandcamp": {
        "name": "Bandcamp",
        "url": "https://{username}.bandcamp.com",
        "check_type": "status_code",
        "check_value": 200,
        "category": "other",
        "tags": ["music"],
    },
}


def get_all_sites():
    """
    Return all site configurations.

    Returns:
        dict: Complete site database.
    """
    return SITES


def get_sites_by_category(category):
    """
    Filter sites by category.

    Args:
        category: Category string (social, developer, forum, china, other).

    Returns:
        dict: Filtered site configurations.
    """
    return {
        key: site
        for key, site in SITES.items()
        if site.get("category") == category
    }


def get_sites_by_tag(tag):
    """
    Filter sites by tag.

    Args:
        tag: Tag string to filter by.

    Returns:
        dict: Filtered site configurations.
    """
    return {
        key: site
        for key, site in SITES.items()
        if tag in site.get("tags", [])
    }


def get_categories():
    """
    Return a list of all unique categories.

    Returns:
        list: Sorted list of category strings.
    """
    categories = set()
    for site in SITES.values():
        categories.add(site.get("category", "other"))
    return sorted(categories)


def get_tags():
    """
    Return a list of all unique tags.

    Returns:
        list: Sorted list of tag strings.
    """
    tags = set()
    for site in SITES.values():
        for tag in site.get("tags", []):
            tags.add(tag)
    return sorted(tags)


def get_site_count():
    """
    Return the total number of sites in the database.

    Returns:
        int: Number of sites.
    """
    return len(SITES)
