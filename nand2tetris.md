---
layout: page
title: "Nand2Tetris: Xây máy tính từ cổng NAND"
lang: vi
permalink: /nand2tetris/
excerpt: "Giới thiệu khoá học Nand to Tetris (The Elements of Computing Systems): 12 project đi từ cổng NAND đến CPU, assembler, máy ảo, trình biên dịch và hệ điều hành, kèm bảng đối chiếu với các bài của giáo trình Toán Rời Rạc."
---
{% assign L = '/contents/' | relative_url %}

<article class="textbook-home-page">
<header class="textbook-chapter-header">
  <p class="textbook-chapter-label">Tài liệu bổ trợ</p>
  <h1 class="textbook-chapter-title">Nand2Tetris: Xây máy tính từ cổng NAND</h1>
  <p class="textbook-chapter-subtitle">From Nand to Tetris — Building a Modern Computer From First Principles</p>
</header>
</article>

<div class="textbook-epigraph" markdown="1">

"Building a Modern Computer From First Principles."

<span class="epigraph-attribution">— Khẩu hiệu của nand2tetris.org</span>

</div>

[**Nand to Tetris**](https://www.nand2tetris.org/) (thường viết là *Nand2Tetris*) là khoá học dẫn người học tự tay xây một hệ máy tính hoàn chỉnh — cả phần cứng lẫn phần mềm — bắt đầu từ **một loại cổng logic duy nhất là NAND**. Khoá học đi kèm cuốn sách [*The Elements of Computing Systems*](https://www.nand2tetris.org/book) của Noam Nisan và Shimon Schocken (MIT Press, đã có ấn bản thứ 2). Theo trang chủ, khoá học đang được dạy ở hơn 400 trường đại học, trường phổ thông và bootcamp; người học có thể tự học miễn phí qua bài giảng và các project trên nand2tetris.org, hoặc học trên Coursera (có phí, có chứng nhận hoàn thành).

Trang này giải thích vì sao Nand2Tetris là "phòng thí nghiệm" lý tưởng cho sinh viên Toán Rời Rạc: hầu như mỗi project đều là một chương của giáo trình này được **biến thành mạch hoặc chương trình chạy được**.

<div class="textbook-objectives" markdown="1">

**Sau khi đọc trang này, bạn sẽ:**

- Biết Nand2Tetris gồm những gì: 12 project, 2 phần (Phần cứng và Phần mềm), bộ công cụ và tài liệu.
- Thấy rõ mỗi project dùng kiến thức nào của Toán Rời Rạc và nên ôn lại bài nào trước khi làm.
- Có một lộ trình tự học song song với giáo trình.

</div>

## 1. Khoá học xây cái gì?

Toàn bộ hành trình gồm **12 project**, chia làm hai phần:

- **Phần I — Phần cứng (project 1–6).** Từ cổng NAND, lần lượt xây các cổng logic cơ bản, bộ cộng và ALU, bộ nhớ RAM, viết chương trình hợp ngữ, lắp CPU thành máy tính **Hack** 16-bit, rồi viết **assembler** dịch hợp ngữ sang mã máy. Phần này không yêu cầu kiến thức nền về khoa học máy tính.
- **Phần II — Phần mềm (project 7–12).** Trên nền phần cứng vừa xây, viết **máy ảo** (VM translator) kiểu ngăn xếp, viết chương trình bằng ngôn ngữ **Jack** (giống Java), xây **trình biên dịch** Jack hai giai đoạn (phân tích cú pháp, sinh mã) và một **hệ điều hành** nhỏ. Phần này cần biết lập trình ở mức nhập môn.

Mọi mạch đều được mô tả bằng một ngôn ngữ mô tả phần cứng (HDL) đơn giản và kiểm thử trên **Hardware Simulator**; không cần linh kiện thật.

<div class="textbook-definition" markdown="1">

**Định nghĩa (Tập cổng đầy đủ).** Một tập phép toán logic được gọi là **đầy đủ chức năng** nếu mọi hàm Boole $$f:\{0,1\}^n \to \{0,1\}$$ đều biểu diễn được chỉ bằng các phép toán trong tập đó.

</div>

<div class="textbook-theorem" markdown="1">

**Định lý (NAND là đầy đủ).** Tập $$\{\text{NAND}\}$$ là đầy đủ chức năng. Viết $$x \uparrow y = \overline{x \cdot y}$$, ta có

$$
\overline{x} = x \uparrow x, \qquad x \cdot y = (x \uparrow y) \uparrow (x \uparrow y), \qquad x + y = (x \uparrow x) \uparrow (y \uparrow y).
$$

Vì $$\{\neg, \cdot, +\}$$ đã đầy đủ (mọi hàm Boole có dạng chuẩn tắc tuyển), nên $$\{\text{NAND}\}$$ cũng đầy đủ. Đây chính là "tiền đề" của cả khoá học: project 1 cho bạn **chỉ** cổng NAND và yêu cầu xây mọi thứ còn lại.

</div>

Xem lại chứng minh và các ví dụ ở bài [Đại số Boole]({{ L }}chapter13/13_01_Boolean_Algebra_Basics/), [Hàm Boole và Các Dạng Chuẩn]({{ L }}chapter13/13_02_Boolean_Functions/) và [Cổng Logic và Tối thiểu hóa Đại số]({{ L }}chapter13/13_03_Logic_Gates_and_Minimization/).

## 2. Vì sao sinh viên Toán Rời Rạc nên làm Nand2Tetris?

Trong giáo trình, đại số Boole, số bù hai, automat hay văn phạm thường dừng ở mức giấy bút. Nand2Tetris buộc bạn **cài đặt** chúng và chạy bộ kiểm thử tự động — sai một dòng trong bảng chân trị là simulator báo lỗi ngay.

<div class="content-box insight-box textbook-block" markdown="1">

**Năm mạch kiến thức Toán Rời Rạc xuyên suốt Nand2Tetris:**

1. **Logic mệnh đề và đại số Boole** → cổng logic, MUX/DMux, ALU (project 1–2).
2. **Biểu diễn nhị phân và số bù hai** → bộ cộng 16-bit, phép trừ và số âm trong ALU (project 2).
3. **Máy trạng thái hữu hạn** → mạch tuần tự, thanh ghi, bộ đếm chương trình, chu trình nạp–thực thi của CPU (project 3, 5).
4. **Ánh xạ, bảng ký hiệu và mã hoá** → assembler và bảng ký hiệu (project 6, 11).
5. **Ngôn ngữ hình thức, văn phạm, cây phân tích, ngăn xếp** → máy ảo kiểu ngăn xếp và trình biên dịch (project 7–11).

</div>

<div class="textbook-theorem" markdown="1">

**Số bù hai trên $$n$$ bit (dùng trong ALU của Hack với $$n = 16$$).** Dãy bit $$b_{n-1}\dots b_1 b_0$$ biểu diễn số nguyên

$$
x = -b_{n-1}\,2^{n-1} + \sum_{i=0}^{n-2} b_i\, 2^i ,
$$

nên miền giá trị là $$[-2^{n-1},\, 2^{n-1}-1]$$; với $$n=16$$ là $$[-32768,\, 32767]$$. Phép đổi dấu chỉ cần đảo bit rồi cộng 1: $$-x \equiv \overline{x} + 1 \pmod{2^n}$$. Vì vậy **một bộ cộng duy nhất** làm được cả phép cộng lẫn phép trừ.

</div>

Đây đúng là nội dung của bài [Two's complement và Year 2038]({{ L }}chapter09/09_03_Twos_Complement_and_Y2038/) và [Mạch Cộng, Mạch Nhân và Các Mạch Tổ hợp Cơ bản]({{ L }}chapter13/13_07_Arithmetic_and_Basic_Combinational_Circuits/).

<div class="textbook-definition" markdown="1">

**Mạch tổ hợp và mạch tuần tự.** Đầu ra của **mạch tổ hợp** chỉ phụ thuộc đầu vào hiện tại: $$\text{out}(t) = f(\text{in}(t))$$. **Mạch tuần tự** có trạng thái nhớ theo nhịp đồng hồ; phần tử nguyên thuỷ của Nand2Tetris là flip-flop DFF với $$\text{out}(t) = \text{in}(t-1)$$. Một thanh ghi 1 bit (`Bit`) thoả

$$
\text{out}(t) = \begin{cases} \text{in}(t-1) & \text{nếu } \text{load}(t-1) = 1,\\ \text{out}(t-1) & \text{nếu } \text{load}(t-1) = 0. \end{cases}
$$

Nói cách khác, mạch tuần tự là một **máy trạng thái hữu hạn** (kiểu Moore) được cài bằng cổng logic.

</div>

So sánh với bài [Máy Mealy và Moore]({{ L }}chapter18/18_06_Mealy_and_Moore_Machines/) và [Định nghĩa DFA và Ngôn ngữ Chấp nhận]({{ L }}chapter18/18_01_DFA_Definition_and_Acceptance/).

## 3. Mười hai project và bài học liên quan

Cột "Ôn trước" chỉ ra các bài trong giáo trình này nên đọc lại trước khi bắt tay vào project. Tên project và nội dung lấy theo trang [Projects](https://www.nand2tetris.org/course) của nand2tetris.org.

### Phần I — Phần cứng

| Project | Xây gì | Toán Rời Rạc dùng tới | Ôn trước |
|---|---|---|---|
| [1. Boolean Logic](https://www.nand2tetris.org/project01) | 15 cổng từ NAND: Not, And, Or, Xor, Mux, DMux, các bản 16-bit, Or8Way, Mux4Way16, Mux8Way16, DMux4Way, DMux8Way | Bảng chân trị, dạng chuẩn tắc, tính đầy đủ của NAND, tối thiểu hoá | [1.3 Bảng chân trị]({{ L }}chapter01/01_03_Truth_Tables/), [1.4 Tương đương logic]({{ L }}chapter01/01_04_Logical_Equivalences_and_Normal_Forms/), [13.2]({{ L }}chapter13/13_02_Boolean_Functions/), [13.3]({{ L }}chapter13/13_03_Logic_Gates_and_Minimization/), [13.4 Karnaugh]({{ L }}chapter13/13_04_Karnaugh_Maps/) |
| [2. Boolean Arithmetic](https://www.nand2tetris.org/project02) | HalfAdder, FullAdder, Add16, Inc16 và ALU của Hack (kèm cờ trạng thái `zr`, `ng`) | Số nhị phân, số bù hai, mạch cộng lan truyền nhớ | [9.0 Dữ liệu nhị phân]({{ L }}chapter09/09_00_Binary_Data_Storage/), [9.3 Số bù hai]({{ L }}chapter09/09_03_Twos_Complement_and_Y2038/), [13.7 Mạch cộng]({{ L }}chapter13/13_07_Arithmetic_and_Basic_Combinational_Circuits/) |
| [3. Memory](https://www.nand2tetris.org/project03) | Từ DFF: Bit, Register, RAM8 → RAM16K, bộ đếm chương trình PC | Mạch tuần tự như máy trạng thái; địa chỉ $$k$$ bit chọn 1 trong $$2^k$$ ô | [9.4 Từ transistor đến NAND]({{ L }}chapter09/09_04_From_Transistor_to_NAND/), [18.6 Mealy và Moore]({{ L }}chapter18/18_06_Mealy_and_Moore_Machines/), [7.1 Quy tắc nhân]({{ L }}chapter07/07_01_Addition_and_Multiplication_Principles/) |
| [4. Machine Language](https://www.nand2tetris.org/project04) | Viết chương trình hợp ngữ Hack (ví dụ: phép nhân, tô đen màn hình khi bấm phím) | Vòng lặp và bất biến vòng lặp, thuật toán trên số nguyên | [3.3 Quy nạp]({{ L }}chapter03/03_03_Mathematical_Induction/), [14.1 Thuật toán]({{ L }}chapter14/14_01_Introduction_to_Algorithms/) |
| [5. Computer Architecture](https://www.nand2tetris.org/project05) | Ghép Memory, CPU thành chip Computer chạy được chương trình | Giải mã lệnh bằng hàm Boole; chu trình nạp–thực thi như máy trạng thái | [13.7 MUX, decoder]({{ L }}chapter13/13_07_Arithmetic_and_Basic_Combinational_Circuits/), [18.1 DFA]({{ L }}chapter18/18_01_DFA_Definition_and_Acceptance/) |
| [6. Assembler](https://www.nand2tetris.org/project06) | Chương trình dịch hợp ngữ Hack sang mã máy nhị phân, có bảng ký hiệu | Hàm và ánh xạ (bảng mã), đổi cơ số, quét chuỗi | [6.1 Hàm]({{ L }}chapter06/06_01_Introduction_to_Functions/), [6.2 Tính chất hàm]({{ L }}chapter06/06_02_Properties_of_Functions/), [19.1 Chuỗi và ngôn ngữ]({{ L }}chapter19/19_01_Alphabets_Strings_Languages/) |

### Phần II — Phần mềm

| Project | Xây gì | Toán Rời Rạc dùng tới | Ôn trước |
|---|---|---|---|
| [7. VM I: Stack Arithmetic](https://www.nand2tetris.org/project07) | Bộ dịch máy ảo: lệnh số học, logic và `push`/`pop` trên ngăn xếp sang hợp ngữ Hack | Ngăn xếp, ký pháp hậu tố, số bù hai | [19.8 Automat đẩy xuống]({{ L }}chapter19/19_08_Pushdown_Automata/), [16.2 Duyệt cây]({{ L }}chapter16/16_02_Tree_Traversal/) |
| [8. VM II: Program Control](https://www.nand2tetris.org/project08) | Thêm rẽ nhánh (`label`, `goto`, `if-goto`) và gọi hàm (`function`, `call`, `return`) | Đệ quy, ngăn xếp lời gọi, hệ thức truy hồi | [10.1 Hệ thức truy hồi]({{ L }}chapter10/10_01_Introduction_to_Recurrence_Relations/), [3.3 Quy nạp]({{ L }}chapter03/03_03_Mathematical_Induction/) |
| [9. High-Level Language](https://www.nand2tetris.org/project09) | Viết một ứng dụng/trò chơi nhỏ bằng ngôn ngữ Jack | Thiết kế thuật toán, cấu trúc dữ liệu | [14.1 Thuật toán]({{ L }}chapter14/14_01_Introduction_to_Algorithms/), [14.3 Độ phức tạp]({{ L }}chapter14/14_03_Complexity_of_Algorithms/) |
| [10. Compiler I: Syntax Analysis](https://www.nand2tetris.org/project10) | Tokenizer và parser theo văn phạm Jack, xuất cây cú pháp dạng XML | Biểu thức chính quy (token), văn phạm phi ngữ cảnh, cây phân tích | [18.7 Biểu thức chính quy]({{ L }}chapter18/18_07_Regular_Expressions/), [19.6 CFG]({{ L }}chapter19/19_06_CFG_Definition_and_Derivations/), [19.7 Cây phân tích]({{ L }}chapter19/19_07_Parse_Trees_and_Ambiguity/), [19.12 Compiler]({{ L }}chapter19/19_12_Compilers_and_Research_Roadmap/) |
| [11. Compiler II: Code Generation](https://www.nand2tetris.org/project11) | Sinh mã VM từ cây cú pháp, bảng ký hiệu theo phạm vi | Duyệt cây (hậu thứ tự), ánh xạ tên → vị trí | [16.2 Duyệt cây]({{ L }}chapter16/16_02_Tree_Traversal/), [6.3 Hàm hợp]({{ L }}chapter06/06_03_Inverse_Functions_and_Composition/) |
| [12. Operating System](https://www.nand2tetris.org/project12) | Thư viện hệ điều hành Jack: Math, Memory, Screen, Output, Keyboard, String, Array, Sys | Nhân/chia bằng phép dịch bit, căn bậc hai nhị phân, cấp phát bộ nhớ | [15.1 Chia hết]({{ L }}chapter15/15_01_Divisibility_and_Primes/), [14.2 Big-O]({{ L }}chapter14/14_02_Growth_of_Functions_and_Big_O_Notation/) |

<div class="note-box" markdown="1">

**Gợi ý.** Phần I không đòi hỏi lập trình: chỉ cần viết HDL và chạy bộ kiểm thử có sẵn (`.tst` và `.cmp`). Phần II cần viết chương trình bằng một ngôn ngữ tuỳ chọn (Coursera nhận Java hoặc Python).

</div>

## 4. Một ví dụ nhỏ: từ bảng chân trị đến HDL

Bộ chọn (Mux) có đầu vào $$a, b$$, bit chọn $$s$$ và đầu ra

$$
\text{out} = \overline{s}\cdot a + s\cdot b .
$$

Đây là dạng chuẩn tắc tuyển rút gọn đọc thẳng từ bảng chân trị (bài [1.4]({{ L }}chapter01/01_04_Logical_Equivalences_and_Normal_Forms/)). Trong project 1, bạn viết lại biểu thức đó bằng các chip đã xây:

```
CHIP Mux {
    IN a, b, sel;
    OUT out;
    PARTS:
    Not(in=sel, out=nsel);
    And(a=a, b=nsel, out=x);
    And(a=b, b=sel, out=y);
    Or(a=x, b=y, out=out);
}
```

Rồi Hardware Simulator chạy `Mux.tst` và so với `Mux.cmp`: đó chính là **kiểm tra tương đương logic bằng bảng chân trị**, chỉ khác là máy làm thay bạn.

## 5. Lộ trình tự học song song với giáo trình

<div class="content-box info-box textbook-block" markdown="1">

**Lộ trình gợi ý (mỗi project khoảng 1 tuần).** Coursera ước tính Phần I mất khoảng 5–10 giờ cho mỗi project, Phần II khoảng 15 giờ cho mỗi project.

1. **Học xong Chương 1 và Chương 13 (13.1–13.4)** → làm **project 1**.
2. **Học bài 9.0, 9.3 và 13.7** → làm **project 2** (bộ cộng, ALU).
3. **Học bài 9.4 và 18.6** → làm **project 3** (bộ nhớ, mạch tuần tự).
4. **Project 4–5**: viết hợp ngữ rồi lắp CPU và máy tính Hack; đối chiếu chu trình CPU với DFA (Chương 18).
5. **Project 6** (assembler): ứng dụng Chương 6 (hàm) và cách quét chuỗi ở Chương 19.
6. **Phần II (project 7–12)** sau khi học Chương 16 (cây) và Chương 19 (văn phạm, PDA): ngăn xếp, đệ quy, parser và sinh mã.

</div>

Bạn có thể dừng ở cuối Phần I (đã có một máy tính chạy được chương trình hợp ngữ) và quay lại Phần II khi học các môn Nguyên lý ngôn ngữ lập trình hay Chương trình dịch.

## 6. Công cụ và tài nguyên

- **Nand to Tetris Online IDE** — chạy ngay trên trình duyệt, không cần cài đặt, tệp tự lưu trong trình duyệt; được khuyên dùng. Phiên bản Java cho máy tính để bàn vẫn còn nhưng chủ yếu để tương thích ngược. Cả hai đều miễn phí và mã nguồn mở; xem trang [Software](https://www.nand2tetris.org/software).
- **Các công cụ trong bộ phần mềm**: Hardware Simulator (chạy và kiểm thử chip HDL), CPU Emulator (chạy chương trình Hack), VM Emulator (chạy mã máy ảo), Assembler, Jack Compiler và TextComparer (so sánh tệp kết quả).
- **Sách**: [*The Elements of Computing Systems: Building a Modern Computer from First Principles*](https://www.nand2tetris.org/book), Noam Nisan và Shimon Schocken, MIT Press (ấn bản 2).
- **Coursera**: [Nand to Tetris Part I](https://www.coursera.org/learn/build-a-computer) (phần cứng, project 1–6, không cần kiến thức nền) và [Nand to Tetris Part II](https://www.coursera.org/learn/nand2tetris2) (phần mềm, project 7–12, cần biết lập trình). Hai khoá độc lập, nhưng nên học Part I trước.
- **Trang chủ và danh sách project**: [nand2tetris.org](https://www.nand2tetris.org/) và [Projects](https://www.nand2tetris.org/course).

<div class="content-box warning-box textbook-block" markdown="1">

**Lưu ý học thuật.** Bạn được khuyến khích tự làm các project. Đừng chép lời giải có sẵn trên mạng: giá trị của Nand2Tetris nằm ở chỗ tự gỡ lỗi từng chip cho tới khi bộ kiểm thử báo "Comparison ended successfully".

</div>
