"""13 motion-first 9:16 Manim reels for Complexity Theory (no chapter/lesson numbers)."""
from manim import *
import numpy as np
from common import config, GOLD, DIM, RED, BLUE, GREEN, CELL, FONT, CAP_Y, cap, swap_cap, para, wipe

CYAN = "#4dd0e1"
PURPLE = "#b388ff"
ORANGE = "#ffab40"


def intro_card(scene, title, subtitle, accent=GOLD):
    tag = Text("TOÁN RỜI RẠC • LÝ THUYẾT ĐỘ PHỨC TẠP", font=FONT, font_size=22, color=accent).move_to([0, 2.2, 0])
    t = para(title, size=46, color=WHITE, y=0.6, w=7.6)
    line = Line([-2.2, -0.45, 0], [2.2, -0.45, 0], color=accent, stroke_width=4)
    sub = para(subtitle, size=26, color=DIM, y=-1.35, w=7.4)
    grp = VGroup(tag, t, line, sub)
    scene.play(FadeIn(tag, shift=DOWN * 0.2), FadeIn(t, shift=UP * 0.2), Create(line), FadeIn(sub), run_time=1.1)
    scene.wait(1.4)
    scene.play(FadeOut(grp), run_time=0.55)


def badge(text, color=CYAN, w=2.4, h=0.78, fs=24):
    r = RoundedRectangle(width=w, height=h, corner_radius=0.15, stroke_color=color, stroke_width=2.5, fill_color=CELL, fill_opacity=0.95)
    t = Text(text, font=FONT, font_size=fs, color=WHITE)
    if t.width > w - 0.24:
        t.scale_to_fit_width(w - 0.24)
    return VGroup(r, t)


def closing_formula(scene, c, headline, formula, note, color=GOLD):
    c = swap_cap(scene, c, cap(headline, color=color))
    box = RoundedRectangle(width=7.8, height=2.5, corner_radius=0.22, stroke_color=color, stroke_width=3, fill_color=CELL, fill_opacity=0.95)
    f = para(formula, size=32, color=WHITE, y=0.35, w=7.2)
    n = para(note, size=23, color=DIM, y=-0.55, w=7.2)
    g = VGroup(box, f, n).move_to([0, 0.2, 0])
    scene.play(FadeIn(g, scale=0.94), run_time=0.8)
    scene.wait(2.8)


# 1. Decision Problems & Polynomial Time
class DM2001DecisionPolyTime(Scene):
    def construct(self):
        intro_card(self, "Bài toán Quyết định\n& Thời gian Đa thức", "Phân biệt n³ khả thi và 2ⁿ bùng nổ", GREEN)
        c = cap("So sánh tăng trưởng theo kích thước n", color=GREEN)
        self.play(FadeIn(c))
        rows = [
            ("n = 10", 0.18, "n³ = 1.000", 0.20, "2ⁿ = 1.024"),
            ("n = 20", 0.42, "n³ = 8.000", 0.65, "2ⁿ ≈ 1 triệu"),
            ("n = 30", 0.65, "n³ = 27.000", 1.00, "2ⁿ ≈ 1 tỷ"),
        ]
        vg = VGroup()
        for nlbl, p_w, p_txt, e_w, e_txt in rows:
            t = Text(nlbl, font=FONT, font_size=26, color=GOLD)
            bp = RoundedRectangle(width=max(0.4, 4.6 * p_w), height=0.42, corner_radius=0.08, fill_color=GREEN, fill_opacity=0.85, stroke_width=0)
            be = RoundedRectangle(width=max(0.4, 4.6 * e_w), height=0.42, corner_radius=0.08, fill_color=RED, fill_opacity=0.85, stroke_width=0)
            tp = Text(p_txt, font=FONT, font_size=20, color=GREEN).next_to(bp, RIGHT, buff=0.15)
            te = Text(e_txt, font=FONT, font_size=20, color=RED).next_to(be, RIGHT, buff=0.15)
            vg.add(VGroup(t, VGroup(bp, tp), VGroup(be, te)).arrange(DOWN, aligned_edge=LEFT, buff=0.12))
        vg.arrange(DOWN, aligned_edge=LEFT, buff=0.55).move_to([-0.5, 0.2, 0])
        for g in vg:
            self.play(FadeIn(g[0]), GrowFromEdge(g[1], LEFT), GrowFromEdge(g[2], LEFT), run_time=0.9)
            self.wait(0.6)
        wipe(self, keep=(c,))
        closing_formula(self, c, "Tóm tắt", "P = ⋃_{k≥1} TIME(nᵏ)", "Bài toán quyết định chỉ trả về YES (x ∈ L) hoặc NO (x ∉ L).")


