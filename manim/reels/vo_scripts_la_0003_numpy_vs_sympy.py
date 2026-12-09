"""Lời dẫn tiếng Việt cho reel la_0003_numpy_vs_sympy.py: NumPy và SymPy: tốc độ và độ chính xác."""

# (start_sec, narration)
SEGMENTS = [
    (0.50, 'NumPy hay SymPy? Khi làm đại số tuyến tính trên máy tính, tốc độ và độ chính xác đánh đổi nhau thế nào?'),
    (4.90, 'Phần một: hai công cụ bổ trợ cho nhau.'),
    (12.60, 'NumPy tính bằng số thực dấu phẩy động sáu mươi bốn bit, chạy cực nhanh trên C và Fortran, giải hệ nghìn ẩn chỉ trong vài mili-giây.'),
    (22.00, 'SymPy tính toán ký hiệu chính xác tuyệt đối với phân số và căn thức, nhưng khá chậm khi kích thước ma trận lớn.'),
    (31.40, 'Nguyên tắc chọn công cụ: bài toán số lớn dùng NumPy, còn chứng minh công thức hay ma trận nhạy cảm dùng SymPy.'),
    (41.60, 'Phần hai: cạm bẫy số học mang tên ma trận Hilbert.'),
    (51.60, 'Khi kích thước n tăng lên năm, số điều kiện của ma trận Hilbert vọt lên rất nhanh, làm ta mất dần các chữ số có nghĩa.'),
    (60.60, 'Tới n bằng mười, số điều kiện vượt mười mũ mười ba. Trong hệ float sáu mươi bốn chỉ có khoảng mười sáu chữ số có nghĩa.'),
    (67.50, 'Nghĩa là NumPy gần như mất sạch độ chính xác, trong khi SymPy tính bằng phân số vẫn đúng một trăm phần trăm.'),
    (75.60, 'Phần ba: ba quy tắc vàng khi viết code NumPy.'),
    (82.80, 'Thứ nhất, không bao giờ dùng dấu bằng kép cho số thực, vì không phẩy một cộng không phẩy hai khác không phẩy ba. Hãy dùng n p allclose.'),
    (92.20, 'Thứ hai, luôn dùng n p linalg solve A b thay vì tính nghịch đảo inv A rồi nhân b, vì solve dùng phân rã L U nhanh hơn và ít sai số hơn.'),
    (101.60, 'Thứ ba, tận dụng SymPy để tự kiểm tra kết quả rút gọn bậc thang RREF hay trị riêng dạng căn thức.'),
    (111.80, 'Phần bốn: những bẫy kinh điển của người mới dùng NumPy.'),
    (119.00, 'Thứ nhất, A sao B là nhân từng phần tử tương ứng, còn nhân ma trận đúng chuẩn đại số tuyến tính phải dùng dấu a còng.'),
    (128.40, 'Thứ hai, mảng một chiều không đổi hình dạng khi chuyển vị. Muốn thành vectơ cột thực sự, hãy dùng reshape trừ một, một.'),
    (137.80, 'Thứ ba, cắt lát tạo ra view dùng chung bộ nhớ, sửa bản cắt sẽ làm hỏng ma trận gốc nếu quên gọi copy.'),
    (148.00, 'Phần năm: câu hỏi tự kiểm nhanh.'),
    (154.70, 'Cần giải hệ năm nghìn phương trình năm nghìn ẩn trên máy tính. Bạn chọn SymPy, inv A nhân b, hay n p linalg solve?'),
    (166.60, 'Đáp án chuẩn là n p linalg solve. SymPy sẽ quá chậm ở cỡ năm nghìn, còn inv A nhân b vừa chậm hơn vừa tích lũy sai số nặng hơn.'),
]
