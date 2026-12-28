#!/usr/bin/env python3
"""Синхронизирует автономные ссылки загрузки со скачиваемыми файлами."""

import argparse
import base64
import html
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(
    r'<a href="(?P<href>[^"]*)" download(?:="[^"]*")?'
    r'(?: data-source="(?P<source>[^"]*)")?>'
)
ALLOWED_EXTENSIONS = {".txt", ".png", ".docx", ".csv", ".xlsx"}


def update_page(page: Path, check: bool) -> bool:
    original = page.read_text(encoding="utf-8")

    def embed(match: re.Match[str]) -> str:
        name = html.unescape(match["source"] or match["href"])
        source = page.parent / name
        if Path(name).name != name or source.suffix.lower() not in ALLOWED_EXTENSIONS:
            raise ValueError(f"{page.relative_to(ROOT)}: недопустимый исходник {name!r}")
        payload = base64.b64encode(source.read_bytes()).decode("ascii")
        attr = html.escape(name, quote=True)
        return (
            f'<a href="data:application/octet-stream;base64,{payload}" '
            f'download="{attr}" data-source="{attr}">'
        )

    updated, count = LINK.subn(embed, original)
    if count == 0:
        raise ValueError(f"{page.relative_to(ROOT)}: нет ссылок загрузки")
    if updated != original:
        if check:
            print(f"Устарели ссылки: {page.relative_to(ROOT)}")
            return False
        page.write_text(updated, encoding="utf-8")
    print(f"{page.relative_to(ROOT)} — {count}")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="проверить без записи")
    args = parser.parse_args()
    pages = sorted(ROOT.glob("урок-*/материалы/показ-*.html"))
    if not pages:
        parser.error("страницы показа не найдены")
    results = [update_page(page, args.check) for page in pages]
    return 0 if all(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