# 2. Class P & Time Hierarchy
class DM2002ClassPTimeHierarchy(Scene):
    def construct(self):
        intro_card(self, "Lớp P &\nĐịnh lý Phân cấp Thời gian", "Thêm thời gian → thực sự giải được nhiều bài toán hơn!", BLUE)
        c = cap("Các tầng bậc đa thức tách chặt nhau", color=BLUE)
        self.play(FadeIn(c))
        tiers = [
            (3.4, ORANGE, "TIME(n³)  — Nhân ma trận cơ bản", 2.35),
            (2.4, BLUE,   "TIME(n²)  — Sắp xếp chèn", 1.35),
            (1.4, GREEN,  "TIME(n)   — Duyệt mảng tuyến tính", 0.0),
        ]
        center = np.array([0, -0.3, 0])
        for rad, col, txt, dy in tiers:
            circ = Circle(radius=rad, stroke_color=col, stroke_width=3.2, fill_color=col, fill_opacity=0.15).move_to(center)
            lbl = Text(txt, font=FONT, font_size=20, color=col).move_to(center + UP * dy)
            self.play(Create(circ), FadeIn(lbl), run_time=0.9)
            self.wait(0.5)
        wipe(self, keep=(c,))
        closing_formula(self, c, "Định lý Time Hierarchy", "DTIME(f(n)) ⊊ DTIME(f(n) log² f(n))", "Chứng minh bằng chéo hóa (diagonalization) mô phỏng máy Turing.")


# 3. Class NP: Verifier & NTM
class DM2003ClassNPVerifier(Scene):
    def construct(self):
        intro_card(self, "Lớp NP:\nVerifier và NTM", "Khó tìm lời giải, nhưng dễ kiểm chứng lời giải!", CYAN)
        c = cap("Kiểm chứng Sudoku trong thời gian đa thức", color=CYAN)
        self.play(FadeIn(c))
        inp = badge("Đầu vào x\n(bảng Sudoku)", color=BLUE, w=3.2, h=1.2, fs=24).move_to([-2.0, 2.2, 0])
        cert = badge("Chứng chỉ y\n(lời giải đề xuất)", color=GOLD, w=3.2, h=1.2, fs=24).move_to([2.0, 2.2, 0])
        ver = badge("Verifier V(x, y)\nchạy đa thức", color=CYAN, w=4.4, h=1.25, fs=26).move_to([0, -0.1, 0])
        out = badge("YES  ✓", color=GREEN, w=2.6, h=0.9, fs=28).move_to([0, -2.2, 0])
        a1 = Arrow(inp.get_bottom(), ver.get_top() + LEFT * 0.8, color=BLUE)
        a2 = Arrow(cert.get_bottom(), ver.get_top() + RIGHT * 0.8, color=GOLD)
        a3 = Arrow(ver.get_bottom(), out.get_top(), color=GREEN)
        self.play(FadeIn(inp), FadeIn(cert))
        self.play(GrowArrow(a1), GrowArrow(a2), FadeIn(ver))
        self.wait(0.8)
        self.play(Indicate(ver, color=GOLD), GrowArrow(a3), FadeIn(out))
        self.wait(1.0)
        wipe(self, keep=(c,))
        closing_formula(self, c, "Định nghĩa tương đương", "x ∈ L  ⇔  ∃y (|y| ≤ poly(|x|)) : V(x, y) = 1", "NP = lớp bài toán quyết định có bộ kiểm chứng đa thức.")


