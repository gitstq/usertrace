<p align="center">
  <img src="https://img.shields.io/badge/version-1.0.0-blue.svg" alt="Version" />
  <img src="https://img.shields.io/badge/python-3.8+-green.svg" alt="Python" />
  <img src="https://img.shields.io/badge/license-MIT-orange.svg" alt="License" />
  <img src="https://img.shields.io/badge/sites-52+-purple.svg" alt="Sites" />
  <img src="https://img.shields.io/badge/dependencies-zero-success.svg" alt="Zero Dependencies" />
</p>

<h1 align="center">🔍 UserTrace</h1>

<p align="center">
  <strong>轻量级用户名跨平台追踪工具</strong><br/>
  通过用户名在 50+ 个网站上快速检测账号是否存在，零依赖，开箱即用
</p>

<p align="center">
  <a href="#-项目介绍">项目介绍</a> •
  <a href="#-核心特性">核心特性</a> •
  <a href="#-快速开始">快速开始</a> •
  <a href="#-详细使用指南">使用指南</a> •
  <a href="#-设计思路">设计思路</a>
</p>

<p align="center">
  <a href="./README.en.md">English</a> |
  <strong>简体中文</strong> |
  <a href="./README.zh-tw.md">繁體中文</a>
</p>

---

## 🎉 项目介绍

**UserTrace** 是一款轻量级的用户名跨平台追踪工具，灵感来源于 OSINT（开源情报）领域的用户名调查需求。

### 💡 解决的痛点

- 🔍 想知道某个用户名在哪些平台上注册了账号？
- 🌐 需要快速扫描多个社交平台、开发者社区、论坛的账号存在情况？
- 📦 不想安装一堆复杂的依赖，只需要一个简单好用的工具？
- 🚀 希望工具启动快、运行快、结果清晰？

### 🌟 自研差异化亮点

| 特性 | UserTrace | 其他同类工具 |
|------|-----------|-------------|
| **核心依赖** | ✅ 零依赖（纯Python标准库） | ❌ 需要安装多个第三方包 |
| **安装方式** | ✅ 下载即用 / pip一键安装 | ❌ 复杂的依赖链 |
| **并发引擎** | ✅ ThreadPoolExecutor 原生并发 | ⚠️ 部分工具串行执行 |
| **结果验证** | ✅ 多重验证（状态码+内容指纹） | ⚠️ 仅状态码判断 |
| **终端输出** | ✅ 彩色表格+进度条+状态图标 | ⚠️ 纯文本输出 |
| **报告格式** | ✅ JSON/CSV/HTML 三种格式 | ⚠️ 格式有限 |
| **中国平台** | ✅ 内置微博、知乎、B站等8个 | ❌ 多数不支持 |

---

## ✨ 核心特性

### 🔧 核心功能
- **🚫 零依赖核心** — 仅使用 Python 标准库，无需安装任何第三方包
- **🌐 52+ 内置站点** — 覆盖社交媒体、开发者平台、论坛、中国平台等 5 大分类
- **⚡ 高性能并发** — 基于 `ThreadPoolExecutor` 的原生并发检测，默认 10 并发
- **🎯 智能验证** — 多重验证机制（HTTP 状态码 + 页面内容指纹），大幅降低误报率
- **📊 多格式报告** — 支持 JSON / CSV / HTML 三种报告格式，HTML 报告带内联 CSS 样式

### 🎨 用户体验
- **🌈 彩色终端输出** — 纯 ANSI 颜色码实现，跨平台兼容，无第三方依赖
- **📈 实时进度条** — 检测过程中实时显示进度和统计信息
- **🏷️ 状态图标** — ✅ 已找到 / ❌ 未找到 / ⚠️ 错误 / ⏳ 检测中
- **📋 分类筛选** — 按分类（social/developer/forum/china/other）或标签筛选站点

