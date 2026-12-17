#!/usr/bin/env python3
"""Detect verbatim runs shared between the site and the source *_features.md files.

Normalises case and punctuation, then reports any run of N or more consecutive words
(default 8, override with --n) that appears in both a site text and any source file.
Site texts checked: content/*.md, articles/*.md, root *.md (except working files), and the
visible text of every generated *.html (scripts, styles and tags removed).
Runs that sit inside an official spec title (tools/spec_catalogue.json or the first lines of a
source file), or that are mostly spec numbers/numerals, are treated as identifiers and excused.
Source corpus: SRC below (override with --src).  Exit 1 if anything is found.
"""
import glob
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = r"C:\Users\ezimoha\OneDrive - Ericsson\BOS\development\6GStandards_backend\docStore\docList\20261212"
N = 8
args = sys.argv[1:]
if "--n" in args:
    N = int(args[args.index("--n") + 1])
if "--src" in args:
    SRC = args[args.index("--src") + 1]
SKIP_MD = {"ad_supported_website_policies.md", "prompts.txt"}


def norm(s):
    return re.findall(r"[a-z0-9]+", s.lower().replace("'", ""))


def html_text(t):
    t = re.sub(r"<(script|style|svg)\b.*?</\1>", " ", t, flags=re.S)
    t = re.sub(r"<!--.*?-->", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return html.unescape(t)


def md_text(t):
    t = re.sub(r"\]\([^)]*\)", "]", t)
    return t


def main():
    src_files = glob.glob(os.path.join(SRC, "**", "*_features.md"), recursive=True)
    if not src_files:
        print("originality_check: no source files found at", SRC)
        sys.exit(2)
    grams = {}
    for f in src_files:
        w = norm(open(f, encoding="utf-8", errors="replace").read())
        base = os.path.basename(f)
        for i in range(len(w) - N + 1):
            grams.setdefault(hash(tuple(w[i:i + N])), base)
    targets = []
    for pat in ("content/*.md", "articles/*.md", "*.md"):
        for f in glob.glob(os.path.join(ROOT, pat)):
            if os.path.basename(f) not in SKIP_MD:
                targets.append((f, md_text))
    for f in glob.glob(os.path.join(ROOT, "*.html")):
        if not os.path.basename(f).startswith("google"):
            targets.append((f, html_text))
    # Official spec titles and spec-number lists are identifiers, not prose: excuse runs inside them.
    import json
    title_text = []
    cat = os.path.join(ROOT, "tools", "spec_catalogue.json")
    if os.path.exists(cat):
        for c in json.load(open(cat, encoding="utf-8")):
            title_text.append(" ".join(norm(c.get("title", ""))))
    for f in src_files:
        for line in open(f, encoding="utf-8", errors="replace").read().splitlines()[:6]:
            title_text.append(" ".join(norm(line)))
    title_blob = " | ".join(title_text)

    def excused(run):
        core = re.sub(r"\b(ts|tr)( \d+)+\b", " ", run)
        core = re.sub(r"^\s*(and|or|of|for|in|the)\b", "", re.sub(r"\s+", " ", core).strip()).strip()
        toks = run.split()
        if run in title_blob or (len(core.split()) >= 1 and core in title_blob and len(core.split()) < N):
            return True
        if len(core.split()) >= 5 and core in title_blob:
            return True
        ident = sum(1 for t in toks if any(ch.isdigit() for ch in t)
                    or t in ("ts", "tr", "and", "or", "to", "release", "version"))
        if ident >= 0.6 * len(toks):
            return True
        return sum(len(t) for t in toks) / len(toks) < 2.0

    bad = 0
    for f, conv in sorted(set(targets)):
        w = norm(conv(open(f, encoding="utf-8", errors="replace").read()))
        runs, i = [], 0
        while i <= len(w) - N:
            if hash(tuple(w[i:i + N])) in grams:
                j = i + N
                while j < len(w) and hash(tuple(w[j - N + 1:j + 1])) in grams:
                    j += 1
                run = " ".join(w[i:j])
                if not excused(run):
                    runs.append((run, grams[hash(tuple(w[i:i + N]))]))
                i = j
            else:
                i += 1
        if runs:
            bad += 1
            print(f"{os.path.relpath(f, ROOT)}: {len(runs)} run(s)")
            for r, s in runs[:5]:
                print(f"    [{len(r.split())} words, like {s}] {r[:160]}")
    print(f"originality_check: {len(src_files)} source files, {len(targets)} site texts, "
          f"N={N}, {bad} file(s) with verbatim runs")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