# 4. coNP & Structural Consequences
class DM2004coNPConsequences(Scene):
    def construct(self):
        intro_card(self, "Lớp coNP &\nHệ quả Cấu trúc", "Khi chứng chỉ dùng để phủ định câu trả lời YES", PURPLE)
        c = cap("So sánh chứng chỉ NP và coNP", color=PURPLE)
        self.play(FadeIn(c))
        b_np = VGroup(
            RoundedRectangle(width=3.6, height=3.2, corner_radius=0.2, stroke_color=CYAN, stroke_width=3, fill_color=CELL, fill_opacity=0.9),
            para("NP\n\nVí dụ: SAT\nChứng chỉ YES:\n1 phép gán đúng", size=24, color=CYAN, w=3.2)
        ).move_to([-2.05, 0.4, 0])
        b_co = VGroup(
            RoundedRectangle(width=3.6, height=3.2, corner_radius=0.2, stroke_color=PURPLE, stroke_width=3, fill_color=CELL, fill_opacity=0.9),
            para("coNP\n\nVí dụ: TAUT\nChứng chỉ NO:\n1 phản ví dụ sai", size=24, color=PURPLE, w=3.2)
        ).move_to([2.05, 0.4, 0])
        self.play(FadeIn(b_np, shift=RIGHT * 0.2), FadeIn(b_co, shift=LEFT * 0.2))
        self.wait(1.2)
        inter = badge("NP ∩ coNP:  FACTORING (quyết định)", color=GOLD, w=6.8, h=0.9, fs=24).move_to([0, -2.2, 0])
        self.play(FadeIn(inter, scale=0.9))
        self.wait(1.1)
        wipe(self, keep=(c,))
        closing_formula(self, c, "Hệ quả lớn", "Nếu có NPC ∈ coNP  ⇒  NP = coNP", "Đa số nhà khoa học tin rằng NP ≠ coNP.")


# 5. Polynomial Reductions (Karp)
class DM2005PolyReductions(Scene):
    def construct(self):
        intro_card(self, "Rút gọn Đa thức\n(Karp Reduction)", "A ≤ₚ B nghĩa là B khó ít nhất bằng A", ORANGE)
        c = cap("Biến đổi x thành f(x) trong thời gian đa thức", color=ORANGE)
        self.play(FadeIn(c))
        bx = badge("Đầu vào x\ncủa bài A", color=BLUE, w=2.5, h=1.2, fs=24).move_to([-2.7, 0.8, 0])
        bf = badge("f (đa thức)", color=GOLD, w=2.0, h=1.0, fs=24).move_to([0.0, 0.8, 0])
        bb = badge("Bài B\ntrên f(x)", color=GREEN, w=2.5, h=1.2, fs=24).move_to([2.7, 0.8, 0])
        a1 = Arrow(bx.get_right(), bf.get_left(), buff=0.08, color=WHITE)
        a2 = Arrow(bf.get_right(), bb.get_left(), buff=0.08, color=WHITE)
        self.play(FadeIn(bx), GrowArrow(a1), FadeIn(bf), GrowArrow(a2), FadeIn(bb))
        eq = para("x ∈ A   ⇔   f(x) ∈ B", size=34, color=GOLD, y=-1.0)
        self.play(FadeIn(eq))
        tok = Dot(color=GOLD, radius=0.18).move_to(bx.get_center())
        self.play(FadeIn(tok))
        self.play(tok.animate.move_to(bb.get_center()), run_time=1.3)
        self.wait(0.9)
        wipe(self, keep=(c,))
        closing_formula(self, c, "Chiều suy luận", "A ≤ₚ B  và  B ∈ P   ⇒   A ∈ P", "Đừng đảo ngược chiều: phải rút gọn từ bài KHÓ ĐÃ BIẾT → bài mới!")


