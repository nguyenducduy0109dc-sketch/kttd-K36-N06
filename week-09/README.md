# Week 09 — Selenium Python

Bộ kiểm thử chạy trên `https://the-internet.herokuapp.com`. Pytest tự thu thập test từ `tuan-05/` (đăng nhập), `tuan-07/` (thông báo và chuyển hướng), `tuan-08/` (cookie và điều hướng) và `tests/` (W1–W4 của tuần 09).

1. W1: sắp xếp bảng dữ liệu (`/tables`).
2. W2: Basic/Digest Authentication (`/basic_auth`, `/digest_auth`).
3. W3: Entry Ad và Disappearing Elements (`/entry_ad`, `/disappearing_elements`).
4. W4: Broken Images và JavaScript onload error (`/broken_images`, `/javascript_error`).

## Chuẩn bị

```powershell
uv venv .venv --python 3.12
uv pip install --python .\.venv\Scripts\python.exe -r requirements.txt
```

Selenium 4.6+ dùng Selenium Manager nên bình thường không cần tải `chromedriver` thủ công. Máy phải có Chrome và cần Internet ở lần đầu Selenium Manager lấy driver phù hợp.

## Chạy kiểm thử

Chạy có cửa sổ Chrome để quan sát:

```powershell
.\.venv\Scripts\python.exe -m pytest -v
```

Chạy ổn định ba lần ở chế độ headless:

```powershell
.\.venv\Scripts\python.exe -m pytest --headless -q
.\.venv\Scripts\python.exe -m pytest --headless -q
.\.venv\Scripts\python.exe -m pytest --headless -q
```

Xuất báo cáo HTML:

```powershell
.\.venv\Scripts\python.exe -m pytest --headless --html=tuan-09/report.html --self-contained-html
```

Chạy riêng nhóm xác thực:

```powershell
.\.venv\Scripts\python.exe -m pytest tests/test_w2_authentication.py --headless -v
```

Ca đúng dùng Selenium để kiểm tra giao diện. Hai ca sai mật khẩu dùng thư viện HTTP chuẩn của Python để xác nhận máy chủ trả mã 401. Ảnh chụp khi một ca Selenium lỗi được lưu trong `artifacts/`.

## Tiêu chí hoàn thành và demo

- Chạy toàn bộ bộ kiểm thử ba lần liên tiếp và ghi kết quả vào `tuan-09/run_log.md`.
- Không thay `WebDriverWait` bằng `time.sleep()`.
- Video khoảng 3 phút: giới thiệu cấu trúc, chạy một test mỗi W1–W4, chỉ ra report/ảnh lỗi.
- Slide tối đa 10 trang: mục tiêu, công cụ, 4 nhóm test, kết quả ba lần chạy, lỗi đã sửa, kết luận.
- Trước khi nộp, điền link video demo vào `tuan-09/video.md` và hoàn thiện phần phản tư của từng thành viên trong `tuan-09/notes.md`.

## Lưu ý về độ ổn định

`Gallery` xuất hiện ngẫu nhiên; test chỉ reload tối đa 20 lần rồi báo lỗi rõ ràng. Basic/Digest Auth dùng URL có dạng `https://user:pass@host/path` đúng yêu cầu bài. Console JavaScript được bật qua `goog:loggingPrefs` của Chrome.
