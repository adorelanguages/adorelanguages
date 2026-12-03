#!/usr/bin/env python3
"""Проверка пар-синонимов названий языков (см. CONTRIBUTING.md, «Таблица пар-синонимов»).

Для каждой пары (например нидерландский / голландский) проверяет:
1. В links/site/sections.json (разделы yazyki и idiomy) у обоих ключей одинаковый список постов.
2. На каждой странице site/<slug>/index.html ссылка на любой из двух ключей подписана обоими
   названиями: «Языки: X / Y» или «Идиомы: X / Y».

Запуск из корня репозитория: python3 scripts/check_synonym_pairs.py
Код возврата 0 – ошибок нет, 1 – есть ошибки (они перечислены).
"""
import glob, json, re, sys, urllib.parse

PAIRS = [("фарси", "персидский"), ("адыгский", "черкесский"), ("нидерландский", "голландский")]
NAMES = {"yazyki": "Языки", "idiomy": "Идиомы"}

errors = []
d = json.load(open("links/site/sections.json", encoding="utf-8"))
for sec in NAMES:
    L = d[sec]["languages"]
    for a, b in PAIRS:
        A, B = set(L.get(a, [])), set(L.get(b, []))
        if A != B:
            if A - B:
                errors.append(f"sections.json {sec}: есть в «{a}», нет в «{b}»: {sorted(A - B)}")
            if B - A:
                errors.append(f"sections.json {sec}: есть в «{b}», нет в «{a}»: {sorted(B - A)}")

link = re.compile(r'<a href="/links/site/section/(yazyki|idiomy)/\?lang=([^"]+)">([^<]*)</a>')
for f in sorted(glob.glob("site/*/index.html")):
    h = open(f, encoding="utf-8").read()
    for sec, lang, text in link.findall(h):
        lang = urllib.parse.unquote(lang)
        for a, b in PAIRS:
            if lang in (a, b) and text != f"{NAMES[sec]}: {a} / {b}":
                errors.append(f"{f}: ссылка «{text}» – должно быть «{NAMES[sec]}: {a} / {b}»")

if errors:
    print("Ошибки пар-синонимов:")
    print("\n".join("  - " + e for e in errors))
    sys.exit(1)
print("Пары-синонимы: ошибок нет.")
