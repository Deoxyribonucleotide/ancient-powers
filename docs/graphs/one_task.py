import sys

from lib import Page

OUT = sys.argv[1]

p = Page(
    "How one task goes",
    "Every plan task, bug and fix runs this loop. The coordinator only routes the work. "
    "It never reads or changes the code.",
    1150,
)

# ---- spine -----------------------------------------------------------------
SY, SH = 430, 100  # spine top, height
MID = SY + SH // 2
p.panel(212, 370, 718, 284)

p.label(40, MID - 30, 132, "<b>Task file</b><br>the plan's header and this task only", cls="ink")
p.wire([(182, MID), (236, MID)])

p.box(236, SY, 180, SH, "<span><b>Implementer</b> writes the code and its tests, and commits</span>")
p.wire([(416, MID), (486, MID)])
p.label(416, MID - 24, 70, '<span class="status"><span style="font-weight:400">If</span> DONE</span>', align="center")

p.box(486, SY, 130, SH, "<span><b>Full test suite</b> runs</span>")
p.wire([(616, MID), (676, MID)])
p.label(616, MID - 24, 60, "Green", align="center", cls="ink")

p.box(676, SY, 230, SH, "<span><b>Task reviewer</b> reads the code first, the implementer's report second</span>")
p.wire([(906, MID), (1030, MID)])
p.label(912, MID - 44, 112, "Approved, nothing open", align="center", cls="ink")
p.label(1036, MID - 11, 124, "<b>Task complete</b>", cls="ink")

# test red -> implementer
p.wire([(551, SY + SH), (551, 556), (360, 556), (360, SY + SH)], loop=True)
p.label(372, 560, 80, "Red", cls="loopink")
# findings -> implementer
p.wire([(740, SY + SH), (740, 596), (290, 596), (290, SY + SH)], loop=True)
p.label(302, 602, 600, "Findings: the same implementer fixes them.<br>"
        "If any finding was bigger than Minor, the reviewer checks again.", cls="loopink")
# green after minor-only findings -> complete, no second review
p.wire([(530, SY), (530, 400), (1098, 400), (1098, MID - 14)], loop=False)
p.label(540, 378, 390, "Green, and all findings were Minor. No second review.", cls="ink")

# ---- implementer stops -----------------------------------------------------
R1, R2 = 140, 236
p.wire([(262, SY), (262, R1 + 35), (470, R1 + 35)])
p.label(274, R1 - 4, 190, '<span class="status"><span style="font-weight:400">If</span> BLOCKED</span><br>by a tool or the environment')
p.box(470, R1, 300, 70, "<span>The <b>coordinator</b> reruns the command or starts the service</span>")
p.wire([(770, R1 + 35), (880, R1 + 35)])
p.label(776, R1 + 12, 100, "still broken", align="center", cls="ink")
p.box(880, R1, 280, 70, "<span><b>You</b> get the command and its error</span>", kind="human")

p.wire([(318, SY), (318, R2 + 35), (500, R2 + 35)])
p.label(328, R2 - 4, 170, '<span class="status"><span style="font-weight:400">If</span> NEEDS_CONTEXT</span><br>it stopped on something')
p.box(500, R2, 460, 70,
      "<span>A <b>research agent</b> finds what is missing, or the stop becomes a plan change</span>")
p.wire([(550, R2 + 70), (550, 328), (396, 328), (396, SY)], loop=True)
p.label(408, 336, 220, "then the implementer goes on", cls="loopink")

# ---- stuck -----------------------------------------------------------------
FY = 690
p.frame(40, FY, 500, 420)
p.wire([(290, 654), (290, FY)])
p.label(64, FY + 18, 460, '<span class="head">When the fix loop gets stuck, it stops</span>')

y = FY + 64
p.label(64, y, 460, "The implementer refuses a finding.", cls="ink")
p.box(64, y + 28, 220, 60, "<span>The <b>task reviewer</b> judges the reason</span>")
p.wire([(284, y + 58), (396, y + 58)])
p.label(288, y + 18, 106, "serious and still open", align="center", cls="ink")
p.box(396, y + 28, 120, 60, "<span><b>You</b> decide</span>", kind="human")

y += 112
p.label(64, y, 460, "The same finding is still there after two fixes. No third try.", cls="ink")
p.box(64, y + 28, 452, 60, "<span>A <b>research agent</b> finds the assumption both fixes shared</span>")

y += 112
p.label(64, y, 460, "Round 3 of review brings new findings. The loop stops.", cls="ink")
p.box(64, y + 28, 230, 60, "<span>The serious ones go to <b>you</b></span>", kind="human")

# ---- other sections ----------------------------------------------------------
p.frame(580, FY, 580, 420)
p.wire([(860, SY + SH), (860, FY)])
p.label(604, FY + 18, 520, '<span class="head">Other sections of the review go elsewhere</span>')

cols = [604, 784, 964]
CW = 172
hy = FY + 64
p.label(cols[0], hy, CW, "<b>&ldquo;Not checked&rdquo;</b>", cls="ink")
p.label(cols[1], hy, CW, "<b>&ldquo;Plan change&rdquo;</b>", cls="ink")
p.label(cols[2], hy, CW, "<b>&ldquo;Outside the task&rdquo;</b>", cls="ink")


def leaf(col, y, cond, text, kind="agent"):
    if cond:
        p.label(col, y, CW, cond)
        y += 22
    p.box(col, y, CW, 62, f"<span>{text}</span>", kind=kind)


ly = hy + 32
leaf(cols[0], ly, "", "A <b>research agent</b> checks it, read-only")
p.label(cols[1], ly, CW, "The domain, or a name you approved")
leaf(cols[1], ly + 42, "", "<b>You</b>", kind="human")
leaf(cols[1], ly + 116, "The approach", "The <b>performance or reliability check</b>")
leaf(cols[1], ly + 212, "Any other name", "The <b>naming agent</b>")
leaf(cols[2], ly, "Bug from an earlier task", "Its own <b>fix</b>, in this same loop")
leaf(cols[2], ly + 96, "Bug in old code", "The <b>final report</b>")

p.render(OUT)

