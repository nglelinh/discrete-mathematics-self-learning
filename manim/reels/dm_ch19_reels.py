"""11 motion-first 9:16 Manim reels for Formal Languages & CFG (no chapter/lesson numbers)."""
from manim import *
import numpy as np
from common import config, GOLD, DIM, RED, BLUE, GREEN, CELL, FONT, CAP_Y, cap, swap_cap, para, wipe, fitw

CYAN = "#4dd0e1"
PURPLE = "#b388ff"
ORANGE = "#ffab40"


def intro_card(scene, title, subtitle, accent=CYAN):
    tag = Text("TOÁN RỜI RẠC • NGÔN NGỮ HÌNH THỨC", font=FONT, font_size=22, color=accent)
    tag.move_to([0, 2.2, 0])
    t = para(title, size=46, color=WHITE, y=0.6, w=7.6)
    line = Line([-2.2, -0.45, 0], [2.2, -0.45, 0], color=accent, stroke_width=4)
    sub = para(subtitle, size=26, color=DIM, y=-1.35, w=7.4)
    grp = VGroup(tag, t, line, sub)
    scene.play(FadeIn(tag, shift=DOWN * 0.2), FadeIn(t, shift=UP * 0.2), Create(line), FadeIn(sub), run_time=1.2)
    scene.wait(1.6)
    scene.play(FadeOut(grp), run_time=0.6)


def badge(text, color=CYAN, w=2.2, h=0.78, fs=26):
    r = RoundedRectangle(width=w, height=h, corner_radius=0.16, stroke_color=color, stroke_width=2.5, fill_color=CELL, fill_opacity=0.95)
    t = Text(text, font=FONT, font_size=fs, color=WHITE)
    if t.width > w - 0.24:
        t.scale_to_fit_width(w - 0.24)
    return VGroup(r, t)


def make_tiles(s, color=BLUE, size=0.82, buff=0.14):
    tiles = VGroup()
    for ch in s:
        r = RoundedRectangle(width=size, height=size, corner_radius=0.12, stroke_color=color, stroke_width=2.5, fill_color=CELL, fill_opacity=0.95)
        t = Text(ch, font=FONT, font_size=34, color=WHITE)
        tiles.add(VGroup(r, t))
    return tiles.arrange(RIGHT, buff=buff)


def closing_formula(scene, c, headline, formula, note, color=GOLD):
    c = swap_cap(scene, c, cap(headline, color=color))
    box = RoundedRectangle(width=7.8, height=2.5, corner_radius=0.22, stroke_color=color, stroke_width=3, fill_color=CELL, fill_opacity=0.95)
    f = para(formula, size=34, color=WHITE, y=0.35, w=7.2)
    n = para(note, size=24, color=DIM, y=-0.55, w=7.2)
    g = VGroup(box, f, n).move_to([0, 0.2, 0])
    scene.play(FadeIn(g, scale=0.94), run_time=0.8)
    scene.wait(3.2)


