# Untitled — exported by Manim Formula Editor for ManimCE 0.22.
# Render at 1920×1080, 60 fps:
#     manim -r 1920,1080 --fps 60 Untitledtcomp.py Untitledtcomp
# Every play and wait lasts a whole number of frames at 60 fps, so the video has
# exactly 1230 frames, like the editor's video export.
from manim import *


def _glyphs(tex, layout):
    """The glyphs of `tex` in the editor's order. That order (MathJax's, or another
    template's) can differ from Manim's, so the glyphs are matched by position: `layout`
    holds each glyph's (x, y, width, height) relative to the formula centre, divided by the
    formula height, and every real glyph is assigned to one entry with the least total
    distance. Entries without a counterpart get an empty VMobject."""
    from scipy.optimize import linear_sum_assignment

    real = tex.family_members_with_points()
    glyphs = [VMobject() for _ in layout]
    if len(real) != len(layout):
        print(f"Warning: Manim made {len(real)} glyphs of a formula the editor split into "
              f"{len(layout)}; unmatched glyphs are not animated.")
    if not real or not layout:
        return glyphs  # nothing to match (a formula without ink, such as \quad)
    centre, height = tex.get_center(), tex.get_height()
    if height < 1e-6:
        height = 1.0  # a flat mobject (a rule): the editor's layout is divided by 1 then too
    have = np.array([
        [*((g.get_center() - centre)[:2] / height), g.get_width() / height, g.get_height() / height]
        for g in real
    ])
    want = np.array(layout, dtype=float)
    cost = np.linalg.norm(want[:, None, :] - have[None, :, :], axis=2)
    for i, j in zip(*linear_sum_assignment(cost)):
        glyphs[i] = real[j]
    return glyphs


class _Part(Animation):
    """Plays the stretch [a0, a1] of `anim` (fractions of its run time) inside one
    self.play, so that animations that overlap in time can start and end between plays.
    The animation begins in its part with a0 == 0 and finishes (and leaves or enters the
    scene) in its part with a1 == 1; it keeps its own rate function and lag throughout."""

    def __init__(self, anim, a0, a1):
        self.anim, self.a0, self.a1 = anim, a0, a1
        super().__init__(anim.mobject, rate_func=linear)

    def begin(self):
        if self.a0 == 0:
            self.anim.begin()

    def _setup_scene(self, scene):  # ManimCE: introducers add their mobject here
        if self.a0 == 0:
            self.anim._setup_scene(scene)

    def is_introducer(self):  # ManimCE
        return self.anim.is_introducer()

    def interpolate(self, alpha):
        self.anim.interpolate(self.a0 + (self.a1 - self.a0) * alpha)

    def update_mobjects(self, dt):  # ManimCE
        self.anim.update_mobjects(dt)

    def update_reference_mobjects(self, dt, **kwargs):  # ManimGL
        self.anim.update_reference_mobjects(dt, **kwargs)

    def finish(self):
        if self.a1 == 1:
            self.anim.finish()
        else:
            self.anim.interpolate(self.a1)

    def clean_up_from_scene(self, scene):
        if self.a1 == 1:
            self.anim.clean_up_from_scene(scene)


