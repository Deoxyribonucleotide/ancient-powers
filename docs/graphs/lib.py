"""Tiny layout helper: absolutely placed HTML boxes plus one SVG layer for arrows."""

TEXT = "#17212b"
MUTED = "#56616c"
LINE = "#d3d9df"
ARROW = "#8b949c"
HUMAN = "#1d6f45"
LOOP = "#cde7f8"
LOOP_PANEL = "#e6f3fc"
LOOP_INK = "#1f6fa8"

CSS = f"""
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ background: #ffffff; }}
body {{ width: 1200px; font-family: Bahnschrift, "Segoe UI", sans-serif; color: {TEXT};
       font-size: 16px; line-height: 1.32; -webkit-font-smoothing: antialiased; }}
.page {{ position: relative; width: 1200px; background: #ffffff; overflow: hidden; }}
h1 {{ position: absolute; left: 40px; top: 32px; font-size: 30px; font-weight: 600; line-height: 1.15; }}
.sub {{ position: absolute; left: 40px; top: 76px; width: 1120px; font-size: 17px; color: {MUTED}; }}
.box {{ position: absolute; display: flex; flex-direction: column; justify-content: center;
       padding: 8px 14px; border-radius: 6px; z-index: 3; }}
.agent {{ background: #ffffff; border: 1px solid {LINE}; }}
.human {{ background: {HUMAN}; color: #ffffff; }}
.loop {{ background: {LOOP}; }}
.plain {{ padding: 0; }}
.panel {{ position: absolute; border-radius: 10px; background: {LOOP_PANEL}; z-index: 0; }}
.frame {{ position: absolute; border-radius: 10px; border: 1px solid {LINE}; background: #ffffff; z-index: 0; }}
.lbl {{ position: absolute; font-size: 15px; line-height: 1.25; z-index: 4; color: {MUTED}; }}
.lbl.loopink {{ color: {LOOP_INK}; }}
.lbl.ink {{ color: {TEXT}; }}
b {{ font-weight: 600; }}
.c {{ text-align: center; }}
.r {{ text-align: right; }}
.status {{ font-weight: 600; color: {TEXT}; letter-spacing: 0.02em; }}
.head {{ font-size: 18px; font-weight: 600; color: {TEXT}; }}
code {{ font-family: Consolas, "Cascadia Mono", monospace; font-size: 15px; white-space: pre; }}
svg.wires {{ position: absolute; left: 0; top: 0; z-index: 2; overflow: visible; }}
"""


class Page:
    def __init__(self, title, sub, height):
        self.title = title
        self.sub = sub
        self.height = height
        self.html = []
        self.paths = []

    # boxes -------------------------------------------------------------
    def box(self, x, y, w, h, content, kind="agent", align="left", extra=""):
        cls = f"box {kind}" + (" c" if align == "center" else "")
        self.html.append(
            f'<div class="{cls}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}">{content}</div>'
        )

    def panel(self, x, y, w, h):
        self.html.append(f'<div class="panel" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"></div>')

    def frame(self, x, y, w, h, extra=""):
        self.html.append(
            f'<div class="frame" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{extra}"></div>'
        )

    def label(self, x, y, w, content, cls="", align="left", extra=""):
        a = {"left": "", "center": " c", "right": " r"}[align]
        self.html.append(
            f'<div class="lbl {cls}{a}" style="left:{x}px;top:{y}px;width:{w}px;{extra}">{content}</div>'
        )

    # wires -------------------------------------------------------------
    def wire(self, pts, loop=False, head=True, radius=10, dashed=False):
        color = LOOP_INK if loop else ARROW
        width = 1.75 if loop else 1.5
        d = rounded_path(pts, radius)
        marker = f' marker-end="url(#{"hl" if loop else "hg"})"' if head else ""
        dash = ' stroke-dasharray="5 4"' if dashed else ""
        self.paths.append(
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"'
            f' stroke-linejoin="round"{dash}{marker}/>'
        )

    def line(self, x1, y1, x2, y2, color=LINE, width=1):
        self.paths.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"/>'
        )

    def render(self, path):
        markers = "".join(
            f'<marker id="{mid}" viewBox="0 0 10 10" refX="9.5" refY="5" markerWidth="10" markerHeight="10"'
            f' markerUnits="userSpaceOnUse" orient="auto"><path d="M0,1 L10,5 L0,9 z" fill="{col}"/></marker>'
            for mid, col in (("hg", ARROW), ("hl", LOOP_INK))
        )
        svg = (
            f'<svg class="wires" width="1200" height="{self.height}" viewBox="0 0 1200 {self.height}">'
            f"<defs>{markers}</defs>{''.join(self.paths)}</svg>"
        )
        doc = (
            "<!doctype html><html><head><meta charset='utf-8'>"
            f"<title>{self.title}</title><style>{CSS}</style></head><body>"
            f'<div class="page" style="height:{self.height}px">'
            f"<h1>{self.title}</h1><div class='sub'>{self.sub}</div>"
            f"{''.join(self.html)}{svg}</div></body></html>"
        )
        with open(path, "w", encoding="utf-8") as f:
            f.write(doc)


def rounded_path(pts, r):
    """Orthogonal polyline with rounded corners."""
    if len(pts) == 2 or r == 0:
        return "M" + " L".join(f"{x},{y}" for x, y in pts)
    out = [f"M{pts[0][0]},{pts[0][1]}"]
    for i in range(1, len(pts) - 1):
        (x0, y0), (x1, y1), (x2, y2) = pts[i - 1], pts[i], pts[i + 1]
        d1 = max(abs(x1 - x0), abs(y1 - y0))
        d2 = max(abs(x2 - x1), abs(y2 - y1))
        rr = min(r, d1 / 2, d2 / 2)
        sx = (x1 - x0) / d1 if d1 else 0
        sy = (y1 - y0) / d1 if d1 else 0
        ex = (x2 - x1) / d2 if d2 else 0
        ey = (y2 - y1) / d2 if d2 else 0
        out.append(f"L{x1 - sx * rr},{y1 - sy * rr}")
        out.append(f"Q{x1},{y1} {x1 + ex * rr},{y1 + ey * rr}")
    out.append(f"L{pts[-1][0]},{pts[-1][1]}")
    return " ".join(out)
