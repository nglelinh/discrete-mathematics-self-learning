---
layout: home
title: Home
lang: vi
permalink: /
---

<div class="textbook-epigraph" markdown="1">

"Mathematics is the art of giving the same name to different things."

<span class="epigraph-attribution">— Henri Poincaré</span>

</div>

Bên dưới mọi mô hình trí tuệ nhân tạo, hệ cơ sở dữ liệu hàng tỷ bản ghi, giao thức thanh toán ngân hàng hay trò chơi đồ họa thời gian thực, chiếc máy tính không hề biết đến "đường cong trơn liên tục". Ở tầng vật lý sâu nhất, nó chỉ biết đóng – ngắt các bóng bán dẫn giữa hai trạng thái rời rạc `0` và `1`, thực thi từng lệnh hữu hạn qua từng nhịp đồng hồ xung nhịp.

**Toán Rời rạc cho Khoa học Máy tính** chính là ngôn ngữ biến những xung điện nhị phân thô sơ ấy thành **tư duy thuật toán chính xác, cấu trúc dữ liệu tối ưu, mật mã bảo mật và ranh giới căn bản của những gì máy tính có thể tính toán được**. Thay vì chỉ kiểm thử một chương trình trên vài bộ dữ liệu mẫu rồi hy vọng nó không lỗi, môn học này trao cho bạn bộ công cụ để mô hình hóa chặt chẽ mọi hệ thống phần mềm và *chứng minh* nó hoạt động đúng trên mọi đầu vào có thể xảy ra.

<div class="content-box insight-box textbook-block" markdown="1">

**Tư tưởng hạt nhân xuyên suốt 20 chương.** Toàn bộ sức mạnh của Toán rời rạc trong Khoa học Máy tính xoay quanh sự chuyển hóa qua lại giữa **ba phần chính không thể tách rời**:

$$\text{Đặc tả Logic \& Bất biến} \;\Longleftrightarrow\; \text{Cấu trúc Tổ hợp \& Đồ thị} \;\Longleftrightarrow\; \text{Thuật toán \& Giới hạn Tính toán}$$

*Hiểu trực quan qua bài toán 30 giây:* Nếu $$n = 30$$ máy chủ trong trung tâm dữ liệu cần nối cáp trực tiếp đôi một với nhau (kiến trúc *full-mesh*), ta cần bao nhiêu sợi cáp? Theo cách nhìn **Tổ hợp**, mỗi cặp máy chủ là một tổ hợp chập 2 nên cần $$\binom{30}{2} = \frac{30 \times 29}{2} = 435$$ sợi cáp. Theo cách nhìn **Đồ thị**, đó là số cạnh của đồ thị đầy đủ $$K_{30}$$ — quá tốn kém so với một *cây khung* chỉ cần đúng $$n - 1 = 29$$ cạnh để giữ toàn mạng thông suốt. Và theo cách nhìn **Độ phức tạp**, tốc độ tăng $$\Theta(n^2)$$ cảnh báo ngay vì sao kiến trúc mạng ngang hàng không thể mở rộng trực tiếp lên hàng triệu nút!

</div>

<figure class="textbook-figure" style="margin: 1.6rem 0; text-align: center;">
  <img src="{{ '/img/home/intro_concept.svg' | relative_url }}" alt="Ba trụ cột của Toán rời rạc: Mạch logic cổng NAND, Đồ thị K6 cùng cây khung tối ưu, và các lớp độ phức tạp P vs NP trên Máy Turing" style="max-width: 100%; height: auto; display: block; margin: 0 auto;">
  <figcaption style="margin-top: 0.6rem; font-size: 0.92rem; color: #475569; font-style: italic;">
    Ba tầng kiến trúc của thế giới tính toán rời rạc: (1) Đại số Boole tổ hợp các cổng phổ quát NAND thành bộ xử lý số học nhị phân; (2) Tổ hợp và Lý thuyết đồ thị tối ưu hóa kết nối mạng từ $\binom{n}{2}$ cạnh xuống cây khung $n - 1$ cạnh; (3) Máy Turing và lý thuyết độ phức tạp vạch ranh giới giữa các bài toán giải nhanh đa thức ($\mathrm{P}$) với lớp bài toán $\mathrm{NP}$-Đầy đủ.
  </figcaption>
</figure>

## Sáu chặng phát triển tư duy qua 20 chương giáo trình

Giáo trình gồm **20 chương (145 bài giảng chi tiết)**, đi kèm **88 công cụ tương tác trực tiếp trên trình duyệt** (chạy từng bước BFS/DFS/Dijkstra, rút gọn bìa Karnaugh, mô phỏng máy trạng thái, tam giác Pascal...) và **136 video ngắn Manim**, sắp xếp theo sáu chặng logic – tính toán:

