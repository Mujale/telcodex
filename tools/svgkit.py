#!/usr/bin/env python3
"""svgkit: tiny SVG toolkit for the telcodex.io diagrams (stdlib only).

Every diagram is a self-contained 960 x H dark panel (same look in light and dark mode),
built from the primitives below, so all pictures share one style and are original
simplified illustrations (never traced or re-laid-out from specification figures).

Typical use (in tools/diagrams_bN.py):

    from svgkit import canvas
    def my_diagram():
        c = canvas("my-diagram.svg", 960, 360, "Short title", "One or two sentence description.")
        c.title_bar("Heading", "optional sub-heading")
        c.box(40, 90, 200, 70, "Node A", "detail", "node")
        c.box(300, 90, 200, 70, "Node B", None, "emph")
        c.arrow(240, 125, 300, 125, "label")
        return c.render()
    DIAGRAMS = {"my-diagram.svg": my_diagram}
"""
import math
from xml.sax.saxutils import escape

PAL = {
    "bg": "#0a0e1a", "zone": "#0e1526", "zone_s": "#223049",
    "node": "#151d30", "node_s": "#3b82f6",
    "emph": "#1a1430", "emph_s": "#8b5cf6",
    "ok": "#34d399", "warn": "#fbbf24",
    "text": "#e8edf5", "text2": "#9fb0c8", "muted": "#6b7a94", "line": "#30455f",
    "g1": "#3b82f6", "g2": "#8b5cf6",
}
KINDS = {  # kind -> (fill, stroke)
    "node": (PAL["node"], PAL["node_s"]),
    "emph": (PAL["emph"], PAL["emph_s"]),
    "zone": (PAL["zone"], PAL["zone_s"]),
    "ok": ("#0f2a22", PAL["ok"]),
    "warn": ("#2a2210", PAL["warn"]),
    "muted": (PAL["zone"], PAL["line"]),
}
CHAR_W = 0.56  # average glyph width as a fraction of font size (Arial)


