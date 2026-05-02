<p align="center">
  <img src="https://img.shields.io/badge/version-1.0.0-blue.svg" alt="Version" />
  <img src="https://img.shields.io/badge/python-3.8+-green.svg" alt="Python" />
  <img src="https://img.shields.io/badge/license-MIT-orange.svg" alt="License" />
  <img src="https://img.shields.io/badge/sites-52+-purple.svg" alt="Sites" />
  <img src="https://img.shields.io/badge/dependencies-zero-success.svg" alt="Zero Dependencies" />
</p>

<h1 align="center">🔍 UserTrace</h1>

<p align="center">
  <strong>Lightweight Username Cross-Platform Tracker</strong><br/>
  Detect user accounts across 50+ sites with zero dependencies — fast, accurate, and ready to use
</p>

<p align="center">
  <a href="#-about">About</a> •
  <a href="#-features">Features</a> •
  <a href="#-quick-start">Quick Start</a> •
  <a href="#-usage-guide">Usage Guide</a> •
  <a href="#-design-philosophy">Design</a>
</p>

<p align="center">
  <strong>English</strong> |
  <a href="./README.md">简体中文</a> |
  <a href="./README.zh-tw.md">繁體中文</a>
</p>

---

## 🎉 About

**UserTrace** is a lightweight username cross-platform tracking tool inspired by OSINT (Open Source Intelligence) username investigation needs.

### 💡 Problems It Solves

- 🔍 Want to know which platforms a username is registered on?
- 🌐 Need to quickly scan multiple social platforms, developer communities, and forums?
- 📦 Don't want to install complex dependencies — just need a simple, effective tool?
- 🚀 Want a tool that starts fast, runs fast, and delivers clear results?

### 🌟 What Makes UserTrace Different

| Feature | UserTrace | Similar Tools |
|---------|-----------|---------------|
| **Core Dependencies** | ✅ Zero (Python stdlib only) | ❌ Multiple third-party packages |
| **Installation** | ✅ Download & run / pip install | ❌ Complex dependency chains |
| **Concurrency** | ✅ ThreadPoolExecutor native | ⚠️ Some tools run sequentially |
| **Result Validation** | ✅ Multi-layer (status + content) | ⚠️ Status code only |
| **Terminal Output** | ✅ Colored tables + progress bar | ⚠️ Plain text |
| **Report Formats** | ✅ JSON / CSV / HTML | ⚠️ Limited formats |
| **Chinese Platforms** | ✅ Weibo, Zhihu, Bilibili, etc. | ❌ Most don't support |

---

## ✨ Features

### 🔧 Core Capabilities
- **🚫 Zero Dependencies** — Built entirely on Python standard library, no third-party packages needed
- **🌐 52+ Built-in Sites** — Covering social media, developer platforms, forums, Chinese platforms, and more across 5 categories
- **⚡ High-Performance Concurrency** — Native `ThreadPoolExecutor`-based concurrent checking, default 10 workers
- **🎯 Smart Validation** — Multi-layer verification (HTTP status code + page content fingerprint) to minimize false positives
- **📊 Multi-Format Reports** — JSON / CSV / HTML output formats with styled HTML reports

### 🎨 User Experience
- **🌈 Colored Terminal Output** — Pure ANSI escape codes, cross-platform compatible, zero dependencies
- **📈 Real-Time Progress Bar** — Live progress and statistics during scanning
- **🏷️ Status Icons** — ✅ Found / ❌ Not Found / ⚠️ Error / ⏳ Checking
- **📋 Category Filtering** — Filter sites by category (social/developer/forum/china/other) or tags

### 🔒 Advanced Features
- **🌐 Proxy Support** — HTTP / HTTPS / SOCKS5 proxy support
- **⏱️ Timeout Control** — Customizable global timeout and per-found-account timeout
- **🔄 Auto Retry** — Automatic retry on request failure for higher success rates
- **📱 Cross-Platform** — Windows / macOS / Linux support

---

## 🚀 Quick Start

### 📋 Requirements

- **Python 3.8+** (3.10+ recommended)
- No third-party dependencies required

### 📦 Installation

**Option 1: pip install (Recommended)**

```bash
pip install git+https://github.com/gitstq/usertrace.git
```

**Option 2: Clone and install**

```bash
git clone https://github.com/gitstq/usertrace.git
cd usertrace
pip install .
```

**Option 3: Run directly (No installation)**

```bash
git clone https://github.com/gitstq/usertrace.git
cd usertrace
python -m usertrace <username>
```

### 🎮 Basic Usage

```bash
# Check username across all platforms
usertrace johndoe

# View help
usertrace --help

# Check version
usertrace --version
```

---

## 📖 Usage Guide

### 🔍 Common Commands

```bash
# Basic check (table output)
usertrace johndoe

# JSON output
usertrace johndoe --output json

# Social media platforms only
usertrace johndoe --category social

# Developer platforms only
usertrace johndoe --category developer

# Chinese platforms only (Weibo, Zhihu, Bilibili, etc.)
usertrace johndoe --category china

# Custom concurrency and timeout
usertrace johndoe --workers 20 --timeout 15

# Use proxy
usertrace johndoe --proxy socks5://127.0.0.1:1080

# Generate HTML report
usertrace johndoe --output html --output-file report.html

# Generate CSV report
usertrace johndoe --output csv --output-file result.csv

# Filter by tag (e.g., code-related platforms only)
usertrace johndoe --tag code

# Verbose mode
usertrace johndoe --verbose

# Disable colored output
usertrace johndoe --no-color
```

### 📊 Output Formats