# 1. Alphabets, Strings, Languages
class DM1901AlphabetsStrings(Scene):
    def construct(self):
        intro_card(self, "Bảng chữ cái, Chuỗi\nvà Ngôn ngữ", "Từ vài ký hiệu hữu hạn đến vô hạn thông điệp", CYAN)
        c = cap("Bảng chữ cái Σ = {0, 1}", color=CYAN)
        self.play(FadeIn(c))
        sigma = make_tiles(["0", "1"], color=CYAN, size=1.1, buff=0.5).move_to([0, 3.3, 0])
        self.play(LaggedStart(*[FadeIn(t, scale=0.7) for t in sigma], lag_ratio=0.2))
        self.wait(0.8)

        # Concatenation u . v
        c = swap_cap(self, c, cap("Ghép chuỗi: u · v và độ dài |u·v| = |u| + |v|", color=GOLD))
        u = make_tiles("101", color=BLUE).move_to([-2.0, 0.8, 0])
        v = make_tiles("01", color=GREEN).move_to([2.0, 0.8, 0])
        ul = Text("u  (|u| = 3)", font=FONT, font_size=24, color=BLUE).next_to(u, UP, buff=0.2)
        vl = Text("v  (|v| = 2)", font=FONT, font_size=24, color=GREEN).next_to(v, UP, buff=0.2)
        self.play(FadeIn(u), FadeIn(v), FadeIn(ul), FadeIn(vl))
        self.wait(0.8)
        self.play(u.animate.shift(RIGHT * 0.95), v.animate.shift(LEFT * 1.15), FadeOut(ul), FadeOut(vl), run_time=0.9)
        len_lbl = para("u·v = \"10101\"   →   |u·v| = 3 + 2 = 5", size=28, color=GOLD, y=-0.45)
        self.play(FadeIn(len_lbl))
        self.wait(1.0)

        # Prefix sliding highlight
        c = swap_cap(self, c, cap("Tiền tố trượt trên chuỗi 10101", color=GREEN))
        hl = SurroundingRectangle(VGroup(u[0]), color=GOLD, buff=0.06, corner_radius=0.1)
        pref_t = para("Tiền tố: \"1\"", size=28, color=WHITE, y=-1.35)
        self.play(Create(hl), FadeIn(pref_t))
        all_tiles = VGroup(*u, *v)
        for k, txt in [(2, "10"), (3, "101"), (4, "1010"), (5, "10101")]:
            target = SurroundingRectangle(VGroup(*all_tiles[:k]), color=GOLD, buff=0.06, corner_radius=0.1)
            npref = para(f"Tiền tố: \"{txt}\"", size=28, color=WHITE, y=-1.35)
            self.play(Transform(hl, target), Transform(pref_t, npref), run_time=0.55)
        self.wait(0.7)

        # Tree doubling Σ^k
        wipe(self, keep=(c,))
        c = swap_cap(self, c, cap("Số chuỗi độ dài k tăng gấp đôi: |Σᵏ| = 2ᵏ", color=PURPLE))
        levels = [("k=0:  ε", 1), ("k=1:  0, 1", 2), ("k=2:  00, 01, 10, 11", 4), ("k=3:  000 … 111", 8)]
        rows = VGroup()
        for idx, (lbl, cnt) in enumerate(levels):
            bar = RoundedRectangle(width=min(5.2, 0.55 * cnt), height=0.52, corner_radius=0.1, fill_color=PURPLE, fill_opacity=0.65, stroke_color=WHITE, stroke_width=1.5)
            t = Text(f"{lbl}   ({cnt})", font=FONT, font_size=24, color=WHITE)
            rows.add(VGroup(bar, t).arrange(DOWN, buff=0.12))
        rows.arrange(DOWN, buff=0.45).move_to([0, 0.5, 0])
        for row in rows:
            self.play(FadeIn(row, shift=RIGHT * 0.25), run_time=0.7)
        self.wait(0.9)

        wipe(self, keep=(c,))
        closing_formula(self, c, "Tóm tắt cốt lõi", "Σ* = ⋃_{k≥0} Σᵏ    |    ε·w = w·ε = w", "Ngôn ngữ hình thức L là một tập con bất kỳ của Σ*.")


