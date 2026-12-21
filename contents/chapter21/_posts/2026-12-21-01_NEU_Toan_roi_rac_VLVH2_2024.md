---
layout: post
title: "Đề thi Toán rời rạc tự luận VLVH2 — ĐH Kinh tế Quốc dân (20/05/2024)"
chapter: "21"
order: 1
lang: vi
categories:
- chapter21
---

<style>
.exam-compact { font-size: 0.97em; }
.exam-compact h2 { margin: 1.1em 0 0.4em; font-size: 1.25em; }
.exam-compact p, .exam-compact ul { margin: 0.3em 0; }
.exam-gallery { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; margin: 6px 0; }
.exam-gallery.exam-gallery-single { grid-template-columns: minmax(0, 620px); justify-content: center; }
.exam-gallery figure { margin: 0; text-align: center; }
.exam-gallery img { width: 100%; height: auto; border: 1px solid #d0d7de; border-radius: 4px; display: block; }
.exam-gallery figcaption { font-size: 0.85em; color: #57606a; margin-top: 2px; }
.exam-compact table { font-size: 0.92em; margin: 6px 0; }
.exam-compact th, .exam-compact td { padding: 2px 8px; }
.exam-compact details { border: 1px solid #d0d7de; border-radius: 6px; padding: 4px 10px; margin: 6px 0; }
.exam-compact details[open] { background: #fafbfc; }
.exam-compact summary { cursor: pointer; font-weight: 600; padding: 2px 0; }
.exam-compact summary .exam-refs { font-weight: 400; font-size: 0.9em; color: #57606a; }
.exam-compact details > ul { padding-left: 1.2em; }
.exam-compact details li { margin: 0.35em 0; }
.exam-compact details li > ul { margin: 0.1em 0; }
@media (max-width: 560px) { .exam-gallery { grid-template-columns: 1fr; } }
</style>
<div class="exam-compact" markdown="1">

<p class="exam-note"><small>Ngôn ngữ: <strong>Tiếng Việt</strong> · <a href="{{ '/contents/en/chapter21/01_NEU_Discrete_Math_VLVH2_2024/' | relative_url }}">English</a></small></p>

Đại học Kinh tế Quốc dân, Trường Công nghệ · Toán rời rạc · Hệ VLVH, đề số VLVH2 · Ngày thi 20/05/2024 · 60 phút · 4 câu tự luận: tổ hợp, hệ thức truy hồi, quy nạp, thuật toán Dijkstra. Đề bài nằm trong ảnh gốc bên dưới; phần lời giải chỉ giữ các bước lập luận chính.

## 1. Đề thi gốc

<div class="exam-gallery exam-gallery-single">
<figure><a href="{{ site.baseurl }}/img/chapter21/neu-trr-vlvh2-2024-p1.jpg" target="_blank" rel="noopener"><img src="{{ site.baseurl }}/img/chapter21/neu-trr-vlvh2-2024-p1.jpg" alt="Đề thi Toán rời rạc VLVH2, 20/05/2024" loading="lazy" width="1240" height="1755"></a><figcaption>Đề VLVH2 · 20/05/2024</figcaption></figure>
</div>

<p class="exam-note"><small>Bấm vào ảnh để xem kích thước đầy đủ.</small></p>

## 2. Bảng kết quả và bài học tham chiếu

| Câu | Kết quả chính | Chủ đề | Bài học tham chiếu |
|---:|---|---|---|
| [Câu 1](#g1) | $$5\cdot 2\cdot 8! = 403\,200$$ | Đếm mật khẩu có ràng buộc | [07-01]({{ '/contents/chapter07/07_01_Addition_and_Multiplication_Principles/' | relative_url }}), [07-02]({{ '/contents/chapter07/07_02_Permutations_and_Combinations/' | relative_url }}) |
| [Câu 2](#g2) | $$U_n=3\cdot 2^{n-1}-3^{n-1}$$ | Truy hồi tuyến tính thuần nhất bậc hai | [10-02]({{ '/contents/chapter10/10_02_Solving_Linear_Recurrence_Relations/' | relative_url }}) |
| [Câu 3](#g3) | Đúng với mọi $$n\ge 1$$ | Quy nạp toán học | [03-03]({{ '/contents/chapter03/03_03_Mathematical_Induction/' | relative_url }}) |
| [Câu 4](#g4) | Độ dài $$9$$; $$V_1\to V_2\to V_5$$ | Thuật toán Dijkstra | [17-01]({{ '/contents/chapter17/17_01_Shortest_Path_and_Dijkstra/' | relative_url }}) |

## 3. Lời giải ngắn gọn theo từng câu

Bấm vào tiêu đề câu để mở lời giải. Đề bài chi tiết xem ở ảnh gốc phía trên.

<details markdown="1" id="g1">
<summary>Câu 1: Đếm mật khẩu <span class="exam-refs">— Bài học: <a href="{{ '/contents/chapter07/07_01_Addition_and_Multiplication_Principles/' | relative_url }}">07-01</a>, <a href="{{ '/contents/chapter07/07_02_Permutations_and_Combinations/' | relative_url }}">07-02</a></span></summary>

- Tập ký tự gồm 5 chữ cái $$\{a,b,c,d,e\}$$, 7 chữ số $$\{0,\dots,6\}$$ và 2 ký tự đặc biệt $$\{\$,\#\}$$. Mật khẩu có 9 ký tự đôi một khác nhau và chứa đủ 7 chữ số, nên 2 ký tự còn lại lấy từ 7 ký tự không phải chữ số.
- Ký tự đầu là chữ cái nên trong 2 ký tự còn lại phải có ít nhất một chữ cái; điều kiện có ít nhất một ký tự đặc biệt loại trường hợp hai chữ cái. Do đó 2 ký tự còn lại gồm đúng một chữ cái và một ký tự đặc biệt: $$5\cdot 2$$ cách chọn ([07-01]({{ '/contents/chapter07/07_01_Addition_and_Multiplication_Principles/' | relative_url }})).
- Vị trí đầu là chữ cái đã chọn; 8 vị trí còn lại là hoán vị của 7 chữ số và ký tự đặc biệt: $$8!$$ ([07-02]({{ '/contents/chapter07/07_02_Permutations_and_Combinations/' | relative_url }})).
- Vậy có $$5\cdot 2\cdot 8! = 403\,200$$ mật khẩu.

</details>

<details markdown="1" id="g2">
<summary>Câu 2: Hệ thức truy hồi $$U_n=5U_{n-1}-6U_{n-2}$$ <span class="exam-refs">— Bài học: <a href="{{ '/contents/chapter10/10_02_Solving_Linear_Recurrence_Relations/' | relative_url }}">10-02</a></span></summary>

- Phương trình đặc trưng $$r^2-5r+6=0$$ có nghiệm $$r=2$$, $$r=3$$, nên $$U_n=A\cdot 2^n+B\cdot 3^n$$ ([10-02]({{ '/contents/chapter10/10_02_Solving_Linear_Recurrence_Relations/' | relative_url }})).
- Điều kiện đầu: $$2A+3B=2$$, $$4A+9B=3$$. Suy ra $$B=-\tfrac13$$, $$A=\tfrac32$$.
- Vậy $$U_n=\dfrac{3}{2}\cdot 2^n-\dfrac{1}{3}\cdot 3^n=3\cdot 2^{n-1}-3^{n-1}$$. Kiểm tra: $$U_3=3$$, $$U_4=-3$$, khớp với hệ thức.

</details>

<details markdown="1" id="g3">
<summary>Câu 3: Quy nạp $$1+2+\dots+n=\dfrac{n(n+1)}{2}$$ <span class="exam-refs">— Bài học: <a href="{{ '/contents/chapter03/03_03_Mathematical_Induction/' | relative_url }}">03-03</a></span></summary>

- **Cơ sở.** Với $$n=1$$: $$1=\dfrac{1\cdot 2}{2}$$.
- **Quy nạp.** Giả sử $$1+2+\dots+k=\dfrac{k(k+1)}{2}$$. Khi đó
  $$1+2+\dots+k+(k+1)=\dfrac{k(k+1)}{2}+(k+1)=\dfrac{(k+1)(k+2)}{2}.$$
- Theo nguyên lý quy nạp, đẳng thức đúng với mọi $$n\ge 1$$ ([03-03]({{ '/contents/chapter03/03_03_Mathematical_Induction/' | relative_url }})).

</details>

<details markdown="1" id="g4">
<summary>Câu 4: Dijkstra từ $$V_1$$ đến $$V_5$$ <span class="exam-refs">— Bài học: <a href="{{ '/contents/chapter17/17_01_Shortest_Path_and_Dijkstra/' | relative_url }}">17-01</a></span></summary>

- Các cạnh (đọc từ hình): $$V_1V_2\,5$$, $$V_1V_3\,7$$, $$V_1V_4\,10$$, $$V_2V_3\,2$$, $$V_2V_5\,4$$, $$V_2V_7\,3$$, $$V_3V_4\,5$$, $$V_3V_5\,7$$, $$V_3V_6\,1$$, $$V_4V_6\,3$$, $$V_5V_6\,1$$, $$V_5V_7\,7$$, $$V_5V_8\,3$$, $$V_6V_8\,5$$.
- Nhãn tạm thời theo thứ tự kết nạp ([17-01]({{ '/contents/chapter17/17_01_Shortest_Path_and_Dijkstra/' | relative_url }})):

| Bước | Đỉnh kết nạp | $$V_1$$ | $$V_2$$ | $$V_3$$ | $$V_4$$ | $$V_5$$ | $$V_6$$ | $$V_7$$ | $$V_8$$ |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | $$V_1$$ | 0 | 5 | 7 | 10 | $$\infty$$ | $$\infty$$ | $$\infty$$ | $$\infty$$ |
| 1 | $$V_2$$ | | 5 | 7 | 10 | 9 | $$\infty$$ | 8 | $$\infty$$ |
| 2 | $$V_3$$ | | | 7 | 10 | 9 | 8 | 8 | $$\infty$$ |
| 3 | $$V_6$$ | | | | 10 | 9 | 8 | 8 | 13 |
| 4 | $$V_7$$ | | | | 10 | 9 | | 8 | 13 |
| 5 | $$V_5$$ | | | | 10 | 9 | | | 13 |

- Đường đi ngắn nhất từ $$V_1$$ đến $$V_5$$ có độ dài $$9$$: $$V_1\to V_2\to V_5$$. Hai đường khác cùng độ dài: $$V_1\to V_3\to V_6\to V_5$$ và $$V_1\to V_2\to V_3\to V_6\to V_5$$.

</details>

</div>
