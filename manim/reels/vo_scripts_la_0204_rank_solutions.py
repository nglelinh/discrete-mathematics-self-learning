"""Lời dẫn tiếng Việt cho reel la_0204_rank_solutions.py: Hạng ma trận (Rank) và định lý 3 trường hợp."""

# (start_sec, narration)
SEGMENTS = [
    (0.50, 'Chỉ cần biết một con số gọi là hạng của ma trận, ta đoán ngay được hệ phương trình có bao nhiêu nghiệm.'),
    (4.90, 'Phần một: bất biến quan trọng nhất mang tên rank A.'),
    (12.60, 'Hạng r của ma trận A chính là số trụ khác không sau khi khử về dạng bậc thang, cũng là số hàng hoặc số cột độc lập tuyến tính.'),
    (22.00, 'Số biến tự do luôn bằng tổng số cột n trừ đi hạng r.'),
    (31.40, 'Điều kiện tiên quyết để hệ A x bằng b có nghiệm là hạng của A phải bằng hạng của ma trận mở rộng A gạch b.'),
    (41.60, 'Phần hai: sơ đồ quyết định ba trường hợp số nghiệm cho hệ m phương trình, n ẩn.'),
    (48.80, 'Trường hợp một: vô nghiệm. Xảy ra khi hạng của A nhỏ hơn hạng của ma trận mở rộng, tức là xuất hiện một phương trình vô lý không bằng c.'),
    (57.30, 'Trường hợp hai: nghiệm duy nhất. Xảy ra khi hai hạng bằng nhau và cùng bằng số ẩn n, không còn biến tự do nào.'),
    (65.80, 'Trường hợp ba: vô số nghiệm. Hai hạng bằng nhau nhưng nhỏ hơn n, tạo ra n trừ r biến tự do.'),
    (75.10, 'Phần ba: tự tay tìm hạng và viết nghiệm tham số cho hệ hai phương trình bốn ẩn.'),
    (82.30, 'Từ dạng rút gọn, ta thấy cột một và cột ba có trụ nên hạng r bằng hai, còn cột hai và cột bốn là hai biến tự do s và t.'),
    (91.70, 'Rút hai biến trụ x một và x ba theo s và t từ từng hàng của ma trận.'),
    (101.10, 'Gom lại thành dạng vectơ tham số: một điểm gốc cộng s nhân vectơ thứ nhất cộng t nhân vectơ thứ hai, tạo thành mặt phẳng hai chiều trong R bốn.'),
    (111.30, 'Phần bốn: tại sao một hệ tuyến tính không bao giờ có đúng hai nghiệm?'),
    (118.50, 'Giả sử có hai nghiệm phân biệt x một và x hai cùng thỏa A x bằng b.'),
    (127.90, 'Xét tổ hợp một trừ t nhân x một cộng t nhân x hai: nhân A vào vẫn ra đúng b với mọi số thực t, nghĩa là cả đường thẳng qua hai điểm đều là nghiệm.'),
    (137.30, 'Hệ quả đẹp cho hệ có ít phương trình hơn ẩn: hạng tối đa bằng m nên luôn nhỏ hơn n, hệ không bao giờ có nghiệm duy nhất.'),
    (147.50, 'Phần năm: câu hỏi tự kiểm nhanh.'),
    (154.20, 'Ma trận A cỡ bốn nhân sáu có hạng bằng ba và hệ A x bằng b có nghiệm. Tập nghiệm có bao nhiêu biến tự do?'),
    (166.10, 'Số biến tự do bằng số cột n trừ hạng r, tức là sáu trừ ba bằng ba biến tự do. Nhớ dùng số cột sáu, đừng nhầm sang số hàng bốn.'),
]
