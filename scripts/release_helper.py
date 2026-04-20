from __future__ import annotations

import argparse
import re
from pathlib import Path

WARNING_TEXT = "⚠ 请勿直接下载下方的压缩包进行安装, 只有首页的安装链接是正确的安装方式."
VERSION_RE = re.compile(r"^//\s*@version\s+(?P<version>\d+\.\d+\.\d+)\s*$", re.M)
DATE_LINE_RE = r"`\d{4}-\d{2}-\d{2}`"


def read_version(script_path: Path) -> str:
    text = script_path.read_text(encoding="utf-8")
    match = VERSION_RE.search(text)
    if not match:
        raise SystemExit(f"未在 {script_path} 中找到 @version")
    return match.group("version")


def extract_changelog_block(changelog_path: Path, version: str) -> str:
    text = changelog_path.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"^##\s+v{re.escape(version)}\s*\n{DATE_LINE_RE}\n.*?(?=^##\s+v|\Z)",
        re.M | re.S,
    )
    match = pattern.search(text)
    if not match:
        raise SystemExit(f"未在 {changelog_path} 中找到 v{version} 对应的更新日志")
    return match.group(0).strip()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--script", default="DouYinPlus.user.js")
    parser.add_argument("--changelog", default="CHANGELOG.md")
    parser.add_argument("--body-output", default=".github/release-body.md")
    parser.add_argument("--version-output", default=".github/release-version.txt")
    args = parser.parse_args()

    script_path = Path(args.script)
    changelog_path = Path(args.changelog)
    body_path = Path(args.body_output)
    version_path = Path(args.version_output)
    body_path.parent.mkdir(parents=True, exist_ok=True)
    version_path.parent.mkdir(parents=True, exist_ok=True)

    version = read_version(script_path)
    block = extract_changelog_block(changelog_path, version)
    body = block + "\n\n---\n\n" + WARNING_TEXT + "\n"

    body_path.write_text(body, encoding="utf-8")
    version_path.write_text(version + "\n", encoding="utf-8")

    print(f"version={version}")
    print(f"tag=v{version}")
    print(f"body={body_path}")


if __name__ == "__main__":
    main()
