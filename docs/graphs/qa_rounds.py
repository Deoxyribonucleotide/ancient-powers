import sys

from lib import Page

OUT = sys.argv[1]

p = Page(
    "How the QA rounds go",
    "QA attacks the finished feature from the spec and the plan, the way a tester would. "
    "Its attack code lives outside the repository.",
    1020,
)

PX, PR = 40, 880  # loop panel
p.panel(PX, 168, PR - PX, 812)

p.label(200, 128, 520, "<b>The code checks on the whole branch are done</b>", cls="ink", align="center")
p.wire([(460, 152), (460, 192)])

p.box(200, 192, 520, 80,
      "<span><b>QA</b> attacks the feature. From round 2 on, it runs all its old attacks again "
      "and writes new ones only for what changed.</span>")

# what QA found -------------------------------------------------------------
BUS = 306
CC, CB, CD, CA = 220, 467, 744, 1000
p.wire([(460, 272), (460, BUS)], head=False)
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
p.label(352, 728, 220, "Bugs in different files are fixed in parallel.")
p.wire([(CC, 826), (CC, 860)])
p.box(110, 860, 220, 64, "<span>The <b>code checks</b> run on the fixes only</span>")
# loop back to the next round
p.wire([(110, 892), (70, 892), (70, 232), (200, 232)], loop=True)
p.label(110, 932, 300, "then the next QA round starts", cls="loopink")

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
p.wire([(CA, BUS), (CA, 340)])
p.label(920, 344, 240, "It fails the same way on the base branch: an old bug", cls="ink")
p.label(920, 392, 240, "<b>It goes to the final report and is not fixed here</b>", cls="ink")
p.label(920, 467, 240, "Yes, if every bug is fixed and nothing waits for you", cls="ink")
p.label(920, 515, 240, "<b>QA is done and its attack folder is deleted</b>", cls="ink")

p.wire([(PR, 818), (920, 818)])
p.label(920, 742, 240, "After three rounds that still find bugs", cls="ink")
p.box(920, 786, 240, 64, "<span><b>You</b> get what is left and decide what happens next</span>", kind="human")

p.render(OUT)
