#!/usr/bin/env python3
"""Write every registered diagram into images/ (deterministic, overwrites).

Registries: tools/diagrams_core.py, diagrams_b1.py, diagrams_b2.py, diagrams_b3.py.
Each module exposes DIAGRAMS = {"filename.svg": function_returning_svg_string}.
Fails (exit 1) when a file exceeds 24 KB, has no <title>/<desc>, or references external resources.
"""
import importlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
MAX_BYTES = 24 * 1024


def main():
    registry = {}
    for mod in ("diagrams_core", "diagrams_b1", "diagrams_b2", "diagrams_b3"):
        try:
            m = importlib.import_module(mod)
        except ModuleNotFoundError as e:
            if e.name == mod:
                continue
            raise
        for name, fn in getattr(m, "DIAGRAMS", {}).items():
            if name in registry:
                print(f"  ERROR duplicate diagram name {name} ({mod})")
                sys.exit(1)
            registry[name] = fn
    out_dir = os.path.join(ROOT, "images")
    os.makedirs(out_dir, exist_ok=True)
    bad = 0
    for name, fn in sorted(registry.items()):
        svg = fn()
        data = svg.encode("utf-8")
        problems = []
        if len(data) > MAX_BYTES:
            problems.append(f"{len(data)} bytes > {MAX_BYTES}")
        if "<title" not in svg or "<desc" not in svg:
            problems.append("missing <title>/<desc>")
        if re.search(r"(href|src)=\"https?:|<image|<script|foreignObject", svg):
            problems.append("external or forbidden element")
        if problems:
            bad += 1
            print(f"  ERROR {name}: {'; '.join(problems)}")
            continue
        with open(os.path.join(out_dir, name), "w", encoding="utf-8", newline="\n") as f:
            f.write(svg)
    print(f"diagrams: {len(registry) - bad} written, {bad} failed")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
