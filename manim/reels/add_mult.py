"""Reel 9:16 — Quy tắc cộng và quy tắc nhân (bài 07-01)."""
import numpy as np

import common as _common
_common.FONT = "Arial"

from circuit_lib import Marks
from common import *  # noqa: F401
from theme import (
    BODY_FONT, CELL, DIM, GOLD, INK, SOFT, TITLE_FONT, WARN,
    add_backdrop, make_title, swap_take,
)


def tile(label, color=SOFT, width=1.05, height=1.05, size=32):
    box = RoundedRectangle(
        width=width, height=height, corner_radius=0.14,
        color=color, fill_color=CELL, fill_opacity=1, stroke_width=3,
    )
    lab = Text(str(label), font=TITLE_FONT, font_size=size, color=INK)
    return VGroup(box, lab)


def tag(text, color=DIM, size=18):
    return Text(text, font=BODY_FONT, font_size=size, color=color)


def city(name, pos):
    c = Circle(radius=0.38, color=SOFT, fill_color=CELL, fill_opacity=1, stroke_width=3)
    lab = Text(name, font=BODY_FONT, font_size=16, color=INK)
    return VGroup(c, lab).move_to(pos)


def curve(a, b, angle, color=SOFT, width=3.5):
    return ArcBetweenPoints(a, b, angle=angle, color=color, stroke_width=width)


