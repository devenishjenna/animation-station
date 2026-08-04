"""
Grade 9 — The Straight Line (y = mx + c)

Run with:      manim main.py
(manim.cfg sets `scene_names = Default`, so the scene class below is `Default`.)

The lesson is split into five short parts, one method each:
    1. title         — the heading
    2. general_form  — what m and c mean
    3. example_up    — reading m and c off y = 2x + 3, then drawing it
    4. example_abc   — calculating coordinates on y = -3x + 2
    5. recap         — the one line to remember

LAYOUT NOTE: manim.cfg renders LANDSCAPE (854x480 px), so the frame is 8 units
tall and about 14.2 units wide. Height is therefore the tight dimension, not
width — which is why the graph parts put the graph in a left column and the
working-out in a right column, side by side, instead of stacking them.
"""

from manim import *

# ── A consistent colour language for the whole lesson ────────────────────────
# Using the same colour for the same idea every time is the single biggest
# thing that makes an animated lesson easy to follow.
#
# These are custom hex values rather than manim's built-in constants because the
# background is WHITE: manim's defaults (GREEN, BLUE, ...) are pitched for a dark
# background and wash out badly on white. Each of these is darkened enough to
# stay legible.
INK = "#111111"    # body text, axes, and the plotted line — near-black
M_COL = "#1D4ED8"  # anything about the gradient, m
C_COL = "#15803D"  # anything about the y-intercept, c
HI = M_COL         # highlights and final answers; safe to reuse the blue here
                   # because m is never colour-coded in the same part as these

# The x-centres of the two columns used in parts 3 and 4. Naming them once keeps
# the graph and its explanation lined up consistently between both parts.
LEFT_COL = -3.9
RIGHT_COL = 3.6


def fit(mob, frac=0.92):
    """Shrink `mob` (never grow it) to `frac` of the frame width, then centre it.

    The `set_x(0)` at the end matters more than it looks: scaling happens about
    a group's own centre, so a lopsided group (an equation with a label hanging
    off one side, say) stays lopsided and can still poke out of the frame.
    Re-centring horizontally guarantees it cannot.
    """
    max_w = config.frame_width * frac
    if mob.width > max_w:
        mob.scale_to_fit_width(max_w)
    return mob.set_x(0)


def cap(mob, max_h):
    """Shrink `mob` if it is taller than `max_h`, and return it for chaining.

    Landscape's scarce dimension is height, so this is the counterpart to fit():
    it is what stops a four-line stack of working from running off the top and
    bottom of the frame.
    """
    if mob.height > max_h:
        mob.scale_to_fit_height(max_h)
    return mob