# 2. Language Operations
class DM1902LanguageOperations(Scene):
    def construct(self):
        intro_card(self, "Phép toán trên\nNgôn ngữ", "Hợp, nối ghép, đảo chuỗi và bao đóng Kleene", BLUE)
        c = cap("L₁ = {a, ab}    L₂ = {b, bb}", color=BLUE)
        self.play(FadeIn(c))

        # Union Venn
        c1 = Circle(radius=1.8, color=BLUE, fill_color=BLUE, fill_opacity=0.22).shift(LEFT * 1.1 + UP * 0.3)
        c2 = Circle(radius=1.8, color=GREEN, fill_color=GREEN, fill_opacity=0.22).shift(RIGHT * 1.1 + UP * 0.3)
        l1 = para("L₁\na, ab", size=28, color=BLUE, x=-1.6, y=0.3, w=2.2)
        l2 = para("L₂\nb, bb", size=28, color=GREEN, x=1.6, y=0.3, w=2.2)
        self.play(Create(c1), Create(c2), FadeIn(l1), FadeIn(l2))
        u_lbl = para("Hợp L₁ ∪ L₂ = {a, ab, b, bb}", size=28, color=GOLD, y=-2.2)
        self.play(FadeIn(u_lbl))
        self.wait(1.2)

        # Concatenation Cartesian grid
        wipe(self, keep=(c,))
        c = swap_cap(self, c, cap("Nối ghép L₁ · L₂ (mọi cặp ghép)", color=GOLD))
        grid = VGroup()
        pairs = [("a","b"), ("a","bb"), ("ab","b"), ("ab","bb")]
        for i, (x, y) in enumerate(pairs):
            b = badge(f"{x} + {y} = {x+y}", color=GOLD if i % 2 == 0 else CYAN, w=3.5, h=0.95, fs=26)
            grid.add(b)
        grid.arrange_in_grid(rows=2, cols=2, buff=0.35).move_to([0, 0.4, 0])
        self.play(LaggedStart(*[FadeIn(b, scale=0.85) for b in grid], lag_ratio=0.25))
        self.wait(1.3)

        # Reversal w^R
        wipe(self, keep=(c,))
        c = swap_cap(self, c, cap("Đảo chuỗi wᴿ: lật ngược thứ tự ký tự", color=PURPLE))
        word = make_tiles("CODE", color=PURPLE, size=1.0).move_to([0, 0.8, 0])
        self.play(FadeIn(word))
        self.wait(0.6)
        rev_pos = [word[i].get_center().copy() for i in range(3, -1, -1)]
        self.play(*[word[i].animate.move_to(rev_pos[i]) for i in range(4)], run_time=1.2)
        rlbl = para("(\"CODE\")ᴿ = \"EDOC\"", size=30, color=GOLD, y=-0.7)
        self.play(FadeIn(rlbl))
        self.wait(1.0)

        # Kleene star L*
        wipe(self, keep=(c,))
        c = swap_cap(self, c, cap("Bao đóng Kleene L* với L = {ab}", color=GREEN))
        stars = ["L⁰ = {ε}", "L¹ = {ab}", "L² = {abab}", "L³ = {ababab}", "… (vô hạn)"]
        sg = VGroup(*[badge(s, color=GREEN if i < 4 else GOLD, w=4.8, h=0.78, fs=26) for i, s in enumerate(stars)]).arrange(DOWN, buff=0.28).move_to([0, 0.2, 0])
        for s in sg:
            self.play(FadeIn(s, shift=UP * 0.2), run_time=0.55)
        self.wait(0.8)

        wipe(self, keep=(c,))
        closing_formula(self, c, "Tóm tắt phép toán", "L* = L⁰ ∪ L¹ ∪ L² ∪ …", "L⁺ = L* \\ {ε} khi muốn bỏ chuỗi rỗng (trừ khi ε ∈ L).")


# 3. Unrestricted Grammars (Type-0)
class DM1903UnrestrictedGrammars(Scene):
    def construct(self):
        intro_card(self, "Văn phạm\nTổng quát (Loại 0)", "Tự do viết lại cả vế trái — ngang sức Máy Turing", ORANGE)
        c = cap("Quy tắc Loại 0: α → β  (α chứa ≥ 1 biến)", color=ORANGE)
        self.play(FadeIn(c))
        rules = para("S → aBSc | abc\nBa → aB\nBb → bb", size=30, color=WHITE, y=2.6, w=6.8)
        rbox = SurroundingRectangle(rules, color=ORANGE, buff=0.3, corner_radius=0.2, fill_color=CELL, fill_opacity=0.85)
        self.play(FadeIn(rbox), FadeIn(rules))
        self.wait(1.0)

        c = swap_cap(self, c, cap("Dẫn xuất trực tiếp sinh chuỗi a²b²c²", color=GOLD))
        steps = [
            ("S", "khởi đầu"),
            ("aBSc", "áp S → aBSc"),
            ("aB(abc)c", "áp S → abc"),
            ("aaBbc c → aabBcc", "hoán đổi B, a rồi B → b"),
            ("aabbcc", "kết thúc: thuộc {aⁿbⁿcⁿ}!")
        ]
        prev = None
        for idx, (st, note) in enumerate(steps):
            col = GREEN if idx == len(steps) - 1 else (GOLD if idx % 2 else CYAN)
            b = badge(st, color=col, w=6.2, h=0.95, fs=30).move_to([0, -0.3, 0])
            nl = para(note, size=24, color=DIM, y=-1.25)
            if prev is None:
                self.play(FadeIn(b), FadeIn(nl), run_time=0.8)
                prev = VGroup(b, nl)
            else:
                nxt = VGroup(b, nl)
                self.play(ReplacementTransform(prev, nxt), run_time=0.9)
                prev = nxt
            self.wait(0.85)

        wipe(self, keep=(c,))
        closing_formula(self, c, "Tóm tắt", "Loại 0  ≡  Máy Turing (TM)", "Sinh được mọi ngôn ngữ đệ quy liệt kê (RE).")


