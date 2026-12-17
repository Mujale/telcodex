"""Shared diagrams: the learning-path map and per-group 'where this fits' strips."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svgkit import canvas, path_strip  # noqa: E402
from manifest import GROUPS, STAGES  # noqa: E402


def learning_path_map():
    c = canvas("learning-path-map.svg", 960, 360, "The telcodex.io learning path",
               "Five stages in a row: basics, system, intelligence and operations, specialised features and reference, "
               "each listing the sections it contains.")
    c.title_bar("The learning path", "Read in order, or jump to the stage you need")
    n = len(STAGES)
    bw = (960 - 48 - (n - 1) * 14) / n
    for i, (letter, name, blurb, gids) in enumerate(STAGES):
        x = 24 + i * (bw + 14)
        c.box(x, 80, bw, 70, f"{letter}. {name}", None, "emph" if i == 0 else "node")
        if i < n - 1:
            c.arrow(x + bw, 115, x + bw + 14, 115)
        names = [g["name"] for g in GROUPS if g["id"] in gids]
        for j, nm in enumerate(names[:6]):
            c.box(x, 170 + j * 28, bw, 24, nm, None, "zone")
    return c.render()


def make_strip(gid):
    return lambda: path_strip(gid, GROUPS, STAGES).render()


DIAGRAMS = {"learning-path-map.svg": learning_path_map}
for _g in GROUPS:
    DIAGRAMS[f"path-{_g['id']}.svg"] = make_strip(_g["id"])