class Default(Scene):
    # ── entry point: just runs the five parts in order ───────────────────────
    def construct(self):
        # Text and MathTex default to WHITE, which is invisible on the white
        # background set in manim.cfg. set_default changes the class-wide
        # default once, so every piece of text below comes out dark without
        # needing color=INK repeated on every single call.
        Text.set_default(color=INK)
        MathTex.set_default(color=INK)

        self.title()
        self.general_form()
        self.example_up()
        self.example_abc()
        self.recap()

    # ── shared helpers ───────────────────────────────────────────────────────
    def wipe(self):
        """Fade out everything currently on screen, ready for the next part."""
        if self.mobjects:
            self.play(*[FadeOut(m) for m in self.mobjects])

    def steps(self, *lines, font_size=36):
        """Build a left-aligned stack of working-out lines for the right column.

        Each argument is a LaTeX string; returns the VGroup already height-capped
        and parked in the right-hand column, beside the graph.
        """
        g = VGroup(*[MathTex(t, font_size=font_size) for t in lines])
        g.arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        return cap(g, 4.4).move_to([RIGHT_COL, -0.6, 0])

    def show_steps(self, group, run_time=0.7):
        """Write out a stack of working lines one at a time, with a beat between."""
        for line in group:
            self.play(Write(line), run_time=run_time)
            self.wait(0.4)

    # ── 1. title ─────────────────────────────────────────────────────────────
    def title(self):
        heading = Text("Straight Line", weight=BOLD, font_size=72)
        rule = Underline(heading, buff=0.2, color=M_COL)

        self.play(Write(heading))
        self.play(Create(rule))
        self.wait(1)
        self.wipe()

    # ── 2. what m and c actually mean ────────────────────────────────────────
    def general_form(self):
        # MathTex splits on the strings you pass in, so each piece is separately
        # indexable: eq[0] is "y", eq[2] is "m", eq[5] is "c", and so on.
        eq = MathTex("y", "=", "m", "x", "+", "c", font_size=96)
        eq[2].set_color(M_COL)
        eq[5].set_color(C_COL)

        # Arrows point UP from below at m and c. The sideways shifts fan the two
        # labels apart: m and c sit close together in the equation, so without
        # this the two words would overlap even in a wide frame.
        def pointer(part, text, colour, sideways):
            label = Text(text, font_size=34, color=colour)
            label.next_to(part, DOWN, buff=1.3).shift(sideways)
            arrow = Arrow(
                label.get_top(), part.get_bottom() + DOWN * 0.1,
                buff=0.15, color=colour, stroke_width=4,
                max_tip_length_to_length_ratio=0.2,
            )
            return VGroup(arrow, label)

        m_ptr = pointer(eq[2], "gradient", M_COL, LEFT * 1.6)
        c_ptr = pointer(eq[5], "y-intercept", C_COL, RIGHT * 1.4)

        header = fit(VGroup(eq, m_ptr, c_ptr))

        # --- fact box 1: the SIGN of m tells you which way the line leans -----
        # Two tiny line segments do the explaining better than any words: one
        # drawn bottom-left to top-right, one drawn top-left to bottom-right.
        def lean(label, start, end):
            seg = Line(start, end, color=M_COL, stroke_width=6)
            return VGroup(MathTex(label, font_size=40, color=M_COL), seg).arrange(RIGHT, buff=0.3)

        rising = lean("m > 0", DOWN * 0.32 + LEFT * 0.32, UP * 0.32 + RIGHT * 0.32)
        falling = lean("m < 0", UP * 0.32 + LEFT * 0.32, DOWN * 0.32 + RIGHT * 0.32)
        pair = VGroup(rising, falling).arrange(RIGHT, buff=0.8)
        box1 = VGroup(pair, SurroundingRectangle(pair, color=M_COL, buff=0.3, corner_radius=0.1))

        # --- fact box 2: c is simply where the line meets the y-axis ---------
        c_words = VGroup(
            MathTex("c", font_size=48, color=C_COL),
            Text("where the line crosses the y-axis", font_size=28),
        ).arrange(RIGHT, buff=0.35)
        box2 = VGroup(c_words, SurroundingRectangle(c_words, color=C_COL, buff=0.3, corner_radius=0.1))

        # The wide frame lets the two fact boxes sit side by side rather than
        # stacked, which keeps them well clear of the equation above.
        boxes = fit(VGroup(box1, box2).arrange(RIGHT, buff=0.9))

        # Everything is built before anything is positioned, so the equation and
        # the fact boxes can be stacked and then centred as a single unit —
        # otherwise this part sits in the top half with dead space beneath it.
        VGroup(header, boxes).arrange(DOWN, buff=1.0).move_to(ORIGIN)

        self.play(Write(eq))
        self.wait(0.5)
        self.play(GrowArrow(m_ptr[0]), FadeIn(m_ptr[1], shift=UP * 0.2))
        self.play(GrowArrow(c_ptr[0]), FadeIn(c_ptr[1], shift=UP * 0.2))
        self.wait(1)
        self.play(FadeIn(box1[1]), Write(pair))
        self.wait(1.2)
        self.play(FadeIn(box2[1]), Write(c_words))
        self.wait(1.8)
        self.wipe()

    # ── 3. reading m and c off an equation, then drawing the line ────────────
    def example_up(self):
        # Same six-part split as before so the colours line up with part 2.
        eq = MathTex("y", "=", "2", "x", "+", "3", font_size=64)
        eq[2].set_color(M_COL)
        eq[5].set_color(C_COL)

        # A faint reminder of the general form, sitting above the example.
        ghost = MathTex("y = mx + c", font_size=34, color=GREY)
        VGroup(ghost, eq).arrange(DOWN, buff=0.2).to_edge(UP, buff=0.35)

        self.play(FadeIn(ghost), Write(eq))
        # Indicate = a quick pulse, useful for "look at THIS bit".
        self.play(Indicate(eq[2], color=M_COL, scale_factor=1.5))
        self.play(Indicate(eq[5], color=C_COL, scale_factor=1.5))
        self.wait(0.5)

        # --- left column: the axes ------------------------------------------
        # x_length / y_length are in frame units, so they are what actually
        # controls the on-screen size of the graph (x_range alone would not).
        ax = Axes(
            x_range=[-3, 3, 1], y_range=[-2, 8, 2],
            x_length=5.0, y_length=5.0,
            tips=False,
            axis_config={"include_numbers": True, "font_size": 22, "stroke_width": 2},
        ).move_to([LEFT_COL, -0.8, 0])
        # set_color recolours the axis lines, ticks AND the printed numbers in
        # one go — those numbers are separate mobjects that would otherwise stay
        # white and vanish against the background.
        ax.set_color(INK)

        # --- right column: the method, revealed one step at a time -----------
        # Each note is colour-matched to the part of the graph it describes, and
        # fades in just before that step is animated.
        read_off = VGroup(
            MathTex("m = 2", font_size=48, color=M_COL),
            MathTex("c = 3", font_size=48, color=C_COL),
        ).arrange(RIGHT, buff=1.0)
        notes = VGroup(
            Text("1.  Start at c, on the y-axis", font_size=28, color=C_COL),
            Text("2.  Use m: along 1, up 2", font_size=28, color=M_COL),
            Text("3.  Join them and extend", font_size=28, color=INK),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        VGroup(read_off, notes).arrange(DOWN, buff=0.8).move_to([RIGHT_COL, -0.8, 0])

        self.play(Write(read_off))
        self.play(Create(ax), run_time=1.5)

        # Step 1: plot c — the starting point on the y-axis.
        # ax.c2p ("coords to point") converts graph coordinates into screen
        # coordinates; you need it any time you place something on the axes.
        # The generous LEFT buff clears the column of y-axis numbers, which are
        # printed immediately left of the axis and would otherwise be covered.
        c_dot = Dot(ax.c2p(0, 3), color=C_COL)
        c_lbl = MathTex("(0,3)", font_size=32, color=C_COL).next_to(c_dot, LEFT, buff=0.5)
        self.play(FadeIn(notes[0], shift=RIGHT * 0.2))
        self.play(FadeIn(c_dot, scale=2), Write(c_lbl))
        self.wait(0.8)

        # Step 2: use m as a "recipe" — along 1, up 2 — to find a second point.
        run = Line(ax.c2p(0, 3), ax.c2p(1, 3), color=M_COL, stroke_width=5)
        rise = Line(ax.c2p(1, 3), ax.c2p(1, 5), color=M_COL, stroke_width=5)
        run_lbl = MathTex("1", font_size=30, color=M_COL).next_to(run, DOWN, buff=0.12)
        rise_lbl = MathTex("2", font_size=30, color=M_COL).next_to(rise, RIGHT, buff=0.12)

        self.play(FadeIn(notes[1], shift=RIGHT * 0.2))
        self.play(Create(run), Write(run_lbl))
        self.play(Create(rise), Write(rise_lbl))
        self.play(FadeIn(Dot(ax.c2p(1, 5), color=M_COL), scale=2))
        self.wait(0.8)

        # Step 3: join them up and extend — that is the whole line.
        line = ax.plot(lambda x: 2 * x + 3, x_range=[-2.4, 2.4], color=INK, stroke_width=5)
        self.play(FadeIn(notes[2], shift=RIGHT * 0.2))
        self.play(Create(line), run_time=1.5)
        self.wait(1.5)
        self.wipe()

    # ── 4. calculating coordinates: y = -3x + 2 ──────────────────────────────
    def example_abc(self):
        eq = MathTex("y = -3x + 2", font_size=56)
        task = Text("Find the coordinates of A, B and C", font_size=30)
        VGroup(eq, task).arrange(DOWN, buff=0.25).to_edge(UP, buff=0.35)
        self.play(Write(eq), FadeIn(task))
        self.wait(1)

        # A tall, narrow set of axes: this line drops fast (m = -3), so the
        # y-range has to reach -8 while the x-range only needs -1 to 4. In
        # landscape it lives in the left column with the working beside it, so
        # the two never compete for the same space.
        ax = Axes(
            x_range=[-1, 4, 1], y_range=[-8, 3, 2],
            x_length=4.0, y_length=4.8,
            tips=False,
            axis_config={"include_numbers": True, "font_size": 20, "stroke_width": 2},
        ).move_to([LEFT_COL, -0.9, 0])
        ax.set_color(INK)  # axes, ticks and numbers — see the note in part 3
        line = ax.plot(lambda x: -3 * x + 2, x_range=[-0.5, 3.3], color=INK, stroke_width=5)

        self.play(Create(ax), run_time=1.2)
        self.play(Create(line), run_time=1.2)

        def mark(x, y, name):
            """Drop a labelled dot on the graph at graph-coordinates (x, y).

            Labels always go UP+RIGHT (UR): every one of these three points sits
            on an axis or near one, and UR is the one direction that misses both
            the axis numbers and the line itself, which falls away to the right.
            """
            dot = Dot(ax.c2p(x, y), color=HI, radius=0.06)
            lbl = MathTex(name, font_size=30, color=HI).next_to(dot, UR, buff=0.05)
            return VGroup(dot, lbl)

        # --- A: the y-intercept — substitute x = 0 --------------------------
        w = self.steps(r"\text{A: on the } y\text{-axis, } x = 0",
                       r"y = -3(0) + 2 = 2",
                       r"\therefore A(0,\,2)")
        self.show_steps(w)
        self.play(FadeIn(mark(0, 2, "A"), scale=2))
        self.wait(1.2)
        self.play(FadeOut(w))

        # --- B: the x-intercept — substitute y = 0 and solve ----------------
        w = self.steps(r"\text{B: on the } x\text{-axis, } y = 0",
                       r"0 = -3x + 2",
                       r"3x = 2 \quad\Rightarrow\quad x = \tfrac{2}{3}",
                       r"\therefore B\left(\tfrac{2}{3},\,0\right)")
        self.show_steps(w)
        self.play(FadeIn(mark(2 / 3, 0, "B"), scale=2))
        self.wait(1.2)
        self.play(FadeOut(w))

        # --- C: any other point — substitute the x you are given ------------
        w = self.steps(r"\text{C: substitute } x = 3",
                       r"y = -3(3) + 2",
                       r"y = -9 + 2 = -7",
                       r"\therefore C(3,\,-7)")
        self.show_steps(w)
        self.play(FadeIn(mark(3, -7, "C"), scale=2))
        self.wait(2)
        self.wipe()

    # ── 5. recap ─────────────────────────────────────────────────────────────
    def recap(self):
        eq = MathTex("y", "=", "m", "x", "+", "c", font_size=90)
        eq[2].set_color(M_COL)
        eq[5].set_color(C_COL)

        points = VGroup(
            Text("m — how steep, and which way", font_size=34, color=M_COL),
            Text("c — where it cuts the y-axis", font_size=34, color=C_COL),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT)

        card = fit(VGroup(eq, points).arrange(DOWN, buff=0.9))

        self.play(Write(card[0]))
        self.play(FadeIn(points[0], shift=UP * 0.2))
        self.play(FadeIn(points[1], shift=UP * 0.2))
        self.wait(2.5)