# 4. Chomsky Hierarchy
class DM1904ChomskyHierarchy(Scene):
    def construct(self):
        intro_card(self, "Phân cấp Chomsky", "Bốn tầng sức mạnh tính toán lồng nhau", PURPLE)
        c = cap("4 tầng lồng chặt: REG ⊂ CFL ⊂ CSL ⊂ RE", color=PURPLE)
        self.play(FadeIn(c))

        layers = [
            (3.75, ORANGE, "Loại 0: RE  (Máy Turing)", 2.75),
            (2.85, PURPLE, "Loại 1: CSL  (LBA)", 1.95),
            (1.95, BLUE,   "Loại 2: CFL  (PDA)", 1.08),
            (1.05, GREEN,  "Loại 3: REG  (DFA)", 0.0),
        ]
        center = np.array([0, -0.4, 0])
        circles = []
        for rad, col, txt, dy in layers:
            circ = Circle(radius=rad, stroke_color=col, stroke_width=3.2, fill_color=col, fill_opacity=0.14).move_to(center)
            lbl = Text(txt, font=FONT, font_size=22 if rad > 1.2 else 20, color=col).move_to(center + UP * dy)
            self.play(Create(circ), FadeIn(lbl), run_time=0.85)
            circles.append((circ, lbl))
            self.wait(0.4)

        samples = [
            ("a*b*", -0.4, GREEN),
            ("aⁿbⁿ", 0.52, BLUE),
            ("aⁿbⁿcⁿ", 1.42, PURPLE),
            ("HALT", 2.25, ORANGE),
        ]
        for s, y, col in samples:
            c = swap_cap(self, c, cap(f"Ví dụ thuộc tầng: {s}", color=col))
            dot = Dot([2.1 if s != "a*b*" else 0.0, y - 0.1, 0], color=WHITE, radius=0.07)
            chip = badge(s, color=col, w=1.8, h=0.48, fs=20).move_to([2.45 if s != "a*b*" else 0.0, y - 0.85 if s == "a*b*" else y - 0.35, 0])
            self.play(FadeIn(dot), FadeIn(chip), run_time=0.6)
            self.wait(0.55)

        wipe(self, keep=(c,))
        closing_formula(self, c, "Tóm tắt phân cấp", "DFA  ⊂  PDA  ⊂  LBA  ⊂  TM", "Hạn chế quy tắc văn phạm càng chặt → máy nhận dạng càng gọn.")


# 5. Regular Grammars ≡ Regular Languages
class DM1905RegularGrammars(Scene):
    def construct(self):
        intro_card(self, "Văn phạm Chính quy\n≡ DFA", "Mỗi luật A → aB chính là một cạnh chuyển trạng thái", GREEN)
        c = cap("Quy tắc tuyến tính phải ↔ Cung DFA", color=GREEN)
        self.play(FadeIn(c))

        # Mini DFA nodes on bottom, grammar rules on top
        rules = VGroup(
            para("1.  S → aA", size=30, color=WHITE, y=3.6),
            para("2.  A → bA", size=30, color=WHITE, y=2.85),
            para("3.  A → ε",  size=30, color=WHITE, y=2.1),
        )
        self.play(LaggedStart(*[FadeIn(r) for r in rules], lag_ratio=0.2))

        nS = VGroup(Circle(0.65, color=CYAN, stroke_width=3.5, fill_color=CELL, fill_opacity=1), Text("S", font=FONT, font_size=32, color=WHITE)).move_to([-2.0, -0.8, 0])
        nA = VGroup(Circle(0.65, color=GREEN, stroke_width=3.5, fill_color=CELL, fill_opacity=1), Circle(0.52, color=GREEN, stroke_width=2), Text("A", font=FONT, font_size=32, color=WHITE)).move_to([1.6, -0.8, 0])
        arr_a = Arrow(nS.get_right(), nA.get_left(), buff=0.08, color=GOLD, stroke_width=4)
        lbl_a = Text("a", font=FONT, font_size=30, color=GOLD).next_to(arr_a, UP, buff=0.15)
        loop = Arc(radius=0.65, start_angle=-0.3, angle=3.7, color=BLUE, stroke_width=4).next_to(nA, UP, buff=-0.15)
        lbl_b = Text("b", font=FONT, font_size=30, color=BLUE).next_to(loop, UP, buff=0.08)

        self.play(FadeIn(nS), FadeIn(nA))
        # Highlight pair 1
        self.play(rules[0].animate.set_color(GOLD), GrowArrow(arr_a), FadeIn(lbl_a), run_time=0.9)
        self.wait(0.8)
        # Highlight pair 2
        self.play(rules[1].animate.set_color(BLUE), Create(loop), FadeIn(lbl_b), run_time=0.9)
        self.wait(0.8)
        # Highlight pair 3
        self.play(rules[2].animate.set_color(GREEN), Indicate(nA, color=GREEN), run_time=0.9)
        self.wait(0.9)

        c = swap_cap(self, c, cap("Chạy chuỗi \"abb\": S → aA → abA → abb", color=GOLD))
        tok = Dot(color=GOLD, radius=0.16).move_to(nS.get_center())
        self.play(FadeIn(tok))
        self.play(tok.animate.move_to(nA.get_center()), run_time=0.7)
        self.play(MoveAlongPath(tok, loop), run_time=0.8)
        self.play(MoveAlongPath(tok, loop), run_time=0.8)
        ok = para("✓ Chấp nhận \"abb\" ∈ ab*", size=30, color=GREEN, y=-2.8)
        self.play(FadeIn(ok))
        self.wait(1.0)

        wipe(self, keep=(c,))
        closing_formula(self, c, "Tóm tắt", "Văn phạm chính quy  ≡  DFA / NFA", "Không cho phép tự nhúng kiểu A → aAb.")


