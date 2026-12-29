import sys

from lib import Page

OUT = sys.argv[1]

p = Page(
    "How the QA rounds go",
    "QA attacks the finished feature from the spec and the plan, the way a tester would. "
    "Its attack code lives outside the repository.",
    940,
)

PX, PR = 40, 880  # loop panel
p.panel(PX, 188, PR - PX, 712)

p.label(140, 120, 640, "<b>The program is written and simplified</b>", cls="ink", align="center")
p.label(140, 141, 640, "Round 1 runs at the same time as the performance and reliability checks.", align="center")
p.wire([(460, 166), (460, 212)])

p.box(200, 212, 520, 84,
      "<span><b>QA</b> lists its attacks on the feature, runs them and marks each one. "
      "From round 2 on, it runs them all again and adds new ones only for what changed.</span>")

# what QA found -------------------------------------------------------------
BUS = 324
CC, CB, CD, CA = 220, 467, 744, 1000
p.wire([(460, 296), (460, BUS)], head=False)
p.wire([(CC, BUS), (CA, BUS)], head=False, radius=0)

# column: a bug
BI = 566
p.wire([(CC, BUS), (CC, BI)])
p.label(CC + 10, BUS + 8, 150, "A bug", cls="ink")
p.box(110, BI, 220, 64, "<span>It becomes a <b>bug item</b></span>")
p.wire([(CC, BI + 64), (CC, 664)])
p.box(110, 664, 220, 64, "<span>An <b>implementer</b> fixes it, test first</span>")
p.wire([(CC, 728), (CC, 762)])
p.box(110, 762, 220, 64, "<span>The <b>task reviewer</b> checks the code and the test</span>")
p.label(352, 670, 260, "Bugs with one cause, or that break one promise, get one fix. Fixes in different files run in parallel.")
p.label(352, 748, 260, "After round 1, the accepted changes from the performance and reliability checks go in before the bug fixes, and the next round attacks them too.")
# loop back to the next round
p.wire([(110, 794), (70, 794), (70, 254), (200, 254)], loop=True)
p.label(110, 838, 300, "then the next QA round starts", cls="loopink")

# column: the spec is silent
p.wire([(CB, BUS), (CB, 372)])
p.label(CB + 10, BUS + 8, 236, "The spec does not say what is right", cls="ink")
p.box(352, 372, 230, 64, "<span>A <b>research agent</b> finds the cause</span>")
p.wire([(CB, 436), (CB, 460)])
p.box(352, 460, 230, 64, "<span><b>You</b> choose from the options</span>", kind="human")
p.wire([(CB, 524), (CB, BI + 32)], head=False)
p.label(CB + 10, 532, 130, "then it is handled as a bug", cls="ink")

# column: no new bugs
p.wire([(CD, BUS), (CD, 372)])
p.label(CD + 10, BUS + 8, 150, "No new bugs", cls="ink")
p.box(644, 372, 200, 48, "<span>Is everything clear?</span>", align="center")
p.wire([(684, 420), (684, BI + 32), (330, BI + 32)])
p.label(696, 432, 180,
        "No, if an earlier bug is back or a question still waits for you. Handle it as a bug.", cls="ink")
p.wire([(844, 396), (900, 396), (900, 478), (914, 478)])

# exits -----------------------------------------------------------------------
p.wire([(CA, BUS), (CA, 354)])
p.label(920, 358, 240, "It failed the same way before this feature: an old bug", cls="ink")
p.label(920, 402, 240, "<b>It goes to the final report and is not fixed here</b>", cls="ink")
p.label(920, 467, 240, "Yes, if every bug is fixed and nothing waits for you", cls="ink")
p.box(920, 515, 240, 64, "<span>The <b>code checks</b> run once, on all the fixes together</span>")
p.wire([(1160, 547), (1184, 547), (1184, 254), (720, 254)], loop=True)
p.label(890, 228, 286, "If code changes, QA attacks it", cls="loopink", align="right")
p.wire([(1000, 579), (1000, 613)])
p.label(920, 617, 240, "<b>QA is done and its attack folder is deleted</b>", cls="ink")

p.wire([(PR, 818), (920, 818)])
p.label(920, 742, 240, "After three rounds that still find bugs", cls="ink")
p.box(920, 786, 240, 64, "<span><b>You</b> get what is left and decide what happens next</span>", kind="human")

p.render(OUT)