1. **Phần I · Chương 01–03 — Logic Hình thức và Nghệ thuật Chứng minh (16 bài):** Logic mệnh đề, logic vị từ với lượng từ $$\forall, \exists$$, quy tắc suy diễn (nền tảng của điều kiện rẽ nhánh, truy vấn SQL và bộ giải SMT hiện đại), cùng các phương pháp chứng minh trực tiếp, phản chứng, quy nạp toán học và bất biến vòng lặp.
2. **Phần II · Chương 04–06 — Tập hợp, Quan hệ và Hàm số (17 bài):** Ngôn ngữ mô hình hóa dữ liệu chính: phép toán tập hợp, quan hệ tương đương (phân hoạch bảng băm), thứ tự bộ phận (lập lịch phụ thuộc công việc DAG), song ánh và lực lượng tập hợp đếm được / không đếm được của Cantor.
3. **Phần III · Chương 07–11 — Đếm Tổ hợp, Dữ liệu Nhị phân, Truy hồi và Hàm sinh (35 bài):** Quy tắc cộng – nhân, hoán vị – tổ hợp, nguyên lý chuồng bồ câu Dirichlet (xác suất va chạm băm), biểu diễn nhị phân/bù hai/Unicode thực tế trong máy tính (Chương 09), phương trình truy hồi phân tích thuật toán đệ quy và phép biến đổi **hàm sinh** $$A(x) = \sum_{n\ge 0} a_n x^n$$.
4. **Phần IV · Chương 12–13, 16–17 — Đại số Boole, Đồ thị và Cây (22 bài):** Rút gọn mạch logic bằng đại số Boole và bìa Karnaugh; mô hình hóa mạng lưới bằng đồ thị Euler/Hamilton, cây tìm kiếm, cây khung nhỏ nhất (MST), đường đi ngắn nhất Dijkstra, tô màu đồ thị và luồng mạng.
5. **Phần V · Chương 14–15 — Thiết kế Thuật toán và Lý thuyết Số Mật mã (11 bài):** Đánh giá độ phức tạp tiệm cận $$\mathcal{O}, \Omega, \Theta$$, thuật toán Euclid mở rộng, số học đồng dư modulo, định lý số dư Trung Hoa, định lý Fermat – Euler và cơ chế mật mã khóa công khai **RSA**.
6. **Phần VI · Chương 18–20 — Mô hình Tính toán, Ngôn ngữ Hình thức và Độ phức tạp (43 bài):** Otomat hữu hạn (DFA/NFA) và biểu thức chính quy, văn phạm phi ngữ cảnh (CFG) cho trình biên dịch, **Máy Turing**, tính không giải được của bài toán dừng (*Halting Problem*) và câu hỏi thiên niên kỷ **$$\mathrm{P}$$ vs $$\mathrm{NP}$$**.

<div class="note-box" markdown="1">

**Trải nghiệm thực chiến phần cứng — Chuyển sang Nand2Tetris.** Muốn tự tay nhìn thấy các phép toán đại số Boole, số bù hai, mạch tuần tự và văn phạm dịch biến thành một chiếc máy tính hoàn chỉnh chạy được trò chơi Tetris? Hãy khám phá chuyên trang [Nand2Tetris: Xây dựng máy tính từ cổng NAND]({{ '/nand2tetris/' | relative_url }}) — đối chiếu trực tiếp 12 dự án kiến trúc máy tính với từng bài học trong giáo trình này.

</div>

## Điều kiện đầu vào và lộ trình học cá nhân hóa

**Kiến thức cần biết trước:** Chỉ cần đại số trung học phổ thông và biết đọc các đoạn mã/giả mã cơ bản; hoàn toàn không yêu cầu Giải tích. Mọi ký hiệu logic và phương pháp chứng minh đều được rèn luyện cẩn thận từ Chương 01.

| Đối tượng người học | Lộ trình đề xuất | Trọng tâm chính cần nắm vững |
|---|---|---|
| **Sinh viên KHMT & Kỹ thuật Phần mềm (Chuẩn chính quy)** | Học tuần tự **Chương 01–08** $$\rightarrow$$ **Chương 10, 12, 14, 16–17** $$\rightarrow$$ **Chương 18–20** | Logic vị từ, quy nạp, quan hệ tương đương, đếm tổ hợp, truy hồi chia để trị, đồ thị/cây, độ phức tạp và lớp $$\mathrm{NP}$$-Đầy đủ |
| **Kỹ sư Hệ thống, Phần cứng Nhúng & Bảo mật** | Chương 01–03 $$\rightarrow$$ **Chương 09, 13** (+ *Nand2Tetris*) $$\rightarrow$$ **Chương 15, 18** | Biểu diễn bit/endianness/dấu phẩy động, tối thiểu hóa mạch cổng Boole, máy hữu hạn trạng thái và số học modulo / mật mã RSA |
| **Người luyện Thuật toán Thi đấu & Khoa học Lý thuyết** | Chương 03, 07–08 $$\rightarrow$$ **Chương 10–11** $$\rightarrow$$ **Chương 12, 15–17** $$\rightarrow$$ **Chương 18–20** | Nguyên lý Dirichlet, bao hàm – loại trừ, hàm sinh, lý thuyết số, thuật toán đồ thị nâng cao, Máy Turing và phép quy dẫn đa thức |