# 6. NP-hard & NP-complete
class DM2006NPHardNPComplete(Scene):
    def construct(self):
        intro_card(self, "NP-hard &\nNP-complete", "Giao điểm của các bài toán khó nhất trong NP", RED)
        c = cap("Sơ đồ tập hợp khi P ≠ NP", color=GOLD)
        self.play(FadeIn(c))
        c_np = Circle(radius=2.3, color=BLUE, fill_color=BLUE, fill_opacity=0.16).shift(DOWN * 0.6)
        c_h = Circle(radius=2.3, color=RED, fill_color=RED, fill_opacity=0.14).shift(UP * 1.1)
        l_np = Text("NP", font=FONT, font_size=30, color=BLUE).move_to([0, -2.0, 0])
        l_h = Text("NP-hard  (vd: HALT)", font=FONT, font_size=24, color=RED).move_to([0, 2.5, 0])
        l_npc = Text("NP-complete\n(3SAT, VC, CLIQUE)", font=FONT, font_size=22, color=GOLD).move_to([0, 0.25, 0])
        self.play(Create(c_np), FadeIn(l_np), Create(c_h), FadeIn(l_h))
        self.wait(0.7)
        self.play(FadeIn(l_npc, scale=0.85))
        self.wait(1.2)
        c = swap_cap(self, c, cap("1 bài NPC ∈ P  ⇒  toàn bộ P = NP sụp đổ!", color=RED))
        self.wait(1.4)
        wipe(self, keep=(c,))
        closing_formula(self, c, "Quy trình 2 bước chứng minh B là NPC", "1) B ∈ NP      2) A ≤ₚ B  (A đã là NPC)", "Chú ý: NP-hard không bắt buộc phải thuộc NP!")


# 7. Graph Reductions: IS, CLIQUE, VC
class DM2009GraphReductions(Scene):
    def construct(self):
        intro_card(self, "Rút gọn Đồ thị:\nIS • CLIQUE • VC", "Một đồ thị, ba góc nhìn tương đương!", CYAN)
        c = cap("Tập độc lập IS (G) ↔ Phủ đỉnh VC (G) ↔ Clique (Gᶜ)", color=CYAN)
        self.play(FadeIn(c))
        pts = [[-1.6, 1.5, 0], [1.6, 1.5, 0], [1.6, -1.0, 0], [-1.6, -1.0, 0]]
        edges = VGroup(
            Line(pts[0], pts[1], color=DIM, stroke_width=3),
            Line(pts[1], pts[2], color=DIM, stroke_width=3),
            Line(pts[2], pts[3], color=DIM, stroke_width=3),
            Line(pts[3], pts[0], color=DIM, stroke_width=3),
        )
        nodes = VGroup(*[Dot(p, radius=0.28, color=WHITE) for p in pts])
        self.play(Create(edges), FadeIn(nodes))
        # Highlight IS = {0, 2}
        lbl = para("IS = {v₀, v₂}  (không kề nhau)", size=26, color=GREEN, y=-2.3)
        self.play(nodes[0].animate.set_color(GREEN), nodes[2].animate.set_color(GREEN), FadeIn(lbl))
        self.wait(1.0)
        # Complement = VC = {1, 3}
        lbl2 = para("VC = V \\ IS = {v₁, v₃}  (chạm mọi cạnh!)", size=26, color=GOLD, y=-2.3)
        self.play(nodes[1].animate.set_color(GOLD), nodes[3].animate.set_color(GOLD), Transform(lbl, lbl2))
        self.wait(1.2)
        wipe(self, keep=(c,))
        closing_formula(self, c, "Đẳng thức đẹp", "S là IS  ⇔  V \\ S là VC  ⇔  S là Clique trong Gᶜ", "Do đó: |IS| + |VC| = |V|.")


# 8. Hamilton Cycle & TSP
class DM2010HamiltonTSP(Scene):
    def construct(self):
        intro_card(self, "Hamilton Cycle\n& Bài toán TSP", "Đi qua mỗi đỉnh đúng 1 lần rồi quay về", ORANGE)
        c = cap("Tìm chu trình đi qua mọi thành phố đúng 1 lần", color=ORANGE)
        self.play(FadeIn(c))
        pts = [[-2.0, 1.5, 0], [0.0, 2.5, 0], [2.2, 1.1, 0], [1.6, -1.2, 0], [-1.5, -1.0, 0]]
        nodes = VGroup(*[Dot(p, radius=0.22, color=CYAN) for p in pts])
        cycle = Polygon(*pts, stroke_color=DIM, stroke_width=2.5)
        self.play(Create(cycle), FadeIn(nodes))
        tok = Dot(color=GOLD, radius=0.18).move_to(pts[0])
        self.play(FadeIn(tok))
        for i in range(5):
            seg = Line(pts[i], pts[(i + 1) % 5], color=GOLD, stroke_width=5)
            self.play(Create(seg), tok.animate.move_to(pts[(i + 1) % 5]), run_time=0.65)
        wlbl = para("Tổng chi phí ≤ K  →  TSP quyết định (NPC)", size=26, color=GOLD, y=-2.4)
        self.play(FadeIn(wlbl))
        self.wait(1.0)
        wipe(self, keep=(c,))
        closing_formula(self, c, "Rút gọn", "Hamilton Cycle  ≤ₚ  TSP quyết định", "Gán cạnh có sẵn = 1, cạnh thiếu = 2, ngưỡng K = n.")