def wrap(text, width_chars):
    """Greedy word wrap by character budget; never returns an empty list."""
    words = str(text).split()
    lines, cur = [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > width_chars:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    return lines or [""]


def _t(s):
    return escape(str(s))


class Canvas:
    def __init__(self, name, w, h, title, desc):
        self.name, self.w, self.h, self.title, self.desc = name, w, h, title, desc
        self.parts = []
        self._uid = 0

    # -- low level -----------------------------------------------------------
    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, s, cls="l", anchor="middle"):
        self.add(f'<text x="{x:.0f}" y="{y:.0f}" class="{cls}" text-anchor="{anchor}">{_t(s)}</text>')

    def _lines(self, cx, y, lines, cls, lh):
        for i, ln in enumerate(lines):
            self.text(cx, y + i * lh, ln, cls)

    # -- primitives ----------------------------------------------------------
    def title_bar(self, title, sub=None):
        self.add(f'<rect x="0" y="0" width="{self.w}" height="4" fill="url(#gr)"/>')
        self.text(24, 34, title, "t", "start")
        if sub:
            self.text(24, 54, sub, "s", "start")

    def box(self, x, y, w, h, label, sub=None, kind="node"):
        fill, stroke = KINDS.get(kind, KINDS["node"])
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>')
        maxc = max(6, int((w - 14) / (12 * CHAR_W)))
        ll = wrap(label, maxc)
        sl = wrap(sub, int((w - 14) / (11 * CHAR_W))) if sub else []
        total = len(ll) * 15 + len(sl) * 14
        y0 = y + (h - total) / 2 + 12
        self._lines(x + w / 2, y0, ll, "l", 15)
        if sl:
            self._lines(x + w / 2, y0 + len(ll) * 15 + 1, sl, "s", 14)

    def pill(self, x, y, label, kind="emph", w=None):
        fill, stroke = KINDS.get(kind, KINDS["emph"])
        w = w or int(len(label) * 12 * CHAR_W + 26)
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="24" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>')
        self.text(x + w / 2, y + 16, label, "s")
        return w

    def arrow(self, x1, y1, x2, y2, label=None, dashed=False):
        dash = ' stroke-dasharray="5 4"' if dashed else ""
        self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{PAL["text2"]}" stroke-width="1.6"{dash} marker-end="url(#ah)"/>')
        if label:
            self.text((x1 + x2) / 2, (y1 + y2) / 2 - 6, label, "s")

    def bus(self, x, y, w, label, h=26):
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="13" fill="url(#gr)" opacity="0.9"/>')
        self.text(x + w / 2, y + h / 2 + 4, label, "lw")

    def zone(self, x, y, w, h, label=None):
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{PAL["zone"]}" stroke="{PAL["zone_s"]}" stroke-width="1.2"/>')
        if label:
            self.text(x + 14, y + 20, label, "s", "start")

    def layer_stack(self, x, y, w, items, row_h=46, gap=7):
        """items: list of (label, sub, kind); first item is drawn on top."""
        for i, it in enumerate(items):
            label, sub, kind = (list(it) + [None, "node"])[:3] if not isinstance(it, str) else (it, None, "node")
            self.box(x, y + i * (row_h + gap), w, row_h, label, sub, kind or "node")
        return y + len(items) * (row_h + gap)

    def lane_flow(self, x, y, w, lanes, steps, lane_h=64):
        """lanes: [names]; steps: [(lane_index, label)] drawn left to right, joined by arrows."""
        n = max(1, len(steps))
        step_w = (w - 120) / n
        for i, ln in enumerate(lanes):
            ly = y + i * lane_h
            self.add(f'<rect x="{x}" y="{ly}" width="{w}" height="{lane_h - 6}" rx="8" fill="{PAL["zone"]}" stroke="{PAL["zone_s"]}"/>')
            self.text(x + 12, ly + lane_h / 2 + 1, ln, "s", "start")
        prev = None
        for i, (li, label) in enumerate(steps):
            bx = x + 110 + i * step_w
            by = y + li * lane_h + 8
            bw = step_w - 12
            self.box(bx, by, bw, lane_h - 22, label, None, "emph" if i == 0 else "node")
            if prev:
                px, py, pw = prev
                self.arrow(px + pw, py + (lane_h - 22) / 2, bx, by + (lane_h - 22) / 2)
            prev = (bx, by, bw)

    def hub_spoke(self, cx, cy, center, spokes, rx=300, ry=120, box_w=170, box_h=48):
        n = len(spokes)
        pts = []
        for i, s in enumerate(spokes):
            a = -math.pi / 2 + 2 * math.pi * i / n
            pts.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
        for (px, py) in pts:
            self.add(f'<line x1="{cx}" y1="{cy}" x2="{px:.0f}" y2="{py:.0f}" stroke="{PAL["line"]}" stroke-width="1.4"/>')
        self.box(cx - 80, cy - 30, 160, 60, center, None, "emph")
        for (px, py), s in zip(pts, spokes):
            label, sub = (s, None) if isinstance(s, str) else (s[0], s[1])
            self.box(px - box_w / 2, py - box_h / 2, box_w, box_h, label, sub, "node")

    def timeline(self, x, y, w, events):
        """events: [(label, sub)]; evenly spaced dots on a line, labels alternate above/below."""
        n = len(events)
        self.add(f'<line x1="{x}" y1="{y}" x2="{x + w}" y2="{y}" stroke="url(#gr)" stroke-width="3"/>')
        for i, ev in enumerate(events):
            label, sub = (ev, None) if isinstance(ev, str) else (ev[0], ev[1])
            cx = x + (w * (i + 0.5) / n)
            self.add(f'<circle cx="{cx:.0f}" cy="{y}" r="7" fill="{PAL["bg"]}" stroke="{PAL["g2"]}" stroke-width="3"/>')
            up = i % 2 == 0
            ty = y - 44 if up else y + 28
            lines = wrap(label, max(8, int(w / n / 6.6)))
            self._lines(cx, ty, lines, "l", 14)
            if sub:
                self._lines(cx, ty + len(lines) * 14 + 2, wrap(sub, max(8, int(w / n / 6.0))), "s", 13)

    def bars(self, x, y, w, items, unit="", bar_h=22, gap=12, label_w=190):
        """items: [(label, value)]; bars scaled to the largest value."""
        mx = max(v for _l, v in items) or 1
        for i, (label, v) in enumerate(items):
            by = y + i * (bar_h + gap)
            self.text(x + label_w - 10, by + bar_h - 6, label, "l", "end")
            bw = (w - label_w - 90) * (v / mx)
            self.add(f'<rect x="{x + label_w}" y="{by}" width="{bw:.0f}" height="{bar_h}" rx="5" fill="url(#gr)"/>')
            self.text(x + label_w + bw + 8, by + bar_h - 6, f"{v}{unit}", "s", "start")

    def matrix(self, x, y, w, rows, cols, cells, row_h=34, label_w=190):
        cw = (w - label_w) / len(cols)
        for j, c in enumerate(cols):
            self.text(x + label_w + cw * (j + 0.5), y + 16, c, "l")
        for i, r in enumerate(rows):
            ry = y + 28 + i * row_h
            self.add(f'<rect x="{x}" y="{ry}" width="{w}" height="{row_h - 4}" rx="6" fill="{PAL["zone"] if i % 2 == 0 else PAL["bg"]}" stroke="{PAL["zone_s"]}"/>')
            self.text(x + 10, ry + row_h / 2 + 1, r, "l", "start")
            for j in range(len(cols)):
                v = cells[i][j]
                col = PAL["ok"] if v in ("yes", "Y", "\u2713") else PAL["text2"]
                self.text(x + label_w + cw * (j + 0.5), ry + row_h / 2 + 1, "\u2713" if v in ("yes", "Y") else v, "l")
                _ = col

    def ring(self, cx, cy, r, items, center=None):
        n = len(items)
        self.add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{PAL["line"]}" stroke-width="1.4" stroke-dasharray="4 5"/>')
        if center:
            self.box(cx - 70, cy - 28, 140, 56, center, None, "emph")
        for i, it in enumerate(items):
            a = -math.pi / 2 + 2 * math.pi * i / n
            px, py = cx + r * math.cos(a), cy + r * math.sin(a)
            self.box(px - 78, py - 22, 156, 44, it, None, "node")

    # -- pictograms (simple basic shapes) ---------------------------------
    def cell_tower(self, x, y, s=1.0):
        c = PAL["g1"]
        self.add(f'<g transform="translate({x},{y}) scale({s})" stroke="{c}" stroke-width="2" fill="none" stroke-linecap="round">'
                 f'<path d="M0 40 L12 -10 L24 40 M5 24 H19"/><circle cx="12" cy="-14" r="3" fill="{c}"/>'
                 f'<path d="M-4 -18 q16 -14 32 0 M-10 -26 q22 -22 44 0" opacity="0.6"/></g>')

    def satellite(self, x, y, s=1.0):
        c = PAL["g2"]
        self.add(f'<g transform="translate({x},{y}) scale({s})" stroke="{c}" stroke-width="2" fill="{PAL["node"]}">'
                 f'<rect x="-6" y="-8" width="12" height="16" rx="2"/><rect x="-34" y="-6" width="22" height="12" rx="1"/>'
                 f'<rect x="12" y="-6" width="22" height="12" rx="1"/><path d="M0 8 v8 M-5 18 h10" fill="none"/></g>')

    def phone(self, x, y, s=1.0):
        self.add(f'<g transform="translate({x},{y}) scale({s})" stroke="{PAL["g1"]}" stroke-width="2" fill="{PAL["node"]}">'
                 f'<rect x="0" y="0" width="22" height="38" rx="4"/><line x1="8" y1="32" x2="14" y2="32"/></g>')

    def sensor(self, x, y, s=1.0):
        c = PAL["ok"]
        self.add(f'<g transform="translate({x},{y}) scale({s})" stroke="{c}" stroke-width="2" fill="none">'
                 f'<circle cx="12" cy="12" r="5" fill="{c}"/><path d="M4 12 a8 8 0 0 1 16 0 M-2 12 a14 14 0 0 1 28 0" opacity="0.7"/></g>')

    def chip(self, x, y, s=1.0):
        c = PAL["g2"]
        pins = "".join(f'<line x1="{p}" y1="-5" x2="{p}" y2="0"/><line x1="{p}" y1="24" x2="{p}" y2="29"/>' for p in (6, 14, 22))
        self.add(f'<g transform="translate({x},{y}) scale({s})" stroke="{c}" stroke-width="2" fill="{PAL["node"]}">'
                 f'<rect x="0" y="0" width="28" height="24" rx="3"/>{pins}</g>')

    def cloud(self, x, y, s=1.0):
        self.add(f'<g transform="translate({x},{y}) scale({s})" stroke="{PAL["g1"]}" stroke-width="2" fill="{PAL["node"]}">'
                 f'<path d="M8 28 a9 9 0 0 1 2 -17 a12 12 0 0 1 23 3 a8 8 0 0 1 -1 14 z"/></g>')

    def shield(self, x, y, s=1.0):
        self.add(f'<g transform="translate({x},{y}) scale({s})" stroke="{PAL["ok"]}" stroke-width="2" fill="{PAL["node"]}">'
                 f'<path d="M14 0 L28 5 V18 q0 12 -14 18 q-14 -6 -14 -18 V5 z"/><path d="M8 17 l5 5 l9 -10" fill="none"/></g>')

    def drone(self, x, y, s=1.0):
        c = PAL["warn"]
        self.add(f'<g transform="translate({x},{y}) scale({s})" stroke="{c}" stroke-width="2" fill="{PAL["node"]}">'
                 f'<rect x="10" y="8" width="16" height="9" rx="3"/><path d="M10 10 L0 4 M26 10 L36 4" fill="none"/>'
                 f'<ellipse cx="0" cy="2" rx="7" ry="2"/><ellipse cx="36" cy="2" rx="7" ry="2"/></g>')

    def train(self, x, y, s=1.0):
        c = PAL["text2"]
        self.add(f'<g transform="translate({x},{y}) scale({s})" stroke="{c}" stroke-width="2" fill="{PAL["node"]}">'
                 f'<rect x="0" y="0" width="34" height="22" rx="6"/><rect x="5" y="4" width="10" height="8"/><rect x="19" y="4" width="10" height="8"/>'
                 f'<circle cx="8" cy="26" r="3"/><circle cx="26" cy="26" r="3"/></g>')

    def factory(self, x, y, s=1.0):
        c = PAL["text2"]
        self.add(f'<g transform="translate({x},{y}) scale({s})" stroke="{c}" stroke-width="2" fill="{PAL["node"]}">'
                 f'<path d="M0 30 V10 L12 18 V10 L24 18 V4 H34 V30 Z"/></g>')

    def car(self, x, y, s=1.0):
        c = PAL["text2"]
        self.add(f'<g transform="translate({x},{y}) scale({s})" stroke="{c}" stroke-width="2" fill="{PAL["node"]}">'
                 f'<path d="M0 18 L5 8 H25 L32 18 Z"/><rect x="-1" y="18" width="34" height="7" rx="2"/>'
                 f'<circle cx="8" cy="27" r="3"/><circle cx="24" cy="27" r="3"/></g>')

    # -- output ----------------------------------------------------------------
    def render(self):
        head = (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
            f'role="img" aria-labelledby="t d" font-family="Arial, Helvetica, sans-serif">\n'
            f'<title id="t">{_t(self.title)}</title>\n<desc id="d">{_t(self.desc)}</desc>\n'
            f'<defs><linearGradient id="gr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{PAL["g1"]}"/>'
            f'<stop offset="1" stop-color="{PAL["g2"]}"/></linearGradient>'
            f'<marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0 0 L10 5 L0 10 z" fill="{PAL["text2"]}"/></marker>'
            f'<style>.t{{font-size:16px;font-weight:700;fill:{PAL["text"]}}}.l{{font-size:12px;font-weight:600;fill:{PAL["text"]}}}'
            f'.lw{{font-size:12px;font-weight:700;fill:#fff}}.s{{font-size:11px;fill:{PAL["text2"]}}}</style></defs>\n'
            f'<rect width="{self.w}" height="{self.h}" fill="{PAL["bg"]}"/>\n'
        )
        return head + "\n".join(self.parts) + "\n</svg>\n"


def canvas(name, w, h, title, desc):
    return Canvas(name, w, h, title, desc)


def path_strip(active_group, groups, stages):
    """Five-stop learning-path strip highlighting the stage that contains active_group."""
    c = canvas(f"path-{active_group}.svg", 960, 150, "Where this section fits in the learning path",
               "A strip of five stages: basics, system, intelligence and operations, specialised features and reference, "
               "with the stage that contains this section highlighted.")
    n = len(stages)
    bw = (960 - 48 - (n - 1) * 16) / n
    for i, (letter, name, _blurb, gids) in enumerate(stages):
        x = 24 + i * (bw + 16)
        on = active_group in gids
        c.box(x, 28, bw, 74, f"{letter}. {name}", None, "emph" if on else "node")
        if i < n - 1:
            c.arrow(x + bw, 65, x + bw + 16, 65)
    gname = next((g["name"] for g in groups if g["id"] == active_group), active_group)
    c.text(480, 132, f"You are in: {gname}", "s")
    return c
