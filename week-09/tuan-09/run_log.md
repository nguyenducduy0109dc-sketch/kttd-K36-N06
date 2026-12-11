# Nhật ký kiểm thử tuần 09

Phạm vi gồm 33 ca thuộc các tuần 05, 07, 08 và các nhóm W1–W4 của tuần 09. Các ca Selenium chạy trên Chrome headless; hai ca từ chối mật khẩu Basic/Digest kiểm tra HTTP 401 trực tiếp. Trang kiểm thử là The Internet.

## Lượt chẩn đoán

| Passed | Failed | Thời gian |
|---:|---:|---:|
| 31 | 2 | 210.05 giây |

- `test_tc04_login_de_trong` đọc `#flash` trước khi thông báo xuất hiện. Đã thêm điều kiện chờ nội dung thông báo.
- `test_tc05_dang_xuat_thanh_cong` dùng CSS selector không khớp nút Logout. Đã chờ vào trang `/secure`, tìm Logout theo chữ hiển thị rồi chờ trang đăng nhập và thông báo đăng xuất.

## Chạy xác nhận sau khi sửa

Lệnh chạy từ thư mục gốc là `.\.venv\Scripts\python.exe -m pytest --headless -q --tb=short`. Lượt cuối thêm `--html=tuan-09/report.html --self-contained-html`.

| Lượt | Passed | Failed | Thời gian |
|---:|---:|---:|---:|
| 1 | 33 | 0 | 210.82 giây |
| 2 | 33 | 0 | 201.58 giây |
| 3 | 33 | 0 | 198.09 giây |

Toàn bộ 33 ca pass trong cả ba lượt liên tiếp. Báo cáo [report.html](report.html) ghi kết quả lượt 3. Các lượt trên dùng Chrome cục bộ ở chế độ headless.