# 9. Approximation Algorithms
class DM2011Approximation(Scene):
    def construct(self):
        intro_card(self, "Thuật toán\nXấp xỉ", "Không tìm được tối ưu nhanh? Đảm bảo gần tối ưu!", GREEN)
        c = cap("Xấp xỉ 2-lần cho Vertex Cover", color=GREEN)
        self.play(FadeIn(c))
        bar_opt = RoundedRectangle(width=3.0, height=0.75, corner_radius=0.12, fill_color=GREEN, fill_opacity=0.85, stroke_width=0).move_to([-1.2, 0.8, 0])
        l_opt = Text("OPT (tối ưu thật)", font=FONT, font_size=24, color=GREEN).next_to(bar_opt, UP, buff=0.18)
        bar_alg = RoundedRectangle(width=5.4, height=0.75, corner_radius=0.12, fill_color=GOLD, fill_opacity=0.85, stroke_width=0).move_to([0.0, -0.8, 0])
        bar_alg.align_to(bar_opt, LEFT)
        l_alg = Text("ALG ≤ 2 · OPT  (chọn cả 2 đầu cạnh khớp)", font=FONT, font_size=22, color=GOLD).next_to(bar_alg, DOWN, buff=0.18)
        self.play(GrowFromEdge(bar_opt, LEFT), FadeIn(l_opt))
        self.wait(0.6)
        self.play(GrowFromEdge(bar_alg, LEFT), FadeIn(l_alg))
        self.wait(1.3)
        wipe(self, keep=(c,))
        closing_formula(self, c, "Tỷ lệ xấp xỉ ρ", "ALG  ≤  ρ · OPT   (bài tối thiểu hóa)", "Metric TSP có xấp xỉ 1.5 (Christofides).")


# 10. Parameterized Complexity & FPT
class DM2012ParameterizedFPT(Scene):
    def construct(self):
        intro_card(self, "Parameterized\nComplexity (FPT)", "Cô lập phần mũ vào tham số k nhỏ!", BLUE)
        c = cap("So sánh O(nᵏ) với O(2ᵏ · n) khi k = 10, n = 10⁵", color=BLUE)
        self.play(FadeIn(c))
        b1 = badge("XP:  O(nᵏ) = (10⁵)¹⁰ = 10⁵⁰  ✗", color=RED, w=7.2, h=1.1, fs=26).move_to([0, 1.0, 0])
        b2 = badge("FPT: O(2ᵏ·n) = 1024 × 10⁵ ≈ 10⁸  ✓", color=GREEN, w=7.2, h=1.1, fs=26).move_to([0, -0.8, 0])
        self.play(FadeIn(b1, shift=UP * 0.2))
        self.wait(0.8)
        self.play(FadeIn(b2, shift=UP * 0.2))
        self.wait(1.2)
        wipe(self, keep=(c,))
        closing_formula(self, c, "Tóm tắt", "FPT:  O(f(k) · poly(n))", "Vertex Cover với tham số k chạy nhanh cỡ O(1.27ᵏ · n).")


# 11. ETH, Fine-Grained & Average-Case
class DM2013ETHFineGrained(Scene):
    def construct(self):
        intro_card(self, "ETH, Fine-grained\n& Average-case", "Nhìn sâu hơn cả phân biệt P ≠ NP", PURPLE)
        c = cap("Cận dưới mịn cho các bài toán quan trọng", color=PURPLE)
        self.play(FadeIn(c))
        items = [
            badge("ETH:  3SAT cần thời gian 2^{Ω(n)}", color=RED, w=7.2, h=1.0, fs=26),
            badge("3SUM:  khó hơn O(n^{2−ε})", color=GOLD, w=7.2, h=1.0, fs=26),
            badge("APSP:  khó hơn O(n^{3−ε})", color=CYAN, w=7.2, h=1.0, fs=26),
        ]
        vg = VGroup(*items).arrange(DOWN, buff=0.55).move_to([0, 0.2, 0])
        for it in vg:
            self.play(FadeIn(it, shift=RIGHT * 0.25), run_time=0.75)
            self.wait(0.5)
        wipe(self, keep=(c,))
        closing_formula(self, c, "Tóm tắt", "Worst-case  ≠  Average-case", "Nhiều bài NP-hard vẫn giải rất nhanh trên dữ liệu thực tế.")


