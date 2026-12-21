# Nana Plum Shorts

Bộ công cụ làm YouTube Shorts hoạt hình: tách video thành cảnh để học nhịp dựng, và dựng tập phim có lời thoại, phụ đề từ một file kịch bản.

## Cài đặt

Cần Python 3.10+ và ffmpeg.

    pip install -r requirements.txt
    playwright install chromium

## Tách video thành cảnh

    python tach_canh.py video.mp4
    python tach_canh.py video.mp4 --srt      # thêm lời thoại, cần faster-whisper

Kết quả nằm trong `canh/<tên video>/`: từng cảnh .mp4, ảnh đại diện, âm thanh và bảng `canh.csv` ghi độ dài mỗi cảnh. Chỉ dùng với video của bạn hoặc video bạn được phép dùng.

## Dựng tập phim

    python build.py episodes/001-kraken.json --tts edge              # tiếng Anh
    python build.py episodes/001-kraken.json --tts edge --lang vi    # tiếng Việt
    python build.py episodes/001-kraken.json --voices giong/         # giọng tự thu: 01.wav ... 19.wav

Không có `--tts edge` thì dùng giọng máy flite (cần bản ffmpeg có flite, chỉ tiếng Anh). Kết quả nằm trong `video/`: mp4 1080x1920 và phụ đề .srt Anh, Việt.

## Dựng ngay trên GitHub

Mỗi lần sửa file trong thư mục này rồi đẩy lên, GitHub Actions (`Nana Plum`) tự dựng các tập mới hoặc có thay đổi (sửa code vẽ thì dựng lại tất cả) bằng giọng tự nhiên và lưu mp4 vào `nana-plum/video/`. Nếu dịch vụ giọng edge-tts không phản hồi thì tự chuyển sang giọng Piper.

Hình, chữ và khẩu hình tự khớp theo độ dài giọng đọc.

## Làm tập mới

1. Chép `episodes/001-kraken.json`, sửa lời thoại (`en`, `vi`). Có thể thêm hiệu ứng `sfx` (boom, splash, rumble, boing, roar, chime), xem tập 2 và 3.
2. Mỗi `id` cảnh ứng với một hàm vẽ trong `scenes` (`render.html` cho tập 1, `scenes-002.js` cho tập 2, `scenes-003.js` cho tập 3). Bối cảnh mới thì phải viết thêm hàm vẽ; nhân vật (`nana`, `captain`, `kraken`, `scientist`, `asteroid`) dùng lại được.
3. Xem thử vài khung trước khi dựng: `python build.py episodes/002.json --stills 2,10,20`

## Bản quyền

Nhân vật, kịch bản, nhạc và hiệu ứng là bản gốc, tự vẽ và tự tổng hợp. Phông Fira Sans theo giấy phép SIL OFL 1.1. Điều khoản dùng giọng edge-tts cho mục đích thương mại bạn nên tự kiểm tra trước khi bật kiếm tiền.
