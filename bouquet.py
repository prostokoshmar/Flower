from manim import *
import numpy as np


class FlowerBouquet(Scene):
    def construct(self):
        self.camera.background_color = "#0a0a1a"

        def make_flower(center, color, scale=1.0, num_petals=6):
            petals = VGroup()
            for i in range(num_petals):
                angle = i * TAU / num_petals
                petal = Ellipse(width=0.55 * scale, height=1.1 * scale, color=color, fill_opacity=0.85)
                petal.set_fill(color)
                petal.rotate(angle + PI / 2)
                petal.shift(
                    np.array([np.cos(angle) * 0.35 * scale,
                               np.sin(angle) * 0.35 * scale,
                               0])
                )
                petals.add(petal)

            center_circle = Circle(radius=0.22 * scale, color=YELLOW, fill_opacity=1)
            center_circle.set_fill(YELLOW_B)

            flower = VGroup(petals, center_circle)
            flower.move_to(center)
            return flower


        def make_stem(flower_pos, flower_scale, wrap_top_y, converge=0.38):
            fx, fy = flower_pos[0], flower_pos[1]
            stem_top_y = fy - 0.55 * flower_scale
            stem_bot_y = wrap_top_y + 0.06
            stem_bot_x = fx * converge
            if stem_top_y <= stem_bot_y:
                return VGroup()  
            stem = Line(
                np.array([fx, stem_top_y, 0]),
                np.array([stem_bot_x, stem_bot_y, 0]),
                color=GREEN_D, stroke_width=4,
            )
            t = 0.5
            lx = fx + (stem_bot_x - fx) * t
            ly = stem_top_y + (stem_bot_y - stem_top_y) * t
            leaf_l = Ellipse(width=0.38, height=0.17, color=GREEN_D, fill_opacity=0.9)
            leaf_l.set_fill(GREEN_D).rotate(PI / 5)
            leaf_l.move_to(np.array([lx - 0.22, ly + 0.05, 0]))
            leaf_r = Ellipse(width=0.38, height=0.17, color=GREEN_D, fill_opacity=0.9)
            leaf_r.set_fill(GREEN_D).rotate(-PI / 5)
            leaf_r.move_to(np.array([lx + 0.22, ly + 0.05, 0]))
            return VGroup(stem, leaf_l, leaf_r)

        
        def stripe_segment(b, y_top, y_bot, xl_t, xr_t, xl_b, xr_b):
            dy, dx_l, dx_r = y_bot - y_top, xl_b - xl_t, xr_b - xr_t
            pts = []
            x_t = y_top - b
            if xl_t <= x_t <= xr_t:
                pts.append(np.array([x_t, y_top, 0]))
            x_b = y_bot - b
            if xl_b <= x_b <= xr_b:
                pts.append(np.array([x_b, y_bot, 0]))
            den_l = dy - dx_l
            if abs(den_l) > 1e-9:
                s = (xl_t + b - y_top) / den_l
                if 0 <= s <= 1:
                    pts.append(np.array([xl_t + dx_l * s, y_top + dy * s, 0]))
            den_r = dy - dx_r
            if abs(den_r) > 1e-9:
                s = (xr_t + b - y_top) / den_r
                if 0 <= s <= 1:
                    pts.append(np.array([xr_t + dx_r * s, y_top + dy * s, 0]))
            uniq = []
            for p in pts:
                if not any(np.linalg.norm(p - u) < 0.01 for u in uniq):
                    uniq.append(p)
            return (uniq[0], uniq[1]) if len(uniq) >= 2 else None

     
        flower_data = [
            
            ( 0.0,  1.5, "#FF6B9D", 1.1, 7),   
            (-1.5,  0.9, "#A855F7", 0.9, 6),   
            ( 1.5,  0.9, "#FB923C", 0.9, 6),  
            (-2.6,  0.2, "#34D399", 0.75, 5),  
            ( 2.6,  0.2, "#F472B6", 0.75, 5),  
            (-1.0,  2.5, "#FBBF24", 0.7, 6),   
            ( 1.0,  2.5, "#60A5FA", 0.7, 6),  
            ( 0.0,  3.3, "#C084FC", 0.65, 5),  
        ]

        
        YTOP, YBOT = 0.06, -2.85
        XLT, XRT = -2.25, 2.25   
        XLB, XRB = -0.42, 0.42   

        wrap_paper = Polygon(
            np.array([XLT, YTOP, 0]),
            np.array([XRT, YTOP, 0]),
            np.array([XRB, YBOT, 0]),
            np.array([XLB, YBOT, 0]),
            color="#C96B9E",
            stroke_width=0,
        )
        wrap_paper.set_fill("#C96B9E", opacity=0.93)

        
        stripes = VGroup()
        for b in np.arange(-3.8, 3.0, 0.42):
            seg = stripe_segment(b, YTOP, YBOT, XLT, XRT, XLB, XRB)
            if seg is not None:
                stripes.add(Line(seg[0], seg[1], color=WHITE,
                                 stroke_width=1.6, stroke_opacity=0.20))

        
        left_edge = Line(np.array([XLT, YTOP, 0]), np.array([XLB, YBOT, 0]),
                         color="#8B1A4A", stroke_width=2, stroke_opacity=0.7)
        right_edge = Line(np.array([XRT, YTOP, 0]), np.array([XRB, YBOT, 0]),
                          color="#8B1A4A", stroke_width=2, stroke_opacity=0.7)
        wrap_edges = VGroup(left_edge, right_edge)

       
        t_r = (-1.05 - YTOP) / (YBOT - YTOP)
        rib_xl = XLT + (XLB - XLT) * t_r
        rib_xr = XRT + (XRB - XRT) * t_r

        ribbon_belt = Rectangle(
            width=rib_xr - rib_xl, height=0.22,
            color="#8B1A4A", stroke_width=0,
        )
        ribbon_belt.set_fill("#8B1A4A", opacity=1.0)
        ribbon_belt.move_to(np.array([0, -1.05, 0]))

        
        BOW_Y = -1.05
        BOW_C = "#FF6B9D"
        loop_l = Ellipse(width=0.85, height=0.46, color=BOW_C, stroke_width=0)
        loop_l.set_fill(BOW_C, opacity=0.95).rotate(PI / 5.5)
        loop_l.move_to(np.array([-0.48, BOW_Y + 0.18, 0]))
        loop_r = Ellipse(width=0.85, height=0.46, color=BOW_C, stroke_width=0)
        loop_r.set_fill(BOW_C, opacity=0.95).rotate(-PI / 5.5)
        loop_r.move_to(np.array([0.48, BOW_Y + 0.18, 0]))
        tail_l = Line(np.array([0, BOW_Y, 0]), np.array([-0.6, BOW_Y - 0.48, 0]),
                      color=BOW_C, stroke_width=7)
        tail_r = Line(np.array([0, BOW_Y, 0]), np.array([0.6, BOW_Y - 0.48, 0]),
                      color=BOW_C, stroke_width=7)
        bow_knot = Circle(radius=0.11, color=BOW_C, stroke_width=0)
        bow_knot.set_fill(BOW_C, opacity=1).move_to(np.array([0, BOW_Y, 0]))
        ribbon_group = VGroup(ribbon_belt, loop_l, loop_r, tail_l, tail_r, bow_knot)

        
        stems = [
            make_stem(np.array([fd[0], fd[1], 0]), fd[3], YTOP)
            for fd in flower_data
        ]
        stems_group = VGroup(*stems)

        
        flowers = [
            make_flower(np.array([fd[0], fd[1], 0]), fd[2], fd[3], fd[4])
            for fd in flower_data
        ]
        flowers_group = VGroup(*flowers)

        
        rng = np.random.default_rng(42)
        sparkles = VGroup()
        for _ in range(30):
            size = rng.uniform(0.04, 0.13)
            star = Star(n=4, outer_radius=size, inner_radius=size * 0.4,
                        color=WHITE, fill_opacity=rng.uniform(0.4, 1.0))
            star.move_to((rng.uniform(-6, 6), rng.uniform(-3.8, 3.8), 0))
            sparkles.add(star)

        
        self.play(LaggedStart(*[FadeIn(s) for s in sparkles], lag_ratio=0.05), run_time=1.4)

        
        self.play(DrawBorderThenFill(wrap_paper), run_time=0.9)
        self.play(FadeIn(stripes), FadeIn(wrap_edges), run_time=0.35)
        self.play(GrowFromCenter(ribbon_group), run_time=0.75)

        
        self.play(LaggedStart(*[Create(s) for s in stems], lag_ratio=0.1), run_time=1.6)

        
        self.play(
            LaggedStart(*[GrowFromCenter(f) for f in flowers], lag_ratio=0.12),
            run_time=2.4,
        )

        
        self.play(sparkles.animate.set_opacity(0.25), rate_func=there_and_back, run_time=0.9)
        self.play(sparkles.animate.set_opacity(1.0), run_time=0.5)

        
        bouquet = VGroup(wrap_paper, stripes, wrap_edges, ribbon_group, stems_group, flowers_group)
        self.play(bouquet.animate.shift(UP * 0.2), rate_func=there_and_back, run_time=0.9)

        
        line1 = Text("Квіточки для квіточки", font_size=46, color=WHITE)
        line1.set_color_by_gradient("#FF6B9D", "#A855F7", "#FB923C")
        line2 = Text("Цьом", font_size=66, color="#FBBF24")
        line1.to_edge(DOWN, buff=1.05)
        line2.next_to(line1, DOWN, buff=0.28)

        self.play(bouquet.animate.shift(UP * 0.55), run_time=0.7)
        self.play(Write(line1), run_time=2.0)
        self.play(GrowFromCenter(line2), run_time=0.85)
        self.play(
            line2.animate.set_color_by_gradient("#FF6B9D", "#FBBF24", "#60A5FA"),
            run_time=0.7,
        )

        
        heart_pts = [
            ORIGIN + UP * 0.5 + np.array([
                np.cos(i * TAU / 12) * 2.5,
                np.sin(i * TAU / 12) * 2.0,
                0,
            ])
            for i in range(12)
        ]
        hearts = VGroup(*[
            Text("♥", font_size=22, color=random_bright_color()).move_to(ORIGIN + UP * 0.5)
            for _ in range(12)
        ])
        self.add(hearts)
        self.play(
            LaggedStart(*[
                AnimationGroup(hearts[i].animate.move_to(heart_pts[i]), FadeOut(hearts[i]))
                for i in range(12)
            ], lag_ratio=0.05),
            run_time=1.7,
        )

        self.play(flowers_group.animate.set_fill(opacity=0.35), run_time=0.4)
        self.play(flowers_group.animate.set_fill(opacity=0.9), run_time=0.4)
        self.wait(2)


if __name__ == "__main__":
    import subprocess, sys, os
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    subprocess.run(
        [sys.executable, "-m", "manim", "-pql", __file__, "FlowerBouquet"],
        check=True,
    )
