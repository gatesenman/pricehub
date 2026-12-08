# PriceHub

[English](README.md) · [简体中文](README.zh-CN.md) · **繁體中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

PriceHub 是一套競品價格監控與控價系統，支持多平臺採集、同款匹配與去重、價格告警、定價與買入建議，可在本地桌面或伺服器運行。

PriceHub 是一套競品價格監控與控價系統，支持多平臺採集、同款匹配與去重、價格告警、定價與買入建議，可在本地桌面或伺服器運行。

監控採集指標時，請自行生成 `PRICEHUB_METRICS_TOKEN`，把令牌寫入未納入版本庫的 `deploy/metrics_token`（可複製 `deploy/metrics_token.example` 後改成你自己的值）。

本地啓動（預設 SQLite `data/pricehub.db`，不要改正在跑的生產庫）：

./start_server.sh

UI 在 http://127.0.0.1:8800/ ，API 文檔 /docs，存活/就緒探針 `/healthz`、`/readyz`。

演示資料: python -m uvicorn tests.mock_private_api:app --port 8901 & python seed_demo.py
e2e: python -m pytest tests -v -s
AI 搜尋: export DEEPSEEK_API_KEY=...（另支持 MOONSHOT_API_KEY / DASHSCOPE_API_KEY / PERPLEXITY_API_KEY / OPENAI_API_KEY，可用 <PROVIDER>_BASE_URL 覆蓋地址）
擴充資料源: 在 app/sources.py 繼承 DataSource 並 @register，或直接 POST /api/sources 用 rest/csv/webpage 配置接入。
定時監控: PRICEHUB_MONITOR_MIN（預設 60 分鐘），價格變動≥5% 寫入 /api/alerts。

常用環境變量：`PRICEHUB_DB`（SQLite 路徑）、`PRICEHUB_NO_ST=1` / `PRICEHUB_NO_CLIP=1`（跳過語義/CLIP 模型，搜尋回退 TF-IDF / phash）、`PRICEHUB_FAISS_DIR`（向量索引目錄，預設 `{PRICEHUB_DB}.faiss/`，商品標題變了會自動重建）、`PRICEHUB_SCORE_WORKERS`（去重打分處理程序數，預設最多 4；服務裏可設爲 1 關閉並行）、`PRICEHUB_WARM_ST=0`（關閉啓動後後臺預熱模型）。不要把密鑰寫進 `server.env` 或提交 `data/*.db`、`data/.secret`、`deploy/metrics_token`。

## 介面截圖

![儀表盤](screenshots/01-dashboard.png)

*儀表盤*

![商品監控](screenshots/02-products.png)

*商品監控*

![商品詳情](screenshots/03-product-detail.png)

*商品詳情*

![搜尋](screenshots/04-search.png)

*搜尋*

![告警](screenshots/09-alerts.png)

*告警*

## 貢獻

歡迎透過 Issue 和 Pull Request 參與，詳見 [CONTRIBUTING.md](CONTRIBUTING.md)。安全問題請按 [SECURITY.md](SECURITY.md) 私下回報。參與時請遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

## 安全性

請透過 [GitHub Security Advisories](https://github.com/gatesenman/pricehub/security/advisories/new) 私下回報安全漏洞，不要在公開 Issue 中回報。詳見 [SECURITY.md](SECURITY.md)。

## 授權條款

本專案使用 MIT 授權條款。詳見 [LICENSE](LICENSE) 檔案。

## 版本检查与更新

- **当前版本**：见本仓库 `package.json` / `VERSION` / 应用关于对话框中的版本号。
- **检查最新版**：打开 [GitHub Releases](https://github.com/gatesenman/pricehub/releases/latest)，或在桌面应用中使用 **帮助 → 检查更新…**（若提供）。
- **在线更新**：桌面安装版可从关于/帮助入口下载最新 Release 安装包并打开安装；库与 CLI 请使用对应包管理器或 `git pull` 后按文档重新安装。
- **命令行检查（可选）**：

```bash
curl -s https://api.github.com/repos/gatesenman/pricehub/releases/latest | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('tag_name'), d.get('html_url'))"
```

## 版权说明

Copyright © 2026 gaosichun540（ken · https://x.com/gaosichun540）

