#!/usr/bin/env python3
"""Проверка ссылок «Идиомы: <язык>» на языки с отдельной страницей идиом.

Для каждого языка из LANG_PAGES (links/site/section/idiomy/index.html) ссылка в блоке «Разделы»
на страницах постов должна вести на его отдельную страницу (/links/site/section/idiomy/<слаг>/),
а не на общий фильтр ?lang=<язык>. Запуск из корня репозитория:
    python3 scripts/check_idiom_page_links.py
Код возврата 0 – ошибок нет, 1 – есть (перечислены).
"""
import glob, re, sys, urllib.parse

idx = open("links/site/section/idiomy/index.html", encoding="utf-8").read()
pages = dict(re.findall(r"'([^']+)':\s*\{\s*url:\s*'(/links/site/section/idiomy/[^']+/)'", idx))
errors = []
for f in sorted(glob.glob("site/*/index.html")):
    h = open(f, encoding="utf-8").read()
    for lang in re.findall(r'href="/links/site/section/idiomy/\?lang=([^"]+)"', h):
        lang = urllib.parse.unquote(lang)
        if lang in pages:
            errors.append(f"{f}: «Идиомы: {lang}» ведёт на ?lang=, должно на {pages[lang]}")
if errors:
    print("Ошибки ссылок на языковые страницы идиом:")
    print("\n".join("  - " + e for e in errors))
    sys.exit(1)
print("Ссылки на языковые страницы идиом: ошибок нет.")
