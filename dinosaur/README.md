# The Last Green Valley

Code dựng phim hoạt hình 100 cảnh × 10 giây (16 phút 40 giây), 1920×1080, 30 fps, kèm lời dẫn tiếng Anh, phụ đề, nhạc nền và tiếng động. Xuất ra MP4 để tải lên YouTube.

## Lấy video từ GitHub

1. Mở tab **Actions**, chọn lần chạy mới nhất của **Dung phim khung long**.
2. Chờ chạy xong, kéo xuống mục **Artifacts**, tải **phim-hoan-chinh** (file zip).
3. Trong zip có:
   - `the_last_green_valley.mp4`: phim hoàn chỉnh, phụ đề tiếng Anh đã gắn trên hình.
   - `the_last_green_valley_en.srt` và `the_last_green_valley_vi.srt`: phụ đề Anh và Việt, thêm vào YouTube Studio ở mục **Phụ đề**.

Các mục `episode-1` đến `episode-9` là từng tập riêng (9 là đoạn kết).

## Sửa phim

| Muốn đổi | Sửa file |
| --- | --- |
| Lời dẫn, phụ đề Việt, loại nhạc, tiếng động từng cảnh | `script.txt` |
| Hình ảnh, chuyển động, góc máy từng cảnh | `web/shots.js` |
| Hình dáng, màu sắc khủng long | `web/dino.js` |
| Phong cảnh, thời tiết, hiệu ứng | `web/world.js` |
| Nhạc và tiếng động | `sound.py` |

Lưu thay đổi lên GitHub thì phim tự dựng lại.

Loại nhạc: `desolate` `wonder` `mystery` `tension` `battle` `epic` `sad` `tender` `silence`.

## Chạy trên máy tính

Cần Python 3.12 trở lên và ffmpeg.

```
pip install numpy scipy playwright
playwright install chromium
python build.py --scenes 13-15   # thử vài cảnh
python build.py --episode 3      # một tập
python build.py                  # cả phim
```

## Giọng đọc

- `kokoro`: giọng tự nhiên, GitHub Actions dùng giọng này. Chạy trên máy thì cần `pip install kokoro-onnx` và đặt hai file `kokoro-v1.0.onnx`, `voices-v1.0.bin` vào thư mục `models/`.
- `flite`: giọng máy có sẵn trong ffmpeg, không cần tải gì, dùng khi không có kokoro.

Đổi giọng kokoro bằng biến môi trường `VOICE`, ví dụ `bm_george` (nam Anh, mặc định), `am_michael` (nam Mỹ), `bf_emma` (nữ Anh).

Nhạc và tiếng động được tổng hợp hoàn toàn bằng code, không dùng bản thu có sẵn.
