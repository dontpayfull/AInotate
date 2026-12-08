"""Point the Claude plugin at a release that is already on PyPI: `python scripts/lock_plugin.py 0.1.10`.

The plugin in claude-plugin/ is a plain uv project that pins `ainotate[all]==<version>` and
records every package with its hash in uv.lock, so the Claude directory can check what it runs.
A lock needs the release on PyPI, so this runs after `gh release create` and the publish
workflow: it sets the version in plugin.json and pyproject.toml, then runs `uv lock`.
Commit and push claude-plugin/ afterwards; the directory picks up the new version.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

PLUGIN = Path(__file__).resolve().parents[1] / "claude-plugin"
MAX_FILE = 256 * 1024   # the directory does not read files above this size


def lock(v: str) -> None:
    if not re.fullmatch(r"\d+\.\d+\.\d+([a-z0-9.+-]*)", v):
        raise SystemExit(f"not a version: {v!r}")
    manifest = PLUGIN / ".claude-plugin" / "plugin.json"
    data = json.loads(manifest.read_text(encoding="utf-8"))
    data["version"] = v
    manifest.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    project = PLUGIN / "pyproject.toml"
    text = project.read_text(encoding="utf-8")
    text = re.sub(r'^version = "[^"]*"', f'version = "{v}"', text, count=1, flags=re.M)
    text = re.sub(r"ainotate\[all\]==[0-9A-Za-z.+-]+", f"ainotate[all]=={v}", text)
    project.write_text(text, encoding="utf-8")
    subprocess.run(["uv", "lock", "--directory", str(PLUGIN), "--upgrade-package", "ainotate"], check=True)
    size = (PLUGIN / "uv.lock").stat().st_size
    if size >= MAX_FILE:
        raise SystemExit(f"claude-plugin/uv.lock is {size} bytes: the directory reads files under {MAX_FILE}")
    print(f"claude-plugin pinned to ainotate {v}; uv.lock {size} bytes")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    lock(sys.argv[1])