# 6. CFG Definition and Derivations
class DM1906CFGDerivations(Scene):
    def construct(self):
        intro_card(self, "Văn phạm\nPhi ngữ cảnh (CFG)", "Tự nhúng để sinh ngoặc lồng nhau vô hạn", BLUE)
        c = cap("Ngôn ngữ ngoặc đúng: S → (S)S | ε", color=BLUE)
        self.play(FadeIn(c))
        rule = badge("S  →  (S)S  |  ε", color=BLUE, w=5.6, h=1.0, fs=32).move_to([0, 3.3, 0])
        self.play(FadeIn(rule))

        deriv = [
            "S",
            "(S)S",
            "((S)S)S",
            "(()S)S",
            "(())S",
            "(())()",
        ]
        y_top = 1.6
        prev = None
        for i, d in enumerate(deriv):
            col = GREEN if i == len(deriv) - 1 else (GOLD if i % 2 else WHITE)
            row = Text(f"⇒  {d}" if i > 0 else d, font=FONT, font_size=34, color=col).move_to([0, y_top - i * 0.82, 0])
            if prev:
                self.play(FadeIn(row, shift=DOWN * 0.2), run_time=0.65)
            else:
                self.play(FadeIn(row), run_time=0.65)
            prev = row
            self.wait(0.45)

        # Draw matching arcs under final (())()
        arcs = VGroup(
            ArcBetweenPoints([-1.25, -3.1, 0], [0.25, -3.1, 0], angle=-1.0, color=CYAN, stroke_width=3.5),
            ArcBetweenPoints([-0.75, -3.1, 0], [-0.25, -3.1, 0], angle=-1.1, color=GOLD, stroke_width=3.5),
            ArcBetweenPoints([0.75, -3.1, 0], [1.25, -3.1, 0], angle=-1.1, color=GREEN, stroke_width=3.5),
        )
        self.play(LaggedStart(*[Create(a) for a in arcs], lag_ratio=0.25))
        self.wait(1.0)

        wipe(self, keep=(c,))
        closing_formula(self, c, "Tóm tắt", "G = (V, Σ, R, S),  luật dạng A → α", "Nền tảng mô tả cú pháp mọi ngôn ngữ lập trình.")


