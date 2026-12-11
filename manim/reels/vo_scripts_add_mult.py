"""Lời dẫn tiếng Việt cho reel add_mult.py (bài 07-01).

Bản phát hành là video không tiếng. File này để thu âm và ghép lời sau
(Gemini TTS / routine hàng ngày). Không nằm trong bước dựng video.

Định dạng mỗi nhịp: (thời điểm bắt đầu, giây), tên cảnh, lời nói tự nhiên.
Tám đoạn, mỗi đoạn phủ vài thay đổi trên hình. Thời điểm từ Marks bản 1080p60;
mỗi đoạn phải kết thúc trước mốc tiếp theo.
"""

# (start_sec, scene_key, narration)
BEATS = [
    (1.05, "hook",
     "Ba món mặn, hai món ngọt. Năm cách hay sáu cách? "
     "Tùy câu hỏi. Chọn đúng một món, hay chọn một cặp?"),
    (18.25, "add",
     "Chọn đúng một món: hoặc mặn, hoặc ngọt. Hai nhóm không trùng. "
     "Ba cộng hai bằng năm. Đây là quy tắc cộng."),
    (36.15, "mult",
     "Giờ chọn combo: một món mặn, rồi một món ngọt. "
     "Mỗi món mặn ghép với hai món ngọt, điền từng hàng. "
     "Ba nhân hai bằng sáu cặp. Đây là quy tắc nhân, cũng là tích Descartes. "
     "Nhớ một câu: hoặc thì cộng, rồi thì nhân."),
    (71.55, "trip",
     "Một chuyến bay từ Hà Nội tới Đà Nẵng, có bao nhiêu cách? "
     "Ba chuyến bay thẳng, màu vàng. "
     "Hoặc quá cảnh thành phố Hồ Chí Minh: bốn chuyến xuống, rồi hai chuyến tiếp."),
    (101.43, "eleven",
     "Bốn nhân hai bằng tám đường quá cảnh. "
     "Hai phương án không đi cùng lúc, được cộng: ba cộng tám bằng mười một cách."),
    (119.23, "recap",
     "Chia trường hợp rời nhau thì cộng. Các bước nối tiếp thì nhân."),
    (128.33, "puzzle",
     "Mã PIN bốn chữ số. Hỏi có ít nhất một chữ 9, bao nhiêu mã? "
     "Cộng số mã có 9 ở vị trí 1, rồi 2, rồi 3, rồi 4 — được không?"),
    (148.63, "overlap",
     "Mã 9999 bị đếm bốn lần. Các nhóm không rời nhau, không được cộng. "
     "Gợi ý: đếm phần bù. Viết câu trả lời ở bình luận, mình sẽ đọc hết."),
]
