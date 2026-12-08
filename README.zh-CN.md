# PriceHub

[English](README.md) · **简体中文** · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

PriceHub 是一套竞品价格监控与控价系统，支持多平台采集、同款匹配与去重、价格告警、定价与买入建议，可在本地桌面或服务器运行。

PriceHub 是一套竞品价格监控与控价系统，支持多平台采集、同款匹配与去重、价格告警、定价与买入建议，可在本地桌面或服务器运行。

监控采集指标时，请自行生成 `PRICEHUB_METRICS_TOKEN`，把令牌写入未纳入版本库的 `deploy/metrics_token`（可复制 `deploy/metrics_token.example` 后改成你自己的值）。

本地启动（默认 SQLite `data/pricehub.db`，不要改正在跑的生产库）：

./start_server.sh

UI 在 http://127.0.0.1:8800/ ，API 文档 /docs，存活/就绪探针 `/healthz`、`/readyz`。

演示数据: python -m uvicorn tests.mock_private_api:app --port 8901 & python seed_demo.py
e2e: python -m pytest tests -v -s
AI 搜索: export DEEPSEEK_API_KEY=...（另支持 MOONSHOT_API_KEY / DASHSCOPE_API_KEY / PERPLEXITY_API_KEY / OPENAI_API_KEY，可用 <PROVIDER>_BASE_URL 覆盖地址）
扩展数据源: 在 app/sources.py 继承 DataSource 并 @register，或直接 POST /api/sources 用 rest/csv/webpage 配置接入。
定时监控: PRICEHUB_MONITOR_MIN（默认 60 分钟），价格变动≥5% 写入 /api/alerts。

常用环境变量：`PRICEHUB_DB`（SQLite 路径）、`PRICEHUB_NO_ST=1` / `PRICEHUB_NO_CLIP=1`（跳过语义/CLIP 模型，搜索回退 TF-IDF / phash）、`PRICEHUB_FAISS_DIR`（向量索引目录，默认 `{PRICEHUB_DB}.faiss/`，商品标题变了会自动重建）、`PRICEHUB_SCORE_WORKERS`（去重打分进程数，默认最多 4；服务里可设为 1 关闭并行）、`PRICEHUB_WARM_ST=0`（关闭启动后后台预热模型）。不要把密钥写进 `server.env` 或提交 `data/*.db`、`data/.secret`、`deploy/metrics_token`。

## 界面截图

![仪表盘](screenshots/01-dashboard.png)

*仪表盘*

![商品监控](screenshots/02-products.png)

*商品监控*

![商品详情](screenshots/03-product-detail.png)

*商品详情*

![搜索](screenshots/04-search.png)

*搜索*

![告警](screenshots/09-alerts.png)

*告警*

## 贡献

欢迎通过 Issue 和 Pull Request 参与，详见 [CONTRIBUTING.md](CONTRIBUTING.md)。安全问题请按 [SECURITY.md](SECURITY.md) 私下报告。参与时请遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

## 安全

请通过 [GitHub Security Advisories](https://github.com/gatesenman/pricehub/security/advisories/new) 私下报告安全漏洞，不要在公开 Issue 中报告。详见 [SECURITY.md](SECURITY.md)。

## 许可证

本项目使用 MIT 许可证。详见 [LICENSE](LICENSE) 文件。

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