# 7. Parse Trees and Ambiguity
class DM1907ParseTreesAmbiguity(Scene):
    def construct(self):
        intro_card(self, "Cây phân tích\nvà Sự mơ hồ", "Cùng một biểu thức nhưng hai kết quả khác nhau!", RED)
        c = cap("Xét:  2 + 3 × 4   (E → E+E | E×E | số)", color=GOLD)
        self.play(FadeIn(c))

        def build_tree(cx, op_top, op_bot, leaves, col, res_txt):
            top = badge(op_top, color=col, w=0.9, h=0.72, fs=30).move_to([cx, 2.2, 0])
            left_is_op = (op_top == "×")
            if left_is_op:
                l = badge(op_bot, color=col, w=0.9, h=0.72, fs=30).move_to([cx - 0.9, 0.7, 0])
                r = badge(leaves[2], color=WHITE, w=0.75, h=0.68, fs=28).move_to([cx + 0.9, 0.7, 0])
                ll = badge(leaves[0], color=WHITE, w=0.75, h=0.68, fs=28).move_to([cx - 1.5, -0.7, 0])
                lr = badge(leaves[1], color=WHITE, w=0.75, h=0.68, fs=28).move_to([cx - 0.3, -0.7, 0])
                edges = VGroup(Line(top.get_bottom(), l.get_top()), Line(top.get_bottom(), r.get_top()), Line(l.get_bottom(), ll.get_top()), Line(l.get_bottom(), lr.get_top()))
                nodes = VGroup(top, l, r, ll, lr)
            else:
                l = badge(leaves[0], color=WHITE, w=0.75, h=0.68, fs=28).move_to([cx - 0.9, 0.7, 0])
                r = badge(op_bot, color=col, w=0.9, h=0.72, fs=30).move_to([cx + 0.9, 0.7, 0])
                rl = badge(leaves[1], color=WHITE, w=0.75, h=0.68, fs=28).move_to([cx + 0.3, -0.7, 0])
                rr = badge(leaves[2], color=WHITE, w=0.75, h=0.68, fs=28).move_to([cx + 1.5, -0.7, 0])
                edges = VGroup(Line(top.get_bottom(), l.get_top()), Line(top.get_bottom(), r.get_top()), Line(r.get_bottom(), rl.get_top()), Line(r.get_bottom(), rr.get_top()))
                nodes = VGroup(top, l, r, rl, rr)
            edges.set_color(col)
            res = para(res_txt, size=30, color=col, x=cx, y=-2.0, w=3.2)
            return VGroup(edges, nodes, res)

        t1 = build_tree(-2.05, "×", "+", ["2", "3", "4"], RED, "(2+3)×4 = 20 ✗")
        t2 = build_tree(2.05, "+", "×", ["2", "3", "4"], GREEN, "2+(3×4) = 14 ✓")
        self.play(FadeIn(t1, shift=UP * 0.2), run_time=1.0)
        self.wait(0.8)
        self.play(FadeIn(t2, shift=UP * 0.2), run_time=1.0)
        self.wait(1.2)
        c = swap_cap(self, c, cap("Sửa mơ hồ: tách tầng E → E+T,  T → T×F", color=GREEN))
        self.wait(1.4)
        wipe(self, keep=(c,))
        closing_formula(self, c, "Tóm tắt", "Mơ hồ  ⇔  ≥ 2 cây phân tích khác nhau", "Mọi compiler đều phải khử mơ hồ để chốt đúng thứ tự ưu tiên.")


# 8. CFG ≡ PDA
class DM1909CFGEqualsPDA(Scene):
    def construct(self):
        intro_card(self, "CFG ≡ PDA", "Ngăn xếp của PDA mô phỏng đúng dẫn xuất trái", CYAN)
        c = cap("Nhận dạng w = \"aabb\" bằng PDA đẩy xuống", color=CYAN)
        self.play(FadeIn(c))

        inp = make_tiles("aabb", color=BLUE, size=0.85).move_to([0, 3.2, 0])
        self.play(FadeIn(inp))
        stack_box = RoundedRectangle(width=2.2, height=4.0, corner_radius=0.14, stroke_color=GOLD, stroke_width=3, fill_color=CELL, fill_opacity=0.6).move_to([-2.0, -0.5, 0])
        slbl = Text("STACK", font=FONT, font_size=22, color=GOLD).next_to(stack_box, DOWN, buff=0.18)
        self.play(Create(stack_box), FadeIn(slbl))

        state_lbl = para("Bước 0: bắt đầu\nStack trống [$]", size=26, color=WHITE, x=1.7, y=-0.5, w=3.6)
        self.play(FadeIn(state_lbl))

        s_items = []
        base = badge("$", color=DIM, w=1.6, h=0.62, fs=26).move_to([-2.0, -2.0, 0])
        s_items.append(base)
        self.play(FadeIn(base))

        # Step 1: read a, push A
        for k in range(2):
            a_tile = badge("A", color=GREEN, w=1.6, h=0.62, fs=26).move_to([-2.0, -2.0 + (k + 1) * 0.72, 0])
            ns = para(f"Đọc '{inp[k][1].text}' → Push A", size=26, color=GREEN, x=1.7, y=-0.5, w=3.6)
            self.play(inp[k][0].animate.set_stroke(GREEN, 4), FadeIn(a_tile, shift=DOWN * 0.4), Transform(state_lbl, ns), run_time=0.8)
            s_items.append(a_tile)
            self.wait(0.45)

        # Step 2: read b, pop A
        for k in range(2, 4):
            top = s_items.pop()
            ns = para(f"Đọc '{inp[k][1].text}' → Pop A", size=26, color=ORANGE, x=1.7, y=-0.5, w=3.6)
            self.play(inp[k][0].animate.set_stroke(ORANGE, 4), FadeOut(top, shift=UP * 0.5), Transform(state_lbl, ns), run_time=0.8)
            self.wait(0.45)

        acc = para("✓ Stack chỉ còn $ → Chấp nhận!", size=28, color=GREEN, x=0.0, y=-3.7, w=7.6)
        self.play(FadeIn(acc))
        self.wait(1.0)
        wipe(self, keep=(c,))
        closing_formula(self, c, "Tóm tắt", "L sinh bởi CFG  ⇔  L nhận bởi PDA", "Sức mạnh tương đương tuyệt đối trên lớp CFL.")