class AddMultRules(Scene):
    def construct(self):
        m = Marks(self)
        add_backdrop(self)

        title = make_title("5 cách hay 6 cách?")
        take = None

        def say(text, anims=(), hold=3.8, mark=None, rt=0.5):
            nonlocal take
            take = swap_take(self, take, text, extra=tuple(anims), rt=rt)
            if mark:
                m.add(mark)
            self.wait(hold + 3.3)
            self.wait(0.5)

        self.play(FadeIn(title), run_time=0.55)
        m.add("title")

        # --- food tiles ---
        savory = {k: tile(k) for k in "ABC"}
        sweet = {k: tile(k) for k in "XY"}
        savory["A"].move_to([-2.35, 1.90, 0])
        savory["B"].move_to([-1.10, 1.90, 0])
        savory["C"].move_to([0.15, 1.90, 0])
        sweet["X"].move_to([-1.70, 0.40, 0])
        sweet["Y"].move_to([-0.45, 0.40, 0])
        t_man = tag("mặn", GOLD, 20).move_to([-3.30, 1.90, 0])
        t_ngot = tag("ngọt", GOLD, 20).move_to([-3.30, 0.40, 0])

        formula = Text("?", font=TITLE_FONT, font_size=34, color=GOLD)
        formula.move_to([0, -1.55, 0])

        def set_formula(text, color=GOLD):
            nonlocal formula
            new = Text(text, font=TITLE_FONT, font_size=32, color=color)
            if new.width > 8.0:
                new.scale_to_fit_width(8.0)
            new.move_to([0, -1.55, 0])
            anim = FadeTransform(formula, new)
            formula = new
            return anim

        say("Ba món mặn, hai món ngọt. Năm cách hay sáu cách?",
            [FadeIn(savory["A"]), FadeIn(savory["B"]), FadeIn(savory["C"]),
             FadeIn(sweet["X"]), FadeIn(sweet["Y"]),
             FadeIn(t_man), FadeIn(t_ngot), FadeIn(formula)],
            hold=4.4, mark="hook")

        say("Tùy câu hỏi. Chọn đúng một món, hay chọn một cặp?",
            [], hold=4.2)

        # addition: line up all five, 3+2=5
        add_pos = {
            "A": [-2.80, 1.20, 0],
            "B": [-1.55, 1.20, 0],
            "C": [-0.30, 1.20, 0],
            "X": [1.20, 1.20, 0],
            "Y": [2.45, 1.20, 0],
        }
        plus = Text("+", font=TITLE_FONT, font_size=36, color=GOLD)
        plus.move_to([0.45, 1.20, 0])
        new_title = make_title("Quy tắc cộng: hoặc")
        say("Chọn đúng một món: hoặc mặn, hoặc ngọt. Hai nhóm không trùng.",
            [ReplacementTransform(title, new_title),
             t_man.animate.move_to([-3.55, 1.20, 0]),
             t_ngot.animate.move_to([3.40, 1.20, 0]),
             savory["A"].animate.move_to(add_pos["A"]),
             savory["B"].animate.move_to(add_pos["B"]),
             savory["C"].animate.move_to(add_pos["C"]),
             sweet["X"].animate.move_to(add_pos["X"]),
             sweet["Y"].animate.move_to(add_pos["Y"]),
             FadeIn(plus),
             set_formula("3 + 2 = 5", GOLD)],
            hold=4.8, mark="add")
        title = new_title

        say("Ba cộng hai bằng năm. Đây là quy tắc cộng.",
            [savory[k][0].animate.set_stroke(GOLD, width=4) for k in "ABC"]
            + [sweet[k][0].animate.set_stroke(GOLD, width=4) for k in "XY"],
            hold=4.2)
        self.play(
            *[savory[k][0].animate.set_stroke(SOFT, width=3) for k in "ABC"],
            *[sweet[k][0].animate.set_stroke(SOFT, width=3) for k in "XY"],
            run_time=0.3,
        )

        # multiplication: 3x2 grid
        # shrink/move originals into row+col headers, spawn pair tiles
        t_mult = make_title("Quy tắc nhân: rồi")
        say("Giờ chọn combo: một món mặn, rồi một món ngọt.",
            [ReplacementTransform(title, t_mult),
             FadeOut(plus), FadeOut(t_man), FadeOut(t_ngot),
             set_formula("3 × 2 = ?", GOLD)],
            hold=4.0, mark="mult")
        title = t_mult

        # headers
        header_anims = [
            savory["A"].animate.scale(0.72).move_to([-2.35, 2.15, 0]),
            savory["B"].animate.scale(0.72).move_to([-2.35, 0.90, 0]),
            savory["C"].animate.scale(0.72).move_to([-2.35, -0.35, 0]),
            sweet["X"].animate.scale(0.72).move_to([-0.35, 3.20, 0]),
            sweet["Y"].animate.scale(0.72).move_to([1.55, 3.20, 0]),
        ]
        # pair positions
        pair_pos = {
            ("A", "X"): [-0.35, 2.15, 0],
            ("A", "Y"): [1.55, 2.15, 0],
            ("B", "X"): [-0.35, 0.90, 0],
            ("B", "Y"): [1.55, 0.90, 0],
            ("C", "X"): [-0.35, -0.35, 0],
            ("C", "Y"): [1.55, -0.35, 0],
        }
        pairs = {}
        for (a, b), pos in pair_pos.items():
            p = tile(a + b, color=GOLD, width=1.15, height=0.95, size=26)
            p.move_to(pos)
            pairs[(a, b)] = p

        self.play(*header_anims, run_time=0.7)

        # fill row by row
        say("Mỗi món mặn ghép với hai món ngọt. Điền từng hàng.",
            [FadeIn(pairs[("A", "X")]), FadeIn(pairs[("A", "Y")])],
            hold=3.6, mark="grid")
        self.play(FadeIn(pairs[("B", "X")]), FadeIn(pairs[("B", "Y")]), run_time=0.45)
        self.play(FadeIn(pairs[("C", "X")]), FadeIn(pairs[("C", "Y")]), run_time=0.45)
        say("Ba nhân hai bằng sáu cặp. Đây là quy tắc nhân — tích Descartes.",
            [set_formula("3 × 2 = 6", GOLD)],
            hold=4.8)

        say("Nhớ một câu: hoặc thì cộng, rồi thì nhân.",
            [], hold=4.2, mark="motto")

        # --- travel ---
        food_group = list(savory.values()) + list(sweet.values()) + list(pairs.values())
        t_trip = make_title("Cộng và nhân cùng lúc")
        say("Một chuyến bay: Hà Nội tới Đà Nẵng. Có bao nhiêu cách?",
            [ReplacementTransform(title, t_trip)]
            + [FadeOut(x) for x in food_group]
            + [FadeOut(formula)],
            hold=4.2, mark="trip")
        title = t_trip
        formula = Text("?", font=TITLE_FONT, font_size=32, color=GOLD)
        formula.move_to([0, -1.55, 0])
        self.add(formula)

        # cities shifted right so 4 down-flights can sit clearly to their left
        HN = np.array([-1.45, 2.40, 0.0])
        HCM = np.array([-1.45, -0.20, 0.0])
        DN = np.array([2.45, 1.10, 0.0])
        c_hn = city("HN", HN)
        c_hcm = city("HCM", HCM)
        c_dn = city("ĐN", DN)

        def edge_ends(p, q, r=0.42):
            d = q - p
            n = d / np.linalg.norm(d)
            return p + n * r, q - n * r

        def port(center, target, r=0.42):
            d = target - center
            return center + d / np.linalg.norm(d) * r

        direct = []
        # attach at three distinct ports so the three flights stay separable
        hn_ports = [
            HN + np.array([0.36, 0.18, 0]),
            HN + np.array([0.42, 0.00, 0]),
            HN + np.array([0.36, -0.18, 0]),
        ]
        dn_ports = [
            DN + np.array([-0.36, 0.18, 0]),
            DN + np.array([-0.42, 0.00, 0]),
            DN + np.array([-0.36, -0.18, 0]),
        ]
        for a, b, ang in zip(hn_ports, dn_ports, (0.18, 0.0, -0.18)):
            direct.append(curve(a, b, ang, color=GOLD, width=3.8))

        down = []
        # 4 left-bowing arcs HN→HCM, all attached to the left ports
        p = HN + np.array([-0.40, 0.0, 0])
        q = HCM + np.array([-0.40, 0.0, 0])
        for ang in (-0.50, -0.90, -1.30, -1.70):
            down.append(curve(p, q, ang, color=SOFT, width=3.8))

        across = []
        hcm_ports = [
            HCM + np.array([0.34, 0.16, 0]),
            HCM + np.array([0.34, -0.16, 0]),
        ]
        dn_ports2 = [
            DN + np.array([-0.30, -0.22, 0]),
            DN + np.array([-0.22, -0.34, 0]),
        ]
        for a, b, ang in zip(hcm_ports, dn_ports2, (0.28, -0.12)):
            across.append(curve(a, b, ang, color=SOFT, width=3.8))

        say("Ba chuyến bay thẳng, màu vàng.",
            [FadeIn(c_hn), FadeIn(c_hcm), FadeIn(c_dn),
             *[Create(e) for e in direct],
             set_formula("3 chuyến thẳng", GOLD)],
            hold=4.4, mark="direct")

        say("Hoặc quá cảnh TP.HCM: bốn chuyến xuống, rồi hai chuyến tiếp.",
            [*[Create(e) for e in down], *[Create(e) for e in across],
             set_formula("3  +  4 × 2  =  ?", GOLD)],
            hold=4.8, mark="via")

        # enumerate 4×2 routes: flash one down + one across, count
        count_lab = Text("0", font=TITLE_FONT, font_size=32, color=GOLD)
        count_lab.move_to([3.35, -1.55, 0])
        # formula already centered; put a running tally on the right of formula band
        # actually formula is full width; we'll update formula at the end
        n = 0
        # quicker enumeration during one say's preceding plays
        self.play(*[e.animate.set_stroke(SOFT, width=2.5) for e in down + across], run_time=0.25)
        for i, d_e in enumerate(down):
            for j, a_e in enumerate(across):
                n += 1
                new_c = Text(str(n), font=TITLE_FONT, font_size=30, color=GOLD)
                new_c.move_to([0, -1.55, 0])
                anims = [
                    d_e.animate.set_color(GOLD).set_stroke(GOLD, width=5),
                    a_e.animate.set_color(GOLD).set_stroke(GOLD, width=5),
                    FadeTransform(formula, new_c),
                ]
                formula = new_c
                self.play(*anims, run_time=0.28)
                self.play(
                    d_e.animate.set_color(SOFT).set_stroke(SOFT, width=3),
                    a_e.animate.set_color(SOFT).set_stroke(SOFT, width=3),
                    run_time=0.12,
                )
        say("Bốn nhân hai bằng tám đường quá cảnh.",
            [set_formula("4 × 2 = 8", GOLD)],
            hold=4.2, mark="eight")

        say("Hai phương án không đi cùng lúc, được cộng: ba cộng tám bằng mười một cách.",
            [set_formula("3 + 8 = 11", GOLD)]
            + [e.animate.set_color(GOLD).set_stroke(GOLD, width=4) for e in direct],
            hold=5.0, mark="eleven")

        say("Chia trường hợp rời nhau thì cộng. Các bước nối tiếp thì nhân.",
            [], hold=4.8, mark="recap")

        # puzzle: PIN at least one 9 — cannot just add four positions
        t_puz = make_title("Đố: ít nhất một chữ 9")
        map_mobs = [c_hn, c_hcm, c_dn] + direct + down + across
        say("Mã PIN bốn chữ số. Hỏi: có ít nhất một chữ 9, bao nhiêu mã?",
            [ReplacementTransform(title, t_puz)]
            + [FadeOut(x) for x in map_mobs]
            + [set_formula("????", DIM)],
            hold=4.6, mark="puzzle")
        title = t_puz

        boxes = []
        digits = []
        for i in range(4):
            b = RoundedRectangle(
                width=1.15, height=1.35, corner_radius=0.12,
                color=SOFT, fill_color=CELL, fill_opacity=1, stroke_width=3,
            )
            b.move_to([-2.25 + i * 1.50, 1.15, 0])
            d = Text("•", font=TITLE_FONT, font_size=36, color=DIM)
            d.move_to(b.get_center())
            boxes.append(b)
            digits.append(d)
        self.play(*[FadeIn(b) for b in boxes], *[FadeIn(d) for d in digits], run_time=0.5)

        # stamp 9 on each position in turn, in WARN — they overlap conceptually
        nines = []
        for i in range(4):
            nine = Text("9", font=TITLE_FONT, font_size=40, color=WARN)
            nine.move_to(digits[i])
            nines.append(nine)
            self.play(
                boxes[i].animate.set_stroke(WARN, width=4),
                FadeTransform(digits[i], nine),
                run_time=0.35,
            )
            digits[i] = nine

        say("Cộng số mã có 9 ở vị trí 1, rồi 2, rồi 3, rồi 4 — được không?",
            [set_formula("cộng 4 vị trí  ?", WARN)],
            hold=5.2)

        # show a colliding case: 9999 belongs to all four
        collide = Text("9999 nằm ở cả bốn nhóm", font=BODY_FONT, font_size=22, color=WARN)
        collide.move_to([0, -0.35, 0])
        say("Mã 9999 bị đếm bốn lần. Các nhóm không rời nhau, không được cộng.",
            [FadeIn(collide)],
            hold=5.0, mark="overlap")

        say("Gợi ý: đếm phần bù. Viết câu trả lời ở bình luận, mình sẽ đọc hết.",
            [], hold=4.8, mark="ask")

        m.add("end")
        m.dump("/tmp/circuit_reels/marks_add_mult.txt")
