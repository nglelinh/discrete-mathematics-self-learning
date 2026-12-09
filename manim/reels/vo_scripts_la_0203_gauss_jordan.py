"""Lời dẫn tiếng Việt cho reel la_0203_gauss_jordan.py: Khử Gauss (REF) và Gauss-Jordan (RREF)."""

# (start_sec, narration)
SEGMENTS = [
    (0.50, 'Khử Gauss và Gauss-Jordan: hai thuật toán xương sống để giải mọi hệ phương trình tuyến tính.'),
    (4.90, 'Phần một: phân biệt dạng bậc thang REF và dạng bậc thang rút gọn RREF.'),
    (12.60, 'Dạng bậc thang REF chỉ yêu cầu các hàng không ở dưới cùng và toàn bộ phần tử bên dưới mỗi trụ đều bằng không, sau đó thế ngược lên.'),
    (22.00, 'Dạng bậc thang rút gọn RREF đi xa hơn: mọi trụ phải bằng một và cả phía trên lẫn phía dưới mỗi trụ đều bằng không.'),
    (31.40, 'Dạng REF đủ để giải hệ nhanh trên máy tính, còn RREF là duy nhất cho mỗi ma trận nên rất tiện đọc nghiệm trực tiếp.'),
    (41.60, 'Phần hai: theo dõi hoạt ảnh khử ma trận ba nhân ba từng bước một.'),
    (48.10, 'Khởi tạo ma trận mở rộng với trụ đầu tiên bằng một ở góc trên trái.'),
    (55.60, 'Pha xuôi bước một: khử hai hàng dưới để toàn bộ cột một bên dưới trụ trở thành số không.'),
    (63.30, 'Pha xuôi bước hai: dùng trụ hai khử cột hai, đạt dạng bậc thang REF và đọc ngay được z bằng ba.'),
    (71.00, 'Pha ngược Gauss-Jordan: khử sạch cả phần bên trên các trụ, thu được ma trận đơn vị và đọc thẳng x bằng một, y bằng hai, z bằng ba.'),
    (80.50, 'Phần ba: chi phí tính toán bậc n lập phương và lý do máy tính thích khử Gauss.'),
    (87.70, 'Khử Gauss kèm thế ngược chỉ tốn khoảng hai phần ba n lập phương phép tính, giải hệ một nghìn ẩn trong khoảng mười mili-giây.'),
    (97.10, 'Gauss-Jordan khử cả phía trên nên tốn tới một nhân n lập phương phép tính, đắt hơn năm mươi phần trăm, thường dùng để tìm ma trận nghịch đảo.'),
    (106.50, 'Trên máy tính thực tế, ta luôn đổi hàng để đưa phần tử trị tuyệt đối lớn nhất lên làm trụ, tránh chia cho số gần không gây nổ sai số.'),
    (116.70, 'Phần bốn: ba dấu hiệu nhận biết ngay số nghiệm khi nhìn vào ma trận bậc thang.'),
    (123.90, 'Nếu xuất hiện hàng toàn không bên trái nhưng vế phải c khác không, đó là điều vô lý không bằng c, hệ vô nghiệm ngay lập tức.'),
    (133.30, 'Nếu không có hàng vô lý và mọi cột biến đều có trụ, không có biến tự do nào, hệ có nghiệm duy nhất.'),
    (142.70, 'Nếu có ít nhất một cột biến không có trụ, cột đó tương ứng biến tự do và hệ có vô số nghiệm.'),
    (152.90, 'Phần năm: câu hỏi tự kiểm nhanh.'),
    (159.60, 'Ma trận gồm ba hàng: một hai không, không không một, và không không không đã ở dạng bậc thang rút gọn RREF chưa?'),
    (171.50, 'Rồi. Các trụ ở cột một và cột ba đều bằng một, trên và dưới mọi trụ đều là không. Cột hai không có trụ là biến tự do hoàn toàn hợp lệ.'),
]