| Format | Description | Best For |
|--------|-------------|----------|
| `table` | Colored terminal table (default) | Quick CLI viewing |
| `json` | Structured JSON data | Program integration / API |
| `csv` | Comma-separated values | Excel import / Data analysis |
| `html` | Styled HTML report | Sharing / Archiving / Printing |

### 🏷️ Supported Categories

| Category | Description | Sites |
|----------|-------------|-------|
| `social` | Social Media | Twitter/X, Instagram, Facebook, Reddit, TikTok, LinkedIn, etc. |
| `developer` | Developer Platforms | GitHub, GitLab, StackOverflow, Dev.to, npm, PyPI, etc. |
| `forum` | Forums & Content | Discord, Medium, Quora, Steam, YouTube, Spotify, etc. |
| `china` | Chinese Platforms | Weibo, Zhihu, Bilibili, Douban, CSDN, Juejin, Gitee, etc. |
| `other` | Other Platforms | About.me, Gravatar, Keybase, Patreon, etc. |

### ⚙️ Full Parameter List

```
usertrace <username> [options]

Arguments:
  username              Username to check

Options:
  --timeout SECONDS     Request timeout in seconds (default: 10)
  --workers NUMBER      Number of concurrent workers (default: 10)
  --proxy URL           Proxy URL (e.g., socks5://127.0.0.1:1080)
  --category CATEGORY   Filter by category (social/developer/forum/china/other)
  --tag TAG             Filter by tag
  --output FORMAT       Output format (table/json/csv/html)
  --output-file PATH    Write output to file
  --no-color            Disable colored output
  --timeout-found SEC   Timeout for found accounts (default: 5)
  --verbose             Verbose output mode
  --version             Show version info
  --help                Show help message
```

---

## 💡 Design Philosophy & Roadmap

### 🎯 Design Principles

1. **Zero-Dependency Philosophy** — Core functionality relies solely on Python standard library for minimal installation friction and maximum reliability
2. **Performance First** — Thread pool-based concurrent detection maximizes speed while maintaining accuracy
3. **User-Friendly** — Colored terminal output, progress bars, and clear status icons make results instantly understandable
4. **Modular Architecture** — Site definitions, checking engine, report generation, and terminal output are fully decoupled for easy extension

### 🛠️ Technical Choices

| Technology | Choice | Rationale |
|------------|--------|-----------|
| Concurrency | `ThreadPoolExecutor` | Zero-dependency, ideal for I/O-bound tasks |
| HTTP Client | `urllib.request` | Python standard library, no installation needed |
| Terminal UI | ANSI escape codes | Cross-platform compatible, zero dependencies |
| Report Engine | Built-in templating | No Jinja2 or other third-party libraries needed |

### 📅 Roadmap

- [ ] **v1.1** — More sites (target: 100+)
- [ ] **v1.2** — Recursive search (discover more accounts via found usernames)
- [ ] **v1.3** — Web interface support
- [ ] **v1.4** — Automatic site availability detection
- [ ] **v2.0** — Plugin system for custom site definitions

### 🤝 Ways to Contribute

- Add more site definitions
- Improve detection algorithms to reduce false positives
- Add new report formats
- Improve translations

---

## 📦 Packaging & Deployment

### 📌 Use as a Library

```python
from usertrace.checker import AccountChecker
from usertrace.sites import SITES

# Create checker
checker = AccountChecker(
    sites=SITES,
    timeout=10,
    max_workers=10,
)

# Run check
results = checker.check("johndoe")

# Print results
for result in results:
    print(f"{result.site_name}: {result.status}")
```

### 📌 Use as a CLI Tool

```bash
# Install
pip install git+https://github.com/gitstq/usertrace.git

# Use
usertrace <username> [options]
```

### 📌 Docker Deployment

```bash
# Build image
docker build -t usertrace .

# Run
docker run --rm usertrace johndoe --output json
```

### 📌 Compatibility

| Environment | Status |
|-------------|--------|
| Python 3.8 | ✅ Supported |
| Python 3.9 | ✅ Supported |
| Python 3.10+ | ✅ Recommended |
| Windows | ✅ Supported |
| macOS | ✅ Supported |
| Linux | ✅ Supported |

---

## 🤝 Contributing

We welcome contributions of all forms! Whether it's adding new sites, fixing bugs, improving documentation, or suggesting new features.

### 📋 Contribution Workflow

1. **Fork** this repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit your changes: `git commit -m "feat: add amazing feature"`
4. Push to the branch: `git push origin feature/amazing-feature`
5. Submit a **Pull Request**

### 📝 Commit Convention

We follow [Angular Commit Convention](https://github.com/angular/angular.js/blob/master/DEVELOPERS.md#commits):

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation update
- `refactor:` Code refactoring
- `test:` Test-related changes
- `chore:` Build/tooling changes

### 🐛 Issue Reporting

Please submit bug reports or feature suggestions via [GitHub Issues](https://github.com/gitstq/usertrace/issues).

---

## ⚖️ Disclaimer

**This tool is intended for educational and lawful purposes only.** The developers do not endorse or encourage any illegal activities or misuse of this tool.

Regulations regarding the collection and use of personal data vary by country and region, including but not limited to GDPR in the EU, CCPA in the USA, and similar laws worldwide.

**It is your sole responsibility to ensure that your use of this tool complies with all applicable laws and regulations in your jurisdiction.** Any illegal use of this tool is strictly prohibited, and you are fully accountable for your actions.

---

## 📄 License

This project is licensed under the [MIT License](./LICENSE).

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a>
</p>