## Vị trí trên Bản đồ Toán học và Kết nối Liên ngành

<figure class="textbook-figure" style="margin: 1.6rem 0; text-align: center;">
  <img src="{{ '/img/home/intro_math_map.svg' | relative_url }}" alt="Bản đồ nhận thức Toán rời rạc và giao lộ sang Logic toán, Tổ hợp giải tích, Đại số trừu tượng và Tối ưu hóa" style="max-width: 100%; height: auto; display: block; margin: 0 auto;">
  <figcaption style="margin-top: 0.6rem; font-size: 0.92rem; color: #475569; font-style: italic;">
    Toán rời rạc không đứng tách biệt với toán liên tục: từ hàm sinh sang Giải tích phức, từ đồng dư sang Đại số trừu tượng, và từ tối ưu đồ thị sang Quy hoạch tuyến tính/lồi.
  </figcaption>
</figure>

### Mở rộng sang các ngành Toán học hiện đại
- **Logic toán học và Trợ lý chứng minh hình thức (*Mathematical Logic & Proof Assistants*):** Từ logic vị từ (Chương 02), phương pháp chéo hóa Cantor (Chương 06) và Máy Turing (Chương 18) tiến thẳng tới **Định lý Bất toàn của Gödel** và **Tương ứng Curry–Howard** — nguyên lý sâu sắc khẳng định *mỗi chứng minh toán học chính là một chương trình máy tính có kiểu*, nền tảng của các ngôn ngữ kiểm chứng hiện đại như Lean 4, Coq và Agda.
- **Đại số trừu tượng và Lý thuyết trường hữu hạn (*Abstract Algebra & Galois Fields*):** Số học đồng dư modulo $$n$$ ở Chương 15 là cửa ngõ trực tiếp bước vào lý thuyết *nhóm, vành đa thức và trường hữu hạn* $$\mathbb{F}_{p^k}$$ — công cụ toán học vận hành mã sửa sai Reed–Solomon (trên QR code, tàu vũ trụ), mật mã đường cong Elliptic (ECC) và bằng chứng không tiết lộ tri thức (*Zero-Knowledge Proofs*).
- **Tổ hợp giải tích (*Analytic Combinatorics*):** Ở Chương 11, hàm sinh biến một dãy số đếm rời rạc $$\{a_n\}$$ thành một chuỗi lũy thừa $$A(z) = \sum a_n z^n$$; khi đưa hàm này sang mặt phẳng phức, các công cụ của Giải tích phức cho phép ước lượng tiệm cận chính xác hiệu năng trung bình của những cấu trúc dữ liệu cây và đồ thị phức tạp nhất.
- **Phương pháp xác suất trong Tổ hợp (*The Probabilistic Method*):** Khởi nguồn từ Paul Erdős, nhánh toán học này dùng kỳ vọng và bất đẳng thức xác suất để chứng minh sự tồn tại chắc chắn của những đồ thị/cấu hình tổ hợp cực trị mà mọi thuật toán dựng tường minh đều bất lực.

### Liên thông trực tiếp trong hệ sinh thái khóa học
- **[Đại số tuyến tính](https://nglelinh.github.io/linear-algebra-self-learning/):** Biểu diễn đồ thị bằng ma trận kề và ma trận Laplacian mở ra *Lý thuyết đồ thị phổ* (phân cụm đồ thị, chuỗi Markov và xếp hạng PageRank).
- **[Xác suất và Thống kê tính toán](https://nglelinh.github.io/probability-and-statistics-self-learning/):** Nối trực tiếp từ tổ hợp đếm (Chương 07–08) sang không gian xác suất rời rạc, phân phối nhị thức, thuật toán ngẫu nhiên (*Randomized Algorithms*) và bảng băm.
- **[Tối ưu hóa trong Khoa học Dữ liệu](https://nglelinh.github.io/optimization-for-data-science-self-learning/):** Các bài toán đường đi ngắn nhất, ghép cặp cực đại và luồng mạng trên đồ thị hội tụ với đối ngẫu quy hoạch tuyến tính (Chương 10) và quy hoạch số nguyên hỗn hợp MIP (Chương 24–25).
- **[Giải tích phức](https://nglelinh.github.io/complex-analysis-self-learning/) & [Math Enthusiast](https://nglelinh.github.io/math-enthusiast/):** Mở rộng hàm sinh sang giải tích tiệm cận phức, đồng thời đào sâu câu chuyện giải thưởng Turing và bài toán thiên niên kỷ $$\mathrm{P}$$ vs $$\mathrm{NP}$$.

---

*Danh mục đầy đủ 20 chương cùng tóm tắt nội dung từng chương được liệt kê ngay bên dưới — hãy bắt đầu hành trình từ **Chương 1: Logic Mệnh đề**.*