# 9. Pumping Lemma for CFL
class DM1910PumpingLemmaCFL(Scene):
    def construct(self):
        intro_card(self, "Bổ đề Bơm\ncho CFL", "Vì sao {aⁿbⁿcⁿ} không thể là phi ngữ cảnh?", RED)
        c = cap("Chọn chuỗi thử:  w = aᵖ bᵖ cᵖ  (p = 4)", color=GOLD)
        self.play(FadeIn(c))

        a_g = make_tiles("aaaa", color=BLUE, size=0.62, buff=0.07)
        b_g = make_tiles("bbbb", color=GREEN, size=0.62, buff=0.07)
        c_g = make_tiles("cccc", color=ORANGE, size=0.62, buff=0.07)
        row = VGroup(a_g, b_g, c_g).arrange(RIGHT, buff=0.14).move_to([0, 1.4, 0])
        self.play(FadeIn(row))
        self.wait(0.7)

        c = swap_cap(self, c, cap("Cửa sổ |vxy| ≤ p không chạm được cả a lẫn c", color=RED))
        win = RoundedRectangle(width=b_g.width + 0.14, height=1.05, corner_radius=0.12, stroke_color=RED, stroke_width=4, fill_opacity=0.0).move_to(a_g.get_center())
        self.play(Create(win))
        for tgt in [VGroup(a_g[2:], b_g[:2]), b_g, VGroup(b_g[2:], c_g[:2]), c_g]:
            self.play(win.animate.move_to(tgt.get_center()), run_time=0.85)
            self.wait(0.35)

        c = swap_cap(self, c, cap("Bơm k = 2: tăng a,b nhưng c giữ nguyên!", color=RED))
        counts = para("Sau bơm k = 2:\n#a = 5,  #b = 5,  #c = 4   →   KHÔNG BẰNG!", size=28, color=RED, y=-0.6, w=7.6)
        self.play(FadeIn(counts))
        self.wait(1.3)

        wipe(self, keep=(c,))
        closing_formula(self, c, "Tóm tắt", "w = uvxyz,  |vy| ≥ 1,  |vxy| ≤ p", "uvᵏxyᵏz ∈ L với mọi k ≥ 0. Phá điều kiện ⇒ L ∉ CFL.")


