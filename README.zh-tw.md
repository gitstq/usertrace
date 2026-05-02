<p align="center">
  <img src="https://img.shields.io/badge/version-1.0.0-blue.svg" alt="Version" />
  <img src="https://img.shields.io/badge/python-3.8+-green.svg" alt="Python" />
  <img src="https://img.shields.io/badge/license-MIT-orange.svg" alt="License" />
  <img src="https://img.shields.io/badge/sites-52+-purple.svg" alt="Sites" />
  <img src="https://img.shields.io/badge/dependencies-zero-success.svg" alt="Zero Dependencies" />
</p>

<h1 align="center">🔍 UserTrace</h1>

<p align="center">
  <strong>輕量級使用者名稱跨平台追蹤工具</strong><br/>
  透過使用者名稱在 50+ 個網站上快速偵測帳號是否存在，零依賴，開箱即用
</p>

<p align="center">
  <a href="#-專案介紹">專案介紹</a> •
  <a href="#-核心特性">核心特性</a> •
  <a href="#-快速開始">快速開始</a> •
  <a href="#-詳細使用指南">使用指南</a> •
  <a href="#-設計思路">設計思路</a>
</p>

<p align="center">
  <a href="./README.en.md">English</a> |
  <a href="./README.md">简体中文</a> |
  <strong>繁體中文</strong>
</p>

---

## 🎉 專案介紹

**UserTrace** 是一款輕量級的使用者名稱跨平台追蹤工具，靈感來源於 OSINT（開源情報）領域的使用者名稱調查需求。

### 💡 解決的痛點

- 🔍 想知道某個使用者名稱在哪些平台上註冊了帳號？
- 🌐 需要快速掃描多個社群平台、開發者社群、論壇的帳號存在情況？
- 📦 不想安裝一堆複雜的依賴，只需要一個簡單好用的工具？
- 🚀 希望工具啟動快、執行快、結果清晰？

### 🌟 自研差異化亮點

| 特性 | UserTrace | 其他同類工具 |
|------|-----------|-------------|
| **核心依賴** | ✅ 零依賴（純Python標準庫） | ❌ 需要安裝多個第三方套件 |
| **安裝方式** | ✅ 下載即用 / pip一鍵安裝 | ❌ 複雜的依賴鏈 |
| **並行引擎** | ✅ ThreadPoolExecutor 原生並行 | ⚠️ 部分工具序列執行 |
| **結果驗證** | ✅ 多重驗證（狀態碼+內容指紋） | ⚠️ 僅狀態碼判斷 |
| **終端輸出** | ✅ 彩色表格+進度條+狀態圖示 | ⚠️ 純文字輸出 |
| **報告格式** | ✅ JSON/CSV/HTML 三種格式 | ⚠️ 格式有限 |
| **中國平台** | ✅ 內建微博、知乎、B站等8個 | ❌ 多數不支援 |

---

## ✨ 核心特性

### 🔧 核心功能
- **🚫 零依賴核心** — 僅使用 Python 標準庫，無需安裝任何第三方套件
- **🌐 52+ 內建站點** — 涵蓋社群媒體、開發者平台、論壇、中國平台等 5 大分類
- **⚡ 高效能並行** — 基於 `ThreadPoolExecutor` 的原生並行偵測，預設 10 並行
- **🎯 智能驗證** — 多重驗證機制（HTTP 狀態碼 + 頁面內容指紋），大幅降低誤判率
- **📊 多格式報告** — 支援 JSON / CSV / HTML 三種報告格式，HTML 報告帶內嵌 CSS 樣式

### 🎨 使用者體驗
- **🌈 彩色終端輸出** — 純 ANSI 跳脫碼實作，跨平台相容，無第三方依賴
- **📈 即時進度條** — 偵測過程中即時顯示進度和統計資訊
- **🏷️ 狀態圖示** — ✅ 已找到 / ❌ 未找到 / ⚠️ 錯誤 / ⏳ 偵測中
- **📋 分類篩選** — 按分類（social/developer/forum/china/other）或標籤篩選站點

