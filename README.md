# COMP1307 - Software Testing Project

## Thông tin đề tài
- Môn học: Kiểm thử phần mềm cơ bản
- Đề tài: Kiểm thử ứng dụng thương mại điện tử mẫu
- Ứng dụng: Swag Labs (SauceDemo)
- Website: https://www.saucedemo.com/
- Hướng đề tài: A

## Thành viên
1. Trần Minh Quân - 50.01.104.126
2. Nguyễn Huỳnh Ngọc Nhân - 50.01.104.106
3. Nguyễn Đăng Khôi - 50.01.104.077
4. Kha Thái Bảo - 50.01.104.011

## Phạm vi kiểm thử dự kiến
- Đăng nhập
- Sắp xếp sản phẩm
- Thêm sản phẩm vào giỏ hàng
- Xóa sản phẩm khỏi giỏ hàng
- Thanh toán

## Công cụ dự kiến
- Python 3.11
- pytest
- Playwright (Python) / pytest-playwright
- GitHub Actions
- GitHub Issues

## Hướng dẫn cài đặt và chạy kiểm thử
### Yêu cầu
- Python 3.11
- Git
- VS Code (khuyến nghị)

### Cài đặt trên Windows (PowerShell)

1. Tạo môi trường ảo:

    python -m venv .venv

2. Kích hoạt môi trường:

    .\.venv\Scripts\Activate.ps1

3. Cài thư viện:

    python -m pip install -r requirements.txt

4. Cài trình duyệt Chromium:

    python -m playwright install chromium

### Chạy kiểm thử

Chạy toàn bộ test (khi đã có test):

    python -m pytest -v

Chạy UI test:

    python -m pytest tests/ui -m ui -v

Chạy riêng Login:

    python -m pytest tests/ui/test_login.py -v

### Quy trình cộng tác

- Mỗi thành viên làm việc trên nhánh feature riêng.
- Không push trực tiếp lên main.
- Tạo Pull Request, review và merge sau khi kiểm tra.
- Kết quả kiểm thử thủ công và RTM được quản lý trên Google Sheets.
- Minh chứng được lưu trong Google Drive chung.

Xem docs/QUY_UOC_CHUNG.md để biết quy định chi tiết.

## Tiến độ
- Buổi 3-4: Đăng ký và kế hoạch
- Buổi 4-7: Thiết kế và thực thi kiểm thử
- Buổi 8-9: Hộp trắng, Unit Test, CI
- Buổi 10: Tự động hóa, hồi quy, báo cáo

