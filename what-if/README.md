# What If… (video ngang 1920×1080 cho YouTube)

Tập 1: **What If You Lived on the Moon for 10 Years?** — dài đúng 180 giây.

- Lời đọc tiếng Anh (giọng Microsoft Edge "Andrew", dự phòng Piper), phụ đề tiếng Anh gắn sẵn trên hình.
- File phụ đề riêng: `video/*.en.srt` (Anh) và `video/*.vi.srt` (Việt) để tải lên YouTube Studio.
- Hình vẽ hoàn toàn bằng code (`draw.js`, `scenes.js`), nhạc và hiệu ứng tự tổng hợp trong `build.py`, không dùng tư liệu có bản quyền.

## Sửa video
1. Sửa lời trong `episodes/001-moon-10-years.json` (`en` là lời đọc, `vi` là phụ đề Việt).
2. Bấm **Commit changes**. GitHub tự dựng lại trong khoảng 10–15 phút (tab **Actions** → **What If**).
3. Video mới nằm trong thư mục `what-if/video/` của nhánh này, và trong mục **Artifacts** của lần chạy.

Độ dài luôn được canh theo `"target": 180`. Nếu viết lời dài hơn, giọng sẽ đọc nhanh hơn một chút; quá dài thì nên cắt bớt.

## Dựng trên máy
```
pip install -r requirements.txt
python build.py episodes/001-moon-10-years.json --tts edge
python build.py episodes/001-moon-10-years.json --stills 10,60,120   # chỉ xuất ảnh thử
```
