#!/usr/bin/env python3
"""Repair Calamares' own translations: lang-fixes.py LANG_DIR FIXES.json

Upstream's .ts files lack 20 newer texts ("Toggle log", ...), so the installer shows them in English. Our calamares_nl.ts has
them all: its <message> blocks (with location and comment) are copied into the other languages. "replace" repairs broken
placeholders and tags. A repair that no longer matches is reported, not fatal: upstream may have fixed it.
"""
import html
import json
import re
import sys
from pathlib import Path

lang_dir, fixes = Path(sys.argv[1]), json.loads(Path(sys.argv[2]).read_text())
MESSAGE = re.compile(r"[ \t]*<message[^>]*>.*?</message>\n?", re.DOTALL)


def contexts(text):
    """Yield (name, block) for every <context> of a .ts file."""
    for block in re.findall(r"<context>.*?</context>", text, re.DOTALL):
        yield html.unescape(re.search(r"<name>(.*?)</name>", block, re.DOTALL).group(1)), block


def source(message):
    return html.unescape(re.search(r"<source>(.*?)</source>", message, re.DOTALL).group(1))


dutch = {(name, source(m)): m for name, block in contexts((lang_dir / "calamares_nl.ts").read_text())
         for m in MESSAGE.findall(block)}
langs = sorted({key for item in fixes["missing"] for key in item} - {"context", "source"})
for lang in langs:
    path = lang_dir / f"calamares_{lang}.ts"
    text, added, repaired = path.read_text(), 0, 0
    for old, new in fixes["replace"].get(lang, []):
        old, new = (html.escape(x, quote=False) for x in (old, new))
        if lang == "pl" and old.endswith("&lt;"):
            old, new = old[:-4] + "<", new[:-4] + "<"
        if old in text:
            text, repaired = text.replace(old, new), repaired + 1
        else:
            print(f"lang-fixes: {lang}: not found (fixed upstream?): {old[:70]}")
    have = {(name, source(m)) for name, block in contexts(text) for m in MESSAGE.findall(block)}
    for item in fixes["missing"]:
        key = (item["context"], item["source"])
        if key in have or lang not in item:
            continue
        message = re.sub(r"<translation[^>]*>.*?</translation>",
                         lambda _m, t=item[lang]: f"<translation>{html.escape(t, quote=False)}</translation>", dutch[key], flags=re.DOTALL)
        head = f"<name>{html.escape(key[0], quote=False)}</name>\n"
        if head in text:
            text = text.replace(head, head + message, 1)
        else:
            text = text.replace("</TS>", f"<context>\n    {head}{message}</context>\n</TS>")
        added += 1
    path.write_text(text)
    print(f"lang-fixes: {lang}: {added} texts added, {repaired} repaired")