# 12. Research Practice & Reading Roadmap
class DM2014ResearchRoadmap(Scene):
    def construct(self):
        intro_card(self, "Lộ trình Học &\nNghiên cứu Độ phức tạp", "Từ nền tảng Sipser đến tuyến đầu Arora–Barak", CYAN)
        c = cap("4 chặng chinh phục lý thuyết độ phức tạp", color=CYAN)
        self.play(FadeIn(c))
        steps = [
            badge("1. Nền tảng: Sipser (DFA, TM, NP)", color=GREEN, w=7.2, h=0.95, fs=25),
            badge("2. Rút gọn cổ điển: Garey & Johnson", color=BLUE, w=7.2, h=0.95, fs=25),
            badge("3. Xấp xỉ & FPT: Vazirani, Cygan", color=GOLD, w=7.2, h=0.95, fs=25),
            badge("4. Hiện đại: Arora & Barak", color=PURPLE, w=7.2, h=0.95, fs=25),
        ]
        vg = VGroup(*steps).arrange(DOWN, buff=0.45).move_to([0, 0.2, 0])
        for st in vg:
            self.play(FadeIn(st, shift=UP * 0.2), run_time=0.65)
            self.wait(0.45)
        wipe(self, keep=(c,))
        closing_formula(self, c, "Lời khuyên thực hành", "Đọc chứng minh → tự rút gọn lại → cài thử", "Xây trực giác từ các phản ví dụ và gadget nhỏ.")


# 13. Modern Apps: Complexity & Solvers
class DM2015ComplexitySolvers(Scene):
    def construct(self):
        intro_card(self, "NP-complete &\nBộ giải SAT Hiện đại", "Lý thuyết xấu nhất vs sức mạnh CDCL thực tế", GOLD)
        c = cap("Các bộ giải CDCL giải hàng triệu mệnh đề", color=GOLD)
        self.play(FadeIn(c))
        loop = VGroup(
            badge("Gán & Lan truyền (BCP)", color=BLUE, w=3.5, h=1.0, fs=22).move_to([-1.9, 1.4, 0]),
            badge("Phát hiện mâu thuẫn", color=RED, w=3.5, h=1.0, fs=22).move_to([1.9, 1.4, 0]),
            badge("Học mệnh đề mới (CDCL)", color=GREEN, w=3.5, h=1.0, fs=22).move_to([1.9, -0.8, 0]),
            badge("Quay lui thông minh", color=GOLD, w=3.5, h=1.0, fs=22).move_to([-1.9, -0.8, 0]),
        )
        a1 = Arrow(loop[0].get_right(), loop[1].get_left(), buff=0.06, color=WHITE)
        a2 = Arrow(loop[1].get_bottom(), loop[2].get_top(), buff=0.06, color=WHITE)
        a3 = Arrow(loop[2].get_left(), loop[3].get_right(), buff=0.06, color=WHITE)
        a4 = Arrow(loop[3].get_top(), loop[0].get_bottom(), buff=0.06, color=WHITE)
        self.play(FadeIn(loop[0]), GrowArrow(a1), FadeIn(loop[1]), GrowArrow(a2), FadeIn(loop[2]), GrowArrow(a3), FadeIn(loop[3]), GrowArrow(a4))
        tok = Dot(color=GOLD, radius=0.18).move_to(loop[0].get_center())
        self.play(FadeIn(tok))
        for tgt in [loop[1], loop[2], loop[3], loop[0]]:
            self.play(tok.animate.move_to(tgt.get_center()), run_time=0.65)
        self.wait(0.8)
        wipe(self, keep=(c,))
        closing_formula(self, c, "Tóm tắt", "SAT / SMT Solver  +  Mạng nơ-ron", "Hỗ trợ chứng minh định lý, kiểm chứng chip & mật mã.")