### 🔒 進階功能
- **🌐 代理支援** — 支援 HTTP / HTTPS / SOCKS5 代理
- **⏱️ 逾時控制** — 可自訂全域逾時和已找到帳號的逾時時間
- **🔄 自動重試** — 請求失敗自動重試，提高偵測成功率
- **📱 跨平台** — 支援 Windows / macOS / Linux

---

## 🚀 快速開始

### 📋 環境需求

- **Python 3.8+**（建議 3.10+）
- 無需安裝任何第三方依賴

### 📦 安裝方式

**方式一：pip 安裝（推薦）**

```bash
pip install git+https://github.com/gitstq/usertrace.git
```

**方式二：複製安裝**

```bash
git clone https://github.com/gitstq/usertrace.git
cd usertrace
pip install .
```

**方式三：直接執行（無需安裝）**

```bash
git clone https://github.com/gitstq/usertrace.git
cd usertrace
python -m usertrace <username>
```

### 🎮 基本使用

```bash
# 偵測使用者名稱在所有平台上的存在情況
usertrace johndoe

# 查看說明資訊
usertrace --help

# 查看版本
usertrace --version
```

---

## 📖 詳細使用指南

### 🔍 常用指令

```bash
# 基礎偵測（表格輸出）
usertrace johndoe

# JSON 格式輸出
usertrace johndoe --output json

# 僅偵測社群媒體平台
usertrace johndoe --category social

# 僅偵測開發者平台
usertrace johndoe --category developer

# 僅偵測中國平台（微博、知乎、B站等）
usertrace johndoe --category china

# 自訂並行數和逾時時間
usertrace johndoe --workers 20 --timeout 15

# 使用代理
usertrace johndoe --proxy socks5://127.0.0.1:1080

# 產生 HTML 報告並儲存到檔案
usertrace johndoe --output html --output-file report.html

# 產生 CSV 報告
usertrace johndoe --output csv --output-file result.csv

# 按標籤篩選（如：僅偵測程式碼相關平台）
usertrace johndoe --tag code

# 詳細輸出模式
usertrace johndoe --verbose

# 停用彩色輸出
usertrace johndoe --no-color
```

### 📊 輸出格式說明

| 格式 | 說明 | 適用場景 |
|------|------|---------|
| `table` | 彩色終端表格（預設） | 命令列快速查看 |
| `json` | 結構化 JSON 資料 | 程式整合 / API 呼叫 |
| `csv` | 逗號分隔值檔案 | Excel 匯入 / 資料分析 |
| `html` | 帶樣式的 HTML 報告 | 分享 / 歸檔 / 列印 |

### 🏷️ 支援的分類

| 分類 | 說明 | 包含站點 |
|------|------|---------|
| `social` | 社群媒體 | Twitter/X, Instagram, Facebook, Reddit, TikTok, LinkedIn 等 |
| `developer` | 開發者平台 | GitHub, GitLab, StackOverflow, Dev.to, npm, PyPI 等 |
| `forum` | 論壇/內容 | Discord, Medium, Quora, Steam, YouTube, Spotify 等 |
| `china` | 中國平台 | 微博, 知乎, B站, 豆瓣, CSDN, 掘金, Gitee 等 |
| `other` | 其他平台 | About.me, Gravatar, Keybase, Patreon 等 |

### ⚙️ 完整參數列表

```
usertrace <username> [options]

參數:
  username              要偵測的使用者名稱

選項:
  --timeout SECONDS     請求逾時時間（預設: 10）
  --workers NUMBER      並行工作數（預設: 10）
  --proxy URL           代理位址（如: socks5://127.0.0.1:1080）
  --category CATEGORY   按分類篩選（social/developer/forum/china/other）
  --tag TAG             按標籤篩選
  --output FORMAT       輸出格式（table/json/csv/html）
  --output-file PATH    輸出到檔案
  --no-color            停用彩色輸出
  --timeout-found SEC   已找到帳號的逾時時間（預設: 5）
  --verbose             詳細輸出模式
  --version             顯示版本資訊
  --help                顯示說明資訊
```

---

## 💡 設計思路與迭代規劃

### 🎯 設計理念

