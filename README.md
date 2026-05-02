# UserTrace

Lightweight cross-platform username tracker.

## Features

- Zero third-party dependencies (Python standard library only)
- 50+ built-in site checks
- Concurrent checking with ThreadPoolExecutor
- Multiple output formats (table, JSON, CSV, HTML)
- Proxy support (HTTP/HTTPS/SOCKS5)
- Cross-platform terminal output with ANSI colors

## Installation

```bash
pip install .
```

Or run directly:

```bash
python -m usertrace --help
```

## Usage

```bash
usertrace <username> [options]
```

### Examples

```bash
# Basic usage
usertrace johndoe

# JSON output
usertrace johndoe --output json

# Filter by category
usertrace johndoe --category social

# Save HTML report
usertrace johndoe --output html --output-file report.html

# Custom concurrency and timeout
usertrace johndoe --workers 20 --timeout 15
```

## License

MIT