# 10. Compilers and Parsers
class DM1912CompilersParsers(Scene):
    def construct(self):
        intro_card(self, "Compiler & Parser", "Hành trình từ dòng code đến mã máy", GREEN)
        c = cap("Dây chuyền biên dịch thực tế", color=GREEN)
        self.play(FadeIn(c))

        stages = [
            ("1. Lexer (DFA)", "x = 2 + 3*4  →  tokens", BLUE),
            ("2. Parser (CFG/LR)", "tokens  →  Cây AST", PURPLE),
            ("3. Semantic & IR", "kiểm kiểu  →  mã trung gian", GOLD),
            ("4. Codegen", "tối ưu  →  mã máy / WASM", GREEN),
        ]
        boxes = VGroup()
        for idx, (t, sub, col) in enumerate(stages):
            r = RoundedRectangle(width=6.8, height=1.25, corner_radius=0.18, stroke_color=col, stroke_width=3, fill_color=CELL, fill_opacity=0.95)
            tt = Text(t, font=FONT, font_size=28, color=col).shift(UP * 0.22)
            st = Text(sub, font=FONT, font_size=22, color=WHITE).shift(DOWN * 0.25)
            boxes.add(VGroup(r, tt, st))
        boxes.arrange(DOWN, buff=0.55).move_to([0, 0.2, 0])
        arrows = VGroup(*[Arrow(boxes[i].get_bottom(), boxes[i + 1].get_top(), buff=0.06, color=WHITE, stroke_width=3) for i in range(3)])

        for i in range(4):
            self.play(FadeIn(boxes[i], shift=UP * 0.2), run_time=0.7)
            if i < 3:
                self.play(GrowArrow(arrows[i]), run_time=0.35)
        self.wait(1.0)
        tok = Dot(color=GOLD, radius=0.18).move_to(boxes[0].get_left() + RIGHT * 0.4)
        self.play(FadeIn(tok))
        for i in range(4):
            self.play(tok.animate.move_to(boxes[i].get_right() + LEFT * 0.4), run_time=0.55)
        self.wait(0.8)

        wipe(self, keep=(c,))
        closing_formula(self, c, "Tóm tắt", "Regex (Lexer)  +  CFG (Parser)", "Lý thuyết ngôn ngữ hình thức chính là xương sống của compiler.")


# 11. Transformers and Formal Languages
class DM1913TransformersFormalLang(Scene):
    def construct(self):
        intro_card(self, "Transformer &\nPhân cấp Chomsky", "Vì sao độ chính xác hữu hạn gặp trần với bài toán lồng sâu?", PURPLE)
        c = cap("Self-Attention kết nối mọi cặp token", color=PURPLE)
        self.play(FadeIn(c))

        toks = make_tiles(["(", "(", ")", ")", "(", ")"], color=CYAN, size=0.82, buff=0.22).move_to([0, 1.4, 0])
        self.play(FadeIn(toks))
        arcs = VGroup(
            ArcBetweenPoints(toks[0].get_top(), toks[3].get_top(), angle=-0.8, color=GOLD, stroke_width=3.5),
            ArcBetweenPoints(toks[1].get_top(), toks[2].get_top(), angle=-0.9, color=GREEN, stroke_width=3.5),
            ArcBetweenPoints(toks[4].get_top(), toks[5].get_top(), angle=-0.9, color=PURPLE, stroke_width=3.5),
        )
        self.play(LaggedStart(*[Create(a) for a in arcs], lag_ratio=0.3))
        self.wait(0.9)

        c = swap_cap(self, c, cap("Độ dài tăng → mô hình chuẩn tụt độ chính xác", color=RED))
        bars = VGroup()
        data = [("N = 8", 0.96, GREEN), ("N = 16", 0.88, GOLD), ("N = 32", 0.62, ORANGE), ("N = 64", 0.34, RED)]
        for lbl, val, col in data:
            bg = RoundedRectangle(width=5.2, height=0.58, corner_radius=0.1, fill_color=CELL, stroke_color=DIM, stroke_width=1.5)
            fg = RoundedRectangle(width=5.2 * val, height=0.5, corner_radius=0.08, fill_color=col, fill_opacity=0.85, stroke_width=0)
            fg.move_to(bg.get_center()).align_to(bg, LEFT).shift(RIGHT * 0.04)
            t = Text(f"{lbl}:  {int(val*100)}%", font=FONT, font_size=22, color=WHITE).next_to(bg, LEFT, buff=0.25)
            bars.add(VGroup(t, bg, fg))
        bars.arrange(DOWN, buff=0.38).move_to([0.4, -1.6, 0])
        for b in bars:
            self.play(FadeIn(b[0]), FadeIn(b[1]), GrowFromEdge(b[2], LEFT), run_time=0.65)
        self.wait(1.0)

        wipe(self, keep=(c,))
        closing_formula(self, c, "Tóm tắt", "Fixed-precision Transformer  ≪  PDA / TM", "CoT (bộ nhớ nháp) giúp mở rộng năng lực suy luận tuần tự.")
