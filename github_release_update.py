"""GitHub Releases version check + update helpers.
Copyright © 2026 gaosichun540（ken · https://x.com/gaosichun540）
"""
from __future__ import annotations

import json
import re
import ssl
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Any, Optional

COPYRIGHT = "Copyright © 2026 gaosichun540（ken · https://x.com/gaosichun540）"
OWNER_DEFAULT = "gatesenman"


def normalize_version(v: str) -> str:
    v = (v or "").strip()
    if v.lower().startswith("v"):
        v = v[1:]
    return v.split("+", 1)[0].split("-", 1)[0].strip()


def compare_versions(a: str, b: str) -> int:
    pa = [int(x) if x.isdigit() else 0 for x in normalize_version(a).split(".")]
    pb = [int(x) if x.isdigit() else 0 for x in normalize_version(b).split(".")]
    n = max(len(pa), len(pb))
    pa += [0] * (n - len(pa))
    pb += [0] * (n - len(pb))
    for x, y in zip(pa, pb):
        if x != y:
            return 1 if x > y else -1
    return 0


@dataclass
class UpdateInfo:
    ok: bool
    current: str
    available: bool
    message: str
    latest: Optional[str] = None
    release_url: Optional[str] = None
    download_url: Optional[str] = None
    asset_name: Optional[str] = None
    notes: Optional[str] = None


def _http_get_json(url: str) -> Any:
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "gatesenman-update-check",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    ctx = ssl.create_default_context()
    with urllib.request.urlopen(req, timeout=20, context=ctx) as resp:
        return json.loads(resp.read().decode("utf-8"))


def pick_asset(assets: list[dict], platform: str = "win32") -> Optional[dict]:
    names = [(a, str(a.get("name") or "").lower()) for a in assets or []]
    prefs = []
    if platform.startswith("win"):
        prefs = [
            lambda n: n.endswith(".exe") and bool(re.search(r"setup|installer|nsis", n)),
            lambda n: n.endswith(".exe"),
            lambda n: n.endswith(".msi"),
        ]
    elif platform == "darwin":
        prefs = [lambda n: n.endswith(".dmg"), lambda n: n.endswith(".pkg")]
    else:
        prefs = [lambda n: n.endswith(".AppImage"), lambda n: n.endswith(".deb")]
    for pred in prefs:
        for a, n in names:
            if pred(n):
                return a
    for a, _ in names:
        if a.get("browser_download_url"):
            return a
    return None


def check_for_update(repo: str, current_version: str, owner: str = OWNER_DEFAULT, platform: str = "win32") -> UpdateInfo:
    current = normalize_version(current_version)
    url = f"https://api.github.com/repos/{owner}/{repo}/releases/latest"
    try:
        data = _http_get_json(url)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return UpdateInfo(False, current, False, "尚未发布 GitHub Release")
        return UpdateInfo(False, current, False, f"检查更新失败：HTTP {e.code}")
    except Exception as e:  # noqa: BLE001
        return UpdateInfo(False, current, False, f"检查更新失败：{e}")

    latest = normalize_version(str(data.get("tag_name") or data.get("name") or ""))
    if not latest:
        return UpdateInfo(False, current, False, "最新 Release 缺少版本号")
    available = compare_versions(latest, current) > 0
    asset = pick_asset(data.get("assets") or [], platform)
    return UpdateInfo(
        ok=True,
        current=current,
        available=available,
        latest=latest,
        release_url=data.get("html_url"),
        download_url=(asset or {}).get("browser_download_url"),
        asset_name=(asset or {}).get("name"),
        notes=data.get("body") or "",
        message=(f"发现新版本 {latest}（当前 {current}）" if available else f"已是最新版本（{current}）"),
    )


if __name__ == "__main__":
    import argparse
    import sys

    p = argparse.ArgumentParser(description="Check latest GitHub Release for a gatesenman repo")
    p.add_argument("repo")
    p.add_argument("--current", required=True)
    p.add_argument("--owner", default=OWNER_DEFAULT)
    args = p.parse_args()
    info = check_for_update(args.repo, args.current, owner=args.owner)
    print(json.dumps(info.__dict__, ensure_ascii=False, indent=2))
    sys.exit(0 if info.ok else 1)
