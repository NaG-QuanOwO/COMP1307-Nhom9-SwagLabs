# QUY ƯỚC LÀM VIỆC CHUNG – NHÓM 9

## 1. Công nghệ

Nhóm thống nhất sử dụng Python 3.11, pytest, pytest-cov, pytest-playwright, Playwright và GitHub Actions.

Không tự ý thay đổi ngôn ngữ hoặc công cụ kiểm thử mà chưa thống nhất với nhóm trưởng.

## 2. Phạm vi

- F01: Login – Quân.
- F02: Product Listing & Sorting – Nhân.
- F03: Add to Cart – Khôi.
- F04: Remove from Cart – Khôi.
- F05: Checkout – Bảo.

## 3. Mã hóa dữ liệu

Requirement ID có định dạng `REQ-Fxx-nnn`.

Test Case ID:

- `TC-LOGIN-nnn`
- `TC-PRODUCT-nnn`
- `TC-CART-nnn`
- `TC-CHECKOUT-nnn`

Mỗi test case có ID duy nhất và liên kết với một Requirement ID chính trong Google Sheets.

## 4. Quy trình thiết kế kiểm thử

Khảo sát chức năng → Đặc tả yêu cầu → Thiết kế test case → Review → Thực thi → Ghi nhận kết quả.

Kết quả mong đợi phải được xác định trước khi chạy kiểm thử. Không điều chỉnh kết quả mong đợi chỉ để khớp với hành vi thực tế.

## 5. Quy trình GitHub

Mỗi người làm việc trên nhánh riêng:

- Quân: `feature/quan-login`
- Nhân: `feature/nhan-product`
- Khôi: `feature/khoi-cart`
- Bảo: `feature/bao-checkout`

Không push trực tiếp vào `main`.

Mọi thay đổi phải được commit, push và tạo Pull Request. Pull Request cần được một thành viên khác review trước khi merge.

## 6. Quy trình Google Sheets

Sheet `TestCase`: thành viên nhập và cập nhật test case thuộc phần mình.

Sheet `RTM`: Nhân tổng hợp và kiểm tra liên kết yêu cầu.

Sheet `BaoCaoLoi`: Bảo tổng hợp từ lỗi được xác nhận.

Sheet `RuiRo`, `UocLuong`, `TongKet`: Quân quản lý và tổng hợp.

Không xóa dữ liệu hoặc công thức chung khi chưa thống nhất.

## 7. Quy trình minh chứng

Mỗi thành viên lưu ảnh, video và nhật ký kiểm thử vào thư mục Google Drive được phân công.

Tên minh chứng cần gắn với TC ID hoặc Bug ID để dễ truy vết.

Khi phát hiện lỗi, phải ghi môi trường, tài khoản, bước tái hiện, kết quả mong đợi, kết quả thực tế và minh chứng.

## 8. Tiến độ

- 18/12: Hoàn thành phần lớn đặc tả, 80 test case và RTM.
- 20/12: Hoàn thiện kiểm thử thủ công, unit test, UI automation và CI theo kế hoạch.
- 21/12: Tổng hợp báo cáo và slide.
- 22/12: Hoàn thiện video, phụ lục và kiểm tra hồ sơ.
- 23/12 trước 23:59: Nộp bài chính thức.

Những công việc không thể hoàn thành đúng hạn phải được thông báo ngay trên GitHub Issue và nhóm chat.

## 9. Nguyên tắc

Kết quả kiểm thử, lỗi và minh chứng phải trung thực. Không tạo số liệu giả để đáp ứng chỉ tiêu.

Mỗi thành viên phải hiểu, giải thích được nội dung do mình thực hiện và cập nhật tiến độ thường xuyên trên GitHub.
