# Grade 9 — The Straight Line (y = mx + c)

from manim import *

INK = "#111111"    # black
M_COL = "#1D4ED8"  # blue, for m
C_COL = "#15803D"  # green, for c
HI = M_COL         # for points and answers

LEFT_COL = -3.7    # x position of the left column
RIGHT_COL = 3.6    # x position of the right column


def shrink(mob, max_w=None, max_h=None):
    """Make mob smaller if it is wider or taller than the size given."""
    factors = [1.0]
    if max_w:
        factors.append(max_w / mob.width)
    if max_h:
        factors.append(max_h / mob.height)
    scale = min(factors)
    return mob.scale(scale) if scale < 1 else mob


class Default(Scene):
    def construct(self):
        # Text is white by default, so make it black for the white background.
        Text.set_default(color=INK)
        MathTex.set_default(color=INK)

        # Run the four parts in order.
        self.general_form()
        self.example_up()
        self.example_abc()
        self.recap()

    def wipe(self):
        """Fade everything out before the next part."""
        if self.mobjects:
            self.play(*[FadeOut(m) for m in self.mobjects])

    def steps(self, *lines, font_size=36):
        """Make a stack of working-out lines for the right column."""
        g = VGroup(*[MathTex(t, font_size=font_size) for t in lines])
        g.arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        return shrink(g, max_h=4.4).move_to([RIGHT_COL, -0.6, 0])

    def show_steps(self, group, run_time=0.7):
        """Write the lines one at a time."""
        for line in group:
            self.play(Write(line), run_time=run_time)
            self.wait(0.4)

    # Part 1: what m and c mean
    def general_form(self):
        # A big line with two dots on it, on the left.
        sketch = Line([-6.1, -2.5, 0], [-1.3, 2.5, 0], color=INK, stroke_width=9)
        dots = VGroup(*[Dot(sketch.point_from_proportion(t), color=M_COL, radius=0.13)
                        for t in (0.22, 0.78)])

        # The formula, on the right.
        eq = MathTex("y", "=", "m", "x", "+", "c", font_size=80)
        eq[2].set_color(M_COL)
        eq[5].set_color(C_COL)

        # Labels sit below the formula, pushed out to either side.
        grad = Text("gradient", font_size=30, color=M_COL)
        yint = Text("y-intercept", font_size=30, color=C_COL)
        grad.next_to(eq, DOWN, buff=1.15).align_to(eq, LEFT).shift(LEFT * 0.55)
        yint.next_to(eq, DOWN, buff=1.15).align_to(eq, RIGHT).shift(RIGHT * 0.55)

        # An arrow from a label up to a letter. ROUND makes the ends soft.
        def pointer(label, target, colour):
            return Arrow(
                label.get_top() + UP * 0.06, target.get_bottom() + DOWN * 0.1,
                buff=0.1, color=colour, stroke_width=10,
                max_tip_length_to_length_ratio=0.3,
                max_stroke_width_to_length_ratio=999,
                cap_style=CapStyleType.ROUND, joint_type=LineJointType.ROUND,
            )

        arrows = VGroup(pointer(grad, eq[2], M_COL), pointer(yint, eq[5], C_COL))
        formula = VGroup(eq, grad, yint, arrows)

        # A label with a sloping line next to it.
        def lean(label, start, end):
            seg = Line(start, end, color=M_COL, stroke_width=7)
            return VGroup(MathTex(label, font_size=38, color=M_COL), seg).arrange(RIGHT, buff=0.28)

        # What goes inside the two boxes.
        m_body = VGroup(
            lean("m > 0", DOWN * 0.3 + LEFT * 0.3, UP * 0.3 + RIGHT * 0.3),
            lean("m < 0", UP * 0.3 + LEFT * 0.3, DOWN * 0.3 + RIGHT * 0.3),
        ).arrange(RIGHT, buff=0.7)
        c_body = VGroup(
            MathTex("c", font_size=44, color=C_COL),
            Text("where the line crosses the y-axis", font_size=28, color=C_COL),
        ).arrange(RIGHT, buff=0.3)

        # One size for both boxes, taken from the bigger contents.
        w = max(m_body.width, c_body.width) + 0.7
        h = max(m_body.height, c_body.height) + 0.55

        def boxed(body, colour):
            frame = RoundedRectangle(width=w, height=h, corner_radius=0.2,
                                     color=colour, stroke_width=5)
            return VGroup(frame, body.move_to(frame))

        m_box, c_box = boxed(m_body, M_COL), boxed(c_body, C_COL)
        boxes = VGroup(m_box, c_box).arrange(DOWN, buff=0.4)

        # Stack the formula above the boxes and put it all in the right column.
        column = shrink(VGroup(formula, boxes).arrange(DOWN, buff=0.8), max_w=6.7, max_h=7.2)
        column.move_to([RIGHT_COL, 0, 0])
        VGroup(sketch, dots).set_y(0)

        # Dots first, then the line joining them.
        self.play(FadeIn(dots, scale=2))
        self.wait(0.4)
        self.play(Create(sketch), run_time=1.3)
        self.play(Write(eq))
        self.wait(0.4)
        self.play(GrowArrow(arrows[0]), FadeIn(grad, shift=UP * 0.2))
        self.play(GrowArrow(arrows[1]), FadeIn(yint, shift=UP * 0.2))
        self.wait(1)

        # FadeIn brings each fact in as one piece instead of writing it out.
        self.play(FadeIn(m_box[0]), FadeIn(m_body[0]))
        self.wait(1.2)
        self.play(FadeIn(m_body[1]))
        self.wait(1.2)
        self.play(FadeIn(c_box[0]), FadeIn(c_body))
        self.wait(1.8)
        self.wipe()

    # Part 2: draw y = 2x + 3
    def example_up(self):
        eq = MathTex("y", "=", "2", "x", "+", "3", font_size=64)

        # A faded copy of the general formula.
        general = MathTex("y", "=", "m", "x", "+", "c", font_size=46)
        general[2].set_color(M_COL)
        general[5].set_color(C_COL)
        general.set_opacity(0.4)

        read_off = VGroup(
            MathTex("m = 2", font_size=54, color=M_COL),
            MathTex("c = 3", font_size=54, color=C_COL),
        ).arrange(DOWN, buff=0.55, aligned_edge=LEFT)

        # Lay the whole right column out now, so nothing moves later on.
        header = VGroup(general, eq).arrange(DOWN, buff=0.3)
        VGroup(header, read_off).arrange(DOWN, buff=1.1).move_to([RIGHT_COL, 0.4, 0])

        # The axes. x_length and y_length set how big they are on screen.
        ax = Axes(
            x_range=[-3, 3, 1], y_range=[-2, 8, 2],
            x_length=5.4, y_length=5.2,
            tips=False,
            axis_config={"include_numbers": True, "font_size": 22, "stroke_width": 2},
        ).move_to([LEFT_COL, -0.6, 0])
        ax.set_color(INK)  # colours the lines, ticks and numbers
        line = ax.plot(lambda x: 2 * x + 3, x_range=[-2.4, 2.4], color=INK, stroke_width=6)

        self.play(Write(eq))
        self.play(FadeIn(ax), run_time=1.0)  # fades in as one piece
        self.play(Create(line), run_time=1.4)

        # A dot with its coordinates next to it. c2p turns (x, y) into a
        # position on the axes.
        def point(x, y, direction, buff):
            dot = Dot(ax.c2p(x, y), color=HI, radius=0.07)
            lbl = MathTex(f"({x},{y})", font_size=30, color=HI).next_to(dot, direction, buff=buff)
            return VGroup(dot, lbl)

        # The big left buff keeps the label off the y-axis numbers.
        for p in (point(0, 3, LEFT, 0.5), point(2, 7, RIGHT, 0.15)):
            self.play(FadeIn(p, scale=2))
            self.wait(0.4)
        self.wait(0.8)

        self.play(FadeIn(general, shift=DOWN * 0.2))
        self.wait(0.6)

        # Indicate gives the matching number a quick pulse.
        for answer, part, colour in ((read_off[0], eq[2], M_COL), (read_off[1], eq[5], C_COL)):
            self.play(Indicate(part, color=colour, scale_factor=1.6))
            part.set_color(colour)
            self.play(FadeIn(answer, shift=LEFT * 0.2))
            self.wait(0.5)
        self.wait(1.5)
        self.wipe()

    # Part 3: work out the coordinates on y = -3x + 2
    def example_abc(self):
        eq = MathTex("y = -3x + 2", font_size=56)
        task = Text("Find the coordinates of A, B and C", font_size=30)
        VGroup(eq, task).arrange(DOWN, buff=0.25).to_edge(UP, buff=0.35)
        self.play(Write(eq), FadeIn(task))
        self.wait(1)

        # Tall and narrow, because this line drops quickly.
        ax = Axes(
            x_range=[-1, 4, 1], y_range=[-8, 3, 2],
            x_length=4.0, y_length=4.8,
            tips=False,
            axis_config={"include_numbers": True, "font_size": 20, "stroke_width": 2},
        ).move_to([LEFT_COL, -0.9, 0])
        ax.set_color(INK)
        line = ax.plot(lambda x: -3 * x + 2, x_range=[-0.5, 3.3], color=INK, stroke_width=6)

        self.play(FadeIn(ax), run_time=1.0)
        self.play(Create(line), run_time=1.2)

        # A dot with a letter next to it. UR keeps the letter clear of the
        # axis numbers and the line.
        def mark(x, y, name):
            dot = Dot(ax.c2p(x, y), color=HI, radius=0.07)
            lbl = MathTex(name, font_size=32, color=HI).next_to(dot, UR, buff=0.05)
            return VGroup(dot, lbl)

        # Put all three points on the line before working any of them out.
        self.play(FadeIn(VGroup(mark(0, 2, "A"), mark(2 / 3, 0, "B"),
                                mark(3, -7, r"C(3,\,?)")), scale=1.5))
        self.wait(1.2)

        # A: on the y-axis, so x = 0.
        w = self.steps(r"\text{A: on the } y\text{-axis, } x = 0",
                       r"y = -3(0) + 2 = 2",
                       r"\therefore A(0,\,2)")
        self.show_steps(w)
        self.wait(1.2)
        self.play(FadeOut(w))

        # B: on the x-axis, so y = 0.
        w = self.steps(r"\text{B: on the } x\text{-axis, } y = 0",
                       r"0 = -3x + 2",
                       r"3x = 2 \quad\Rightarrow\quad x = \tfrac{2}{3}",
                       r"\therefore B\left(\tfrac{2}{3},\,0\right)")
        self.show_steps(w)
        self.wait(1.2)
        self.play(FadeOut(w))

        # C: put the given x into the equation.
        w = self.steps(r"\text{C: substitute } x = 3",
                       r"y = -3(3) + 2",
                       r"y = -9 + 2 = -7",
                       r"\therefore C(3,\,-7)")
        self.show_steps(w)
        self.wait(2)
        self.wipe()

    # Part 4: recap
    def recap(self):
        eq = MathTex("y", "=", "m", "x", "+", "c", font_size=90)
        eq[2].set_color(M_COL)
        eq[5].set_color(C_COL)

        points = VGroup(
            Text("m — how steep, and which way", font_size=34, color=M_COL),
            Text("c — where it cuts the y-axis", font_size=34, color=C_COL),
        ).arrange(DOWN, buff=0.45, aligned_edge=LEFT)

        card = VGroup(eq, points).arrange(DOWN, buff=0.9)
        shrink(card, max_w=config.frame_width * 0.9).move_to(ORIGIN)

        self.play(Write(eq))
        self.play(FadeIn(points[0], shift=UP * 0.2))
        self.play(FadeIn(points[1], shift=UP * 0.2))
        self.wait(2.5)