class Untitledtcomp(Scene):
    def construct(self):
        self.camera.background_color = "#000000"

        # f5: N_n\approx\frac{N}{2^n}
        f5 = MathTex(r"N_n\approx\frac{N}{2^n}")
        f5_g = _glyphs(f5, [
            (-0.7538, 0.0024, 0.4191, 0.334), (-0.4658, -0.1633, 0.1933, 0.1568), (-0.012, -0.033, 0.3262, 0.2093), (0.6757, 0.333, 0.4191, 0.334),
            (0.5439, -0.3372, 0.1951, 0.3257), (0.7864, -0.2841, 0.1933, 0.1568), (0.6682, -0.0423, 0.5904, 0.0293),
        ])
        VGroup(f5_g[0], f5_g[3]).set_color("#FC6255")
        VGroup(f5_g[1], f5_g[5]).set_color("#F0AC5F")
        f5_g[4].set_color("#FFFF00")
        f5.scale(2.2)
        f5.set_z_index(1)

        # f1: \frac{N}{2^n}=1
        f1 = MathTex(r"\frac{N}{2^n}=1")
        f1_g = _glyphs(f1, [
            (-0.4522, 0.333, 0.4191, 0.334), (-0.5841, -0.3372, 0.1951, 0.3257), (-0.3415, -0.2841, 0.1933, 0.1568), (-0.4598, -0.0423, 0.5904, 0.0293),
            (0.2201, -0.0423, 0.3257, 0.1144), (0.6709, -0.0017, 0.1682, 0.3257),
        ])
        f1_g[0].set_color("#FC6255")
        f1_g[1].set_color("#FFFF00")
        f1_g[2].set_color("#FF862F")
        f1_g[5].set_color("#83C167")
        f1.scale(2.2)

        # f2: 2^n=N
        f2 = MathTex(r"2^n=N")
        f2_g = _glyphs(f2, [
            (-1.9146, -0.0413, 0.5496, 0.9174), (-1.2314, 0.2791, 0.5444, 0.4418), (0.0477, -0.1556, 0.9174, 0.3223), (1.5991, -0.0296, 1.1805, 0.9408),
        ])
        f2_g[0].set_color("#FFFF00")
        f2_g[1].set_color("#FF862F")
        f2_g[3].set_color("#FC6255")
        f2.scale(2.2)
        f2.set_z_index(1)

        # f4: n=\log_2(N)
        f4 = MathTex(r"n=\log_2(N)")
        f4_g = _glyphs(f4, [
            (-2.3196, -0.0342, 0.559, 0.4537), (-1.3533, 0, 0.666, 0.234), (-0.542, 0.0973, 0.237, 0.6947), (-0.159, -0.031, 0.443, 0.458),
            (0.3485, -0.1265, 0.456, 0.659), (0.8009, -0.256, 0.2821, 0.4709), (1.2415, 0, 0.239, 1), (1.8766, 0.0915, 0.857, 0.683),
            (2.4796, 0, 0.239, 1),
        ])
        f4_g[0].set_color("#FF862F")
        VGroup(*f4_g[2:5]).set_color("#5CD0B3")
        f4_g[5].set_color("#FFFF00")
        f4_g[7].set_color("#FC6255")
        f4.scale(2.2)

        # f6: C_{\max}(N)=\lceil\log_2(N+1)\rceil
        f6 = MathTex(r"C_{\max}(N)=\lceil\log_2(N+1)\rceil")
        f6_g = _glyphs(f6, [
            (-5.0847, 0.0915, 0.71, 0.727), (-4.4434, -0.2435, 0.5614, 0.313), (-3.9665, -0.2455, 0.3245, 0.3245), (-3.613, -0.2476, 0.357, 0.3047),
            (-3.1623, 0, 0.239, 1), (-2.5274, 0.0915, 0.857, 0.683), (-1.9244, 0, 0.239, 1), (-1.0431, 0, 0.666, 0.234),
            (-0.0783, 0, 0.248, 1), (0.2122, 0.0973, 0.237, 0.6947), (0.5952, -0.031, 0.443, 0.458), (1.1027, -0.1265, 0.456, 0.659),
            (1.5551, -0.256, 0.2821, 0.4709), (1.9957, 0, 0.239, 1), (2.6307, 0.0915, 0.857, 0.683), (3.6705, 0.0005, 0.666, 0.665),
            (4.5367, 0.083, 0.344, 0.666), (4.9562, 0, 0.239, 1), (5.3157, 0, 0.248, 1),
        ])
        f6_g[0].set_color("#D147BD")
        VGroup(*f6_g[1:4]).set_color("#58C4DD")
        VGroup(f6_g[5], f6_g[14]).set_color("#FC6255")
        VGroup(*f6_g[9:12]).set_color("#5CD0B3")
        f6_g[12].set_color("#FFFF00")
        f6_g[16].set_color("#83C167")
        f6.scale(2.2)
        f6.set_z_index(1)

        # 0 s – 2 s: f5 draw_border_then_fill
        self.play(DrawBorderThenFill(f5), run_time=2)
        # 2 s – 3.5 s
        self.wait(1.5)
        # 3.5 s – 4.5 s: f5 → f1
        self.play(
            ReplacementTransform(f5_g[3], f1_g[0]),
            ReplacementTransform(f5_g[4], f1_g[1]),
            ReplacementTransform(f5_g[5], f1_g[2]),
            ReplacementTransform(f5_g[0], f1_g[5]),
            Transform(f5_g[1], f1_g[5], remover=True),
            ReplacementTransform(f5_g[6], f1_g[3]),
            ReplacementTransform(f5_g[2], f1_g[4]),
            run_time=1,
        )
        # 4.5 s – 7.5 s
        self.wait(3)
        f1_g[0].set_z_index(1)
        f1_g[1].set_z_index(1)
        f1_g[2].set_z_index(1)
        f1_g[4].set_z_index(1)
        f1_to_f2 = [
            ReplacementTransform(f1_g[0], f2_g[3]),
            ReplacementTransform(f1_g[1], f2_g[0]),
            ReplacementTransform(f1_g[2], f2_g[1]),
            ReplacementTransform(f1_g[4], f2_g[2]),
        ]
        # 7.5 s – 8 s: f1 → f2
        self.play(*(_Part(a, 0, 0.5) for a in f1_to_f2), run_time=0.5)
        # 8 s – 8.5 s: f1 → f2, f1 unwrite
        self.play(
            *(_Part(a, 0.5, 1) for a in f1_to_f2),
            Unwrite(VGroup(f1_g[3], f1_g[5])),
            run_time=0.5,
        )
        # 8.5 s – 11.5 s
        self.wait(3)
        f4_in = DrawBorderThenFill(VGroup(*f4_g[2:5], f4_g[6], f4_g[8]))
        # 11.5 s – 12.5 s: f2 → f4, f4 draw_border_then_fill
        self.play(
            ReplacementTransform(f2_g[3], f4_g[7]),
            ReplacementTransform(f2_g[2], f4_g[1]),
            ReplacementTransform(f2_g[0], f4_g[5]),
            ReplacementTransform(f2_g[1], f4_g[0]),
            _Part(f4_in, 0, 0.5),
            run_time=1,
        )
        # 12.5 s – 13.5 s: f4 draw_border_then_fill
        self.play(_Part(f4_in, 0.5, 1), run_time=1)
        # 13.5 s – 15.5 s
        self.wait(2)
        f4_g[2].set_z_index(1)
        f4_g[3].set_z_index(1)
        f4_g[4].set_z_index(1)
        f4_g[5].set_z_index(1)
        f4_g[7].set_z_index(1)
        f4_g[6].set_z_index(1)
        f4_g[8].set_z_index(1)
        f4_g[1].set_z_index(1)
        f4_g[0].set_z_index(1)
        f6_in = DrawBorderThenFill(VGroup(*f6_g[1:7], f6_g[8], f6_g[15], f6_g[16], f6_g[18]))
        # 15.5 s – 16.5 s: f4 → f6, f6 draw_border_then_fill
        self.play(
            ReplacementTransform(f4_g[2], f6_g[9]),
            ReplacementTransform(f4_g[3], f6_g[10]),
            ReplacementTransform(f4_g[4], f6_g[11]),
            ReplacementTransform(f4_g[5], f6_g[12]),
            ReplacementTransform(f4_g[7], f6_g[14]),
            ReplacementTransform(f4_g[6], f6_g[13]),
            ReplacementTransform(f4_g[8], f6_g[17]),
            ReplacementTransform(f4_g[1], f6_g[7]),
            ReplacementTransform(f4_g[0], f6_g[0]),
            _Part(f6_in, 0, 0.5),
            run_time=1,
        )
        # 16.5 s – 17.5 s: f6 draw_border_then_fill
        self.play(_Part(f6_in, 0.5, 1), run_time=1)
        # 17.5 s – 19.5 s
        self.wait(2)
        # 19.5 s – 20.5 s: f6 unwrite
        self.play(Unwrite(VGroup(*f6_g[:])), run_time=1)
