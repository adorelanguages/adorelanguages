#!/usr/bin/env python3
"""Проверка ссылок «Идиомы: <язык>» и «Языки: <язык>» на языки с отдельной страницей.

Для каждого языка из списка отдельных страниц (window.SECTION_LANG_PAGES в
links/site/section/idiomy/index.html и links/site/section/yazyki/index.html) ссылка в блоке
«Разделы» на страницах постов должна вести на его отдельную страницу
(/links/site/section/<раздел>/<слаг>/), а не на общий фильтр ?lang=<язык>.
Запуск из корня репозитория:
    python3 scripts/check_idiom_page_links.py
Код возврата 0 – ошибок нет, 1 – есть (перечислены).
"""
import glob, re, sys, urllib.parse

SECTIONS = {"idiomy": "Идиомы", "yazyki": "Языки"}
errors = []
for key, name in SECTIONS.items():
    idx = open(f"links/site/section/{key}/index.html", encoding="utf-8").read()
    pages = dict(re.findall(r"'([^']+)':\s*\{\s*url:\s*'(/links/site/section/" + key + r"/[^']+/)'", idx))
    for f in sorted(glob.glob("site/*/index.html")):
        h = open(f, encoding="utf-8").read()
        for lang in re.findall(r'href="/links/site/section/' + key + r'/\?lang=([^"]+)"', h):
            lang = urllib.parse.unquote(lang)
            if lang in pages:
                errors.append(f"{f}: «{name}: {lang}» ведёт на ?lang=, должно на {pages[lang]}")
if errors:
    print("Ошибки ссылок на языковые страницы:")
    print("\n".join("  - " + e for e in errors))
    sys.exit(1)
print("Ссылки на языковые страницы (идиомы, языки): ошибок нет.")