### 🔒 高级功能
- **🌐 代理支持** — 支持 HTTP / HTTPS / SOCKS5 代理
- **⏱️ 超时控制** — 可自定义全局超时和已找到账号的超时时间
- **🔄 自动重试** — 请求失败自动重试，提高检测成功率
- **📱 跨平台** — 支持 Windows / macOS / Linux

---

## 🚀 快速开始

### 📋 环境要求

- **Python 3.8+**（推荐 3.10+）
- 无需安装任何第三方依赖

### 📦 安装方式

**方式一：pip 安装（推荐）**

```bash
pip install git+https://github.com/gitstq/usertrace.git
```

**方式二：克隆安装**

```bash
git clone https://github.com/gitstq/usertrace.git
cd usertrace
pip install .
```

**方式三：直接运行（无需安装）**

```bash
git clone https://github.com/gitstq/usertrace.git
cd usertrace
python -m usertrace <username>
```

### 🎮 基本使用

```bash
# 检测用户名在所有平台上的存在情况
usertrace johndoe

# 查看帮助信息
usertrace --help

# 查看版本
usertrace --version
```

---

## 📖 详细使用指南

### 🔍 常用命令

```bash
# 基础检测（表格输出）
usertrace johndoe

# JSON 格式输出
usertrace johndoe --output json

# 仅检测社交媒体平台
usertrace johndoe --category social

# 仅检测开发者平台
usertrace johndoe --category developer

# 仅检测中国平台（微博、知乎、B站等）
usertrace johndoe --category china

# 自定义并发数和超时时间
usertrace johndoe --workers 20 --timeout 15

# 使用代理
usertrace johndoe --proxy socks5://127.0.0.1:1080

# 生成 HTML 报告并保存到文件
usertrace johndoe --output html --output-file report.html

# 生成 CSV 报告
usertrace johndoe --output csv --output-file result.csv

# 按标签筛选（如：仅检测代码相关平台）
usertrace johndoe --tag code

# 详细输出模式
usertrace johndoe --verbose

# 禁用彩色输出
usertrace johndoe --no-color
```

### 📊 输出格式说明

| 格式 | 说明 | 适用场景 |
|------|------|---------|
| `table` | 彩色终端表格（默认） | 命令行快速查看 |
| `json` | 结构化 JSON 数据 | 程序集成 / API 调用 |
| `csv` | 逗号分隔值文件 | Excel 导入 / 数据分析 |
| `html` | 带样式的 HTML 报告 | 分享 / 归档 / 打印 |

### 🏷️ 支持的分类

| 分类 | 说明 | 包含站点 |
|------|------|---------|
| `social` | 社交媒体 | Twitter/X, Instagram, Facebook, Reddit, TikTok, LinkedIn 等 |
| `developer` | 开发者平台 | GitHub, GitLab, StackOverflow, Dev.to, npm, PyPI 等 |
| `forum` | 论坛/内容 | Discord, Medium, Quora, Steam, YouTube, Spotify 等 |
| `china` | 中国平台 | 微博, 知乎, B站, 豆瓣, CSDN, 掘金, Gitee 等 |
| `other` | 其他平台 | About.me, Gravatar, Keybase, Patreon 等 |

### ⚙️ 完整参数列表

```
usertrace <username> [options]

参数:
  username              要检测的用户名

选项:
  --timeout SECONDS     请求超时时间（默认: 10）
  --workers NUMBER      并发工作数（默认: 10）
  --proxy URL           代理地址（如: socks5://127.0.0.1:1080）
  --category CATEGORY   按分类筛选（social/developer/forum/china/other）
  --tag TAG             按标签筛选
  --output FORMAT       输出格式（table/json/csv/html）
  --output-file PATH    输出到文件
  --no-color            禁用彩色输出
  --timeout-found SEC   已找到账号的超时时间（默认: 5）
  --verbose             详细输出模式
  --version             显示版本信息
  --help                显示帮助信息
```

---

## 💡 设计思路与迭代规划

### 🎯 设计理念