1. **零依賴哲學** — 核心功能僅依賴 Python 標準庫，降低安裝門檻，提高可靠性
2. **效能優先** — 使用執行緒池並行偵測，在保證準確率的前提下最大化速度
3. **使用者友善** — 彩色終端輸出、進度條、清晰的狀態圖示，讓結果一目瞭然
4. **模組化設計** — 站點定義、偵測引擎、報告產生、終端輸出完全解耦，便於擴展

### 🛠️ 技術選型

| 技術 | 選型 | 原因 |
|------|------|------|
| 並行引擎 | `ThreadPoolExecutor` | 零依賴，適合 I/O 密集型任務 |
| HTTP 請求 | `urllib.request` | Python 標準庫，無需安裝 |
| 終端美化 | ANSI 跳脫碼 | 跨平台相容，零依賴 |
| 報告產生 | 內建模板引擎 | 無需 Jinja2 等第三方套件 |

### 📅 後續迭代計畫

- [ ] **v1.1** — 增加更多站點（目標 100+）
- [ ] **v1.2** — 新增遞迴搜尋功能（透過找到的使用者名稱發現更多帳號）
- [ ] **v1.3** — 支援 Web 介面
- [ ] **v1.4** — 新增站點可用性自動偵測
- [ ] **v2.0** — 支援外掛系統，允許使用者自訂站點

### 🤝 社群貢獻方向

- 新增更多站點定義
- 改進偵測演算法，降低誤判率
- 新增新的報告格式
- 改進多語言文件翻譯

---

## 📦 打包與部署指南

### 📌 作為函式庫使用

```python
from usertrace.checker import AccountChecker
from usertrace.sites import SITES

# 建立偵測器
checker = AccountChecker(
    sites=SITES,
    timeout=10,
    max_workers=10,
)

# 執行偵測
results = checker.check("johndoe")

# 輸出結果
for result in results:
    print(f"{result.site_name}: {result.status}")
```

### 📌 作為 CLI 工具使用

```bash
# 安裝
pip install git+https://github.com/gitstq/usertrace.git

# 使用
usertrace <username> [options]
```

### 📌 Docker 部署

```bash
# 建立映像
docker build -t usertrace .

# 執行
docker run --rm usertrace johndoe --output json
```

### 📌 相容環境

| 環境 | 支援情況 |
|------|---------|
| Python 3.8 | ✅ 支援 |
| Python 3.9 | ✅ 支援 |
| Python 3.10+ | ✅ 建議 |
| Windows | ✅ 支援 |
| macOS | ✅ 支援 |
| Linux | ✅ 支援 |

---

## 🤝 貢獻指南

我們歡迎所有形式的貢獻！無論是新增站點、修復 Bug、改進文件還是提出新功能建議。

### 📋 貢獻流程

1. **Fork** 本儲存庫
2. 建立特性分支：`git checkout -b feature/amazing-feature`
3. 提交變更：`git commit -m "feat: add amazing feature"`
4. 推送分支：`git push origin feature/amazing-feature`
5. 提交 **Pull Request**

### 📝 提交規範

我們使用 [Angular 提交規範](https://github.com/angular/angular.js/blob/master/DEVELOPERS.md#commits)：

- `feat:` 新增功能
- `fix:` 修復問題
- `docs:` 文件更新
- `refactor:` 程式碼重構
- `test:` 測試相關
- `chore:` 建構/工具變更

### 🐛 問題回報

請透過 [GitHub Issues](https://github.com/gitstq/usertrace/issues) 提交 Bug 回報或功能建議。

---

## ⚖️ 免責聲明

**本工具僅供教育和合法用途使用。** 開發者不認可或鼓勵任何非法活動或濫用本工具。

各地區關於個人資料收集和使用的法律法規各不相同，包括但不限於歐盟的 GDPR、美國的 CCPA 以及全球類似的法律法規。

**使用本工具時，請確保遵守您所在司法管轄區的所有適用法律法規。** 任何非法使用本工具的行為均被嚴格禁止，您需對自己的行為承擔全部責任。

---

## 📄 開源協議

本專案基於 [MIT 協議](./LICENSE) 開源。

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a>
</p>
