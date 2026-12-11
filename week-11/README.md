# Tuần 11 - Nhóm W4 (Page Object Model)

Tổ chức lại toàn bộ code kiểm thử cho Đăng nhập + 5 chức năng (Tuần 6 – Tuần 10) trên `https://the-internet.herokuapp.com` theo mô hình **Page Object Model (POM)**.

## Cài đặt
```bash
pip install -r requirements.txt
```

## Chạy kiểm thử 3 lần liên tiếp & xuất báo cáo HTML
**PowerShell (Windows):**
```powershell
1..3 | ForEach-Object { pytest --html="reports/report_run_$_.html" --self-contained-html }
```

**Git Bash / macOS / Linux:**
```bash
for i in 1 2 3; do pytest --html="reports/report_run_${i}.html" --self-contained-html; done
```