1. **零依赖哲学** — 核心功能仅依赖 Python 标准库，降低安装门槛，提高可靠性
2. **性能优先** — 使用线程池并发检测，在保证准确率的前提下最大化速度
3. **用户友好** — 彩色终端输出、进度条、清晰的状态图标，让结果一目了然
4. **模块化设计** — 站点定义、检测引擎、报告生成、终端输出完全解耦，便于扩展

### 🛠️ 技术选型

| 技术 | 选型 | 原因 |
|------|------|------|
| 并发引擎 | `ThreadPoolExecutor` | 零依赖，适合 I/O 密集型任务 |
| HTTP 请求 | `urllib.request` | Python 标准库，无需安装 |
| 终端美化 | ANSI 转义码 | 跨平台兼容，零依赖 |
| 报告生成 | 内置模板引擎 | 无需 Jinja2 等第三方库 |

### 📅 后续迭代计划

- [ ] **v1.1** — 增加更多站点（目标 100+）
- [ ] **v1.2** — 添加递归搜索功能（通过找到的用户名发现更多账号）
- [ ] **v1.3** — 支持 Web 界面
- [ ] **v1.4** — 添加站点可用性自动检测
- [ ] **v2.0** — 支持插件系统，允许用户自定义站点

### 🤝 社区贡献方向

- 添加更多站点定义
- 改进检测算法，降低误报率
- 添加新的报告格式
- 改进多语言文档翻译

---

## 📦 打包与部署指南

### 📌 作为库使用

```python
from usertrace.checker import AccountChecker
from usertrace.sites import SITES

# 创建检测器
checker = AccountChecker(
    sites=SITES,
    timeout=10,
    max_workers=10,
)

# 执行检测
results = checker.check("johndoe")

# 输出结果
for result in results:
    print(f"{result.site_name}: {result.status}")
```

### 📌 作为 CLI 工具使用

```bash
# 安装
pip install git+https://github.com/gitstq/usertrace.git

# 使用
usertrace <username> [options]
```

### 📌 Docker 部署

```bash
# 构建镜像
docker build -t usertrace .

# 运行
docker run --rm usertrace johndoe --output json
```

### 📌 兼容环境

| 环境 | 支持情况 |
|------|---------|
| Python 3.8 | ✅ 支持 |
| Python 3.9 | ✅ 支持 |
| Python 3.10+ | ✅ 推荐 |
| Windows | ✅ 支持 |
| macOS | ✅ 支持 |
| Linux | ✅ 支持 |

---

## 🤝 贡献指南

我们欢迎所有形式的贡献！无论是添加新站点、修复 Bug、改进文档还是提出新功能建议。

### 📋 贡献流程

1. **Fork** 本仓库
2. 创建特性分支：`git checkout -b feature/amazing-feature`
3. 提交更改：`git commit -m "feat: add amazing feature"`
4. 推送分支：`git push origin feature/amazing-feature`
5. 提交 **Pull Request**

### 📝 提交规范

我们使用 [Angular 提交规范](https://github.com/angular/angular.js/blob/master/DEVELOPERS.md#commits)：

- `feat:` 新增功能
- `fix:` 修复问题
- `docs:` 文档更新
- `refactor:` 代码重构
- `test:` 测试相关
- `chore:` 构建/工具变更

### 🐛 问题反馈

请通过 [GitHub Issues](https://github.com/gitstq/usertrace/issues) 提交 Bug 报告或功能建议。

---

## ⚖️ 免责声明

**本工具仅供教育和合法用途使用。** 开发者不认可或鼓励任何非法活动或滥用本工具。

各国家和地区关于个人数据收集和使用的法律法规各不相同，包括但不限于欧盟的 GDPR、美国的 CCPA 以及全球类似的法律法规。

**使用本工具时，请确保遵守您所在司法管辖区的所有适用法律法规。** 任何非法使用本工具的行为均被严格禁止，您需对自己的行为承担全部责任。

---

## 📄 开源协议

本项目基于 [MIT 协议](./LICENSE) 开源。

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a>
</p>
