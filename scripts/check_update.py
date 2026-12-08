#!/usr/bin/env python3
"""Check latest GitHub Release for pricehub."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from github_release_update import check_for_update, COPYRIGHT

def current_version():
    for p in ("VERSION", "version.txt"):
        fp = Path(__file__).resolve().parents[1] / p
        if fp.exists():
            return fp.read_text(encoding="utf-8").strip()
    # pyproject
    pp = Path(__file__).resolve().parents[1] / "pyproject.toml"
    if pp.exists():
        import re
        m = re.search(r'^version\s*=\s*"([^"]+)"', pp.read_text(encoding="utf-8"), re.M)
        if m: return m.group(1)
    spec = list(Path(__file__).resolve().parents[1].glob("*.spec"))
    return "0.0.0"

if __name__ == "__main__":
    cur = sys.argv[1] if len(sys.argv) > 1 else current_version()
    info = check_for_update("pricehub", cur)
    print(json.dumps(info.__dict__, ensure_ascii=False, indent=2))
    print(COPYRIGHT)
    sys.exit(0 if info.ok else 1)
