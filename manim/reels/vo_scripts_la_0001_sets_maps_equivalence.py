"""Lời dẫn tiếng Việt cho reel la_0001_sets_maps_equivalence.py: Ánh xạ (đơn, toàn, song) và lớp tương đương."""

# (start_sec, narration)
SEGMENTS = [
    (0.50, 'Chào mừng bạn đến với bài học về ánh xạ và lớp tương đương.'),
    (4.90, 'Phần một: ngôn ngữ chung của đại số tuyến tính. Ma trận thực chất là một ánh xạ giữa hai không gian vectơ.'),
    (12.60, 'Đầu tiên là đơn ánh, hay còn gọi là một đối một. Hai đầu vào khác nhau luôn cho hai đầu ra khác nhau, nên hệ A x bằng b có tối đa một nghiệm.'),
    (22.00, 'Thứ hai là toàn ánh. Mọi điểm ở tập đích đều có ít nhất một đầu vào bắn trúng, tức là hệ A x bằng b luôn có nghiệm với mọi b.'),
    (31.40, 'Thứ ba là song ánh, vừa đơn ánh vừa toàn ánh. Chỉ khi là song ánh, ta mới có ánh xạ ngược f mũ trừ một, tương ứng ma trận khả nghịch A mũ trừ một.'),
    (41.60, 'Phần hai: quan sát trực quan các mũi tên bắn từ tập nguồn X sang tập đích Y.'),
    (48.30, 'Trường hợp đầu, có hai phần tử ở X cùng trỏ vào một điểm, nên không phải đơn ánh, cũng không phủ hết Y.'),
    (56.60, 'Tiếp theo là đơn ánh: mỗi mũi tên đi tới một đích riêng biệt, nhưng vẫn còn một điểm ở Y bị bỏ trống nên chưa toàn ánh.'),
    (64.30, 'Còn đây là toàn ánh: mọi điểm ở Y đều được phủ kín, dù hai phần tử ở X trùng ảnh.'),
    (72.00, 'Cuối cùng là song ánh: ghép cặp một đối một hoàn hảo. Đảo ngược chiều mọi mũi tên ta vẫn được một ánh xạ hợp lệ.'),
    (81.50, 'Phần ba: kiểm chứng bằng hàm số quen thuộc f x bằng x bình phương, chỉ cần đổi tập nguồn hoặc tập đích là tính chất thay đổi hẳn.'),
    (88.70, 'Từ R vào R: f trừ hai bằng f hai bằng bốn nên không đơn ánh, và không có số thực nào bình phương ra trừ một nên không toàn ánh.'),
    (98.10, 'Từ R vào đoạn không tới dương vô cùng: lúc này mọi y không âm đều có căn bậc hai, nên hàm đã là toàn ánh nhưng vẫn chưa đơn ánh.'),
    (108.10, 'Thu hẹp miền nguồn về không tới dương vô cùng: hàm vừa đơn ánh vừa toàn ánh, trở thành song ánh với ánh xạ ngược là căn bậc hai.'),
    (117.70, 'Phần bốn: quan hệ tương đương và phân hoạch tập hợp thành các ngăn rời nhau.'),
    (124.90, 'Một quan hệ tương đương cần ba tiên đề: phản xạ a tương đương a, đối xứng, và bắc cầu.'),
    (134.30, 'Ví dụ quen thuộc là đồng dư mô-đu-lô ba, chia toàn bộ số nguyên thành đúng ba lớp không giao nhau: dư không, dư một, và dư hai.'),
    (143.70, 'Trong đại số tuyến tính, hai ma trận đồng dạng B bằng P nghịch đảo A P thuộc cùng một lớp tương đương, nên chung định thức, vết và trị riêng.'),
    (153.90, 'Phần năm: câu hỏi tự kiểm nhanh.'),
    (160.60, 'Nếu một ánh xạ tuyến tính đi từ không gian ba chiều R ba xuống hai chiều R hai, liệu nó có thể là đơn ánh được không?'),
    (172.50, 'Đáp án là không thể. Ép ba chiều xuống hai chiều buộc phải bóp dẹp ít nhất một chiều vào hạt nhân, nên vô số vectơ khác nhau cùng đi về vectơ không.'),
]
