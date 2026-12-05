import sys

from lib import Page

OUT = sys.argv[1]

p = Page(
    "How the code checks go",
    "They run after each skeleton, on the whole branch after the last task, and on the fixes of each QA round.",
    1120,
)

L, R = 160, 620  # main column
CX = 390
HX = 800  # left edge of the boxes where you take part

p.label(L, 128, R - L, "<b>The tasks of a stage are complete</b>", cls="ink", align="center")
p.wire([(CX, 152), (CX, 176)])

p.box(L, 176, R - L, 56, "<span>The <b>simplifier</b> changes the code itself and commits</span>")
p.wire([(CX, 232), (CX, 268)])

# parallel checks ---------------------------------------------------------------
FY, FH = 268, 128
p.frame(L, FY, R - L, FH)
p.label(L + 16, FY + 12, R - L - 32, "They run at the same time.<br>They only propose changes, each into its own file.")
p.box(L + 16, FY + 60, 206, 52, "<span><b>Performance check</b></span>")
p.box(L + 238, FY + 60, 206, 52, "<span><b>Reliability check</b></span>")

QY = FY + 28
p.wire([(R, QY + 16), (HX, QY + 16)])
p.label(R + 8, QY - 8, 172, "a question for you", cls="ink", align="center")
p.box(HX, QY, 240, 64, "<span><b>You</b> answer it</span>", kind="human")
p.wire([(HX, QY + 48), (R, QY + 48)], loop=True)
p.label(R + 10, QY + 54, 172, "the agent that asked makes its change or writes &ldquo;no change&rdquo;",
        cls="loopink")

# no proposals bypass
BY = 452
RY = 820
p.wire([(R - 30, FY + FH), (R - 30, BY), (1110, BY), (1110, RY)])
p.label(860, BY - 22, 248, "No proposals: straight to the review", cls="ink", align="right")

# proposals path ------------------------------------------------------------
SY = 482
p.wire([(CX, FY + FH), (CX, SY)])
p.label(CX + 10, FY + FH + 16, 120, "Proposals", cls="ink")

p.box(L, SY, R - L, 64,
      "<span>The <b>simplifier</b> settles each one by the dispute rules and names the rule that decided it</span>")
p.wire([(R, SY + 32), (HX, SY + 32)])
p.label(R + 8, SY + 8, 172, "the rules do not settle it", cls="ink", align="center")
p.box(HX, SY, 240, 64, "<span><b>You</b> choose. You see the two sides and the cost of each.</span>", kind="human")

IY = SY + 100
p.wire([(CX, SY + 64), (CX, IY)])
p.wire([(920, SY + 64), (920, IY + 42), (R, IY + 42)])
p.box(L, IY, R - L, 84,
      "<span>A <b>new implementer</b> makes the accepted changes. A change in behaviour gets a test first; "
      "for the same behaviour, the existing tests prove it.</span>")

DY = IY + 128
p.wire([(CX, IY + 84), (CX, DY)])
p.label(CX + 10, IY + 92, 200, "on the whole branch only", cls="ink")
p.box(L, DY, R - L, 56,
      "<span>The <b>simplifier</b> looks for things solved twice across the blocks of work</span>")
# other stages skip the duplicate hunt
p.wire([(L + 30, IY + 84), (L + 30, IY + 106), (L - 30, IY + 106), (L - 30, RY - 24), (L + 30, RY - 24),
        (L + 30, RY)])
p.label(40, DY + 8, 86, "other stages", cls="ink", align="right")
p.wire([(CX, DY + 56), (CX, RY)])

# review ----------------------------------------------------------------------
p.frame(L, RY, 1160 - L, 128)
p.label(L + 16, RY + 12, 300, '<span class="head">Review</span>')
p.box(L + 16, RY + 48, 180, 64, "<span>The tests run once</span>")
p.wire([(L + 196, RY + 80), (L + 256, RY + 80)])
p.box(L + 256, RY + 48, 728, 64,
      "<span>The <b>task reviewer</b> checks all the changes. The simplifier's changes count as asked for, "
      "so they are judged only for broken behaviour.</span>")

# what comes next ---------------------------------------------------------------
BUS = RY + 162
p.wire([(CX, RY + 128), (CX, BUS)], head=False)
drops = [L + 130, 770, 1020]
p.wire([(drops[0], BUS), (drops[2], BUS)], head=False, radius=0)
EY = BUS + 38
p.wire([(drops[0], BUS), (drops[0], EY)])
for x in drops[1:]:
    p.wire([(x, BUS), (x, EY + 14)])
p.label(drops[0] + 10, BUS + 8, 200, "after a skeleton", cls="ink")
p.label(drops[1] + 10, BUS + 8, 200, "after the whole branch", cls="ink")
p.label(drops[2] + 10, BUS + 8, 130, "after the QA fixes", cls="ink")

p.box(L, EY, 260, 64,
      "<span><b>You</b> look at the skeleton. Your changes go in as new commits.</span>", kind="human")
p.wire([(L + 260, EY + 32), (L + 300, EY + 32)])
p.label(L + 306, EY + 21, 160, "<b>The next task starts</b>", cls="ink")
p.label(drops[1] - 110, EY + 21, 220, "<b>The QA rounds start</b>", cls="ink", align="center")
p.label(drops[2] - 130, EY + 21, 260, "<b>The next QA round starts</b>", cls="ink", align="center")

p.render(OUT)
