# pricehub

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · **한국어** · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

PriceHub: 경쟁 가격 모니터링과 가격 관리 시스템

PriceHub: 경쟁 가격 모니터링과 가격 관리 시스템

## 스크린샷

![대시보드](screenshots/01-dashboard.png)

*대시보드*

![상품 모니터링](screenshots/02-products.png)

*상품 모니터링*

![상품 상세](screenshots/03-product-detail.png)

*상품 상세*

![검색](screenshots/04-search.png)

*검색*

![알림](screenshots/09-alerts.png)

*알림*

## 기여

이슈와 풀 리퀘스트를 환영합니다. 저장소에 CONTRIBUTING.md, SECURITY.md 또는 CODE_OF_CONDUCT.md가 있으면 해당 문서를 따라 주세요.

## 라이선스

이 저장소에는 LICENSE 파일이 없어 라이선스가 지정되지 않았습니다.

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

