"""Builds the three README flow diagrams and renders them to PNG with headless Edge.

Run from PowerShell: python docs/graphs/render.py [one-task code-checks qa-rounds]
Edge started from Git Bash writes no file, so run it from PowerShell.
Each generator script writes docs/<name>.html; Edge then takes a 2x screenshot of the page.
docs/process.html and docs/safety-rings.html are written by hand and rendered separately
(see the comment at the top of each).
"""

import pathlib
import re
import subprocess
import sys
import tempfile

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
GRAPHS_FOLDER = pathlib.Path(__file__).resolve().parent
DOCS_FOLDER = GRAPHS_FOLDER.parent
PAGE_WIDTH = 1200
DIAGRAM_NAMES = ["one-task", "code-checks", "qa-rounds"]


def render_diagram(name: str) -> None:
    generator = GRAPHS_FOLDER / f"{name.replace('-', '_')}.py"
    page = DOCS_FOLDER / f"{name}.html"
    screenshot = DOCS_FOLDER / f"{name}.png"
    subprocess.run([sys.executable, generator.name, str(page)], cwd=GRAPHS_FOLDER, check=True)
    page_height = int(re.search(r'class="page" style="height:(\d+)px"', page.read_text(encoding="utf-8")).group(1))
    with tempfile.TemporaryDirectory() as edge_profile:
        subprocess.run(
            [EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
             f"--user-data-dir={edge_profile}", f"--window-size={PAGE_WIDTH},{page_height}",
             f"--screenshot={screenshot}", page.as_uri()],
            capture_output=True, check=True,
        )
    print(f"{screenshot.name}: {PAGE_WIDTH}x{page_height}")


if __name__ == "__main__":
    for diagram_name in sys.argv[1:] or DIAGRAM_NAMES:
        render_diagram(diagram_name)
