# KẾ HOẠCH KIỂM THỬ – SWAG LABS (SAUCEDEMO)

**Học phần:** COMP1307 – Kiểm thử phần mềm cơ bản  
**Nhóm:** 09 – 4 thành viên  
**Hướng đề tài:** A – Kiểm thử ứng dụng thương mại điện tử mẫu  
**Website:** https://www.saucedemo.com/  
**Hạn nộp:** 23/12/2026 – 23:59  
**Trạng thái:** Kế hoạch triển khai, cập nhật ngày 17/12/2026.

## 1. Mục tiêu kiểm thử

Dự án kiểm thử các chức năng chính của Swag Labs nhằm đánh giá tính đúng đắn của quy trình đăng nhập, quản lý sản phẩm, giỏ hàng và thanh toán mô phỏng.

Các chỉ tiêu nhóm đặt ra:

- Ít nhất 5 chức năng thuộc phạm vi kiểm thử.
- Tối thiểu 80 test case thủ công.
- Áp dụng EP/BVA cho ít nhất 3 trường dữ liệu; sử dụng thêm Decision Table và State Transition.
- Phân tích hộp trắng đối với 2 hàm mô phỏng do nhóm xây dựng.
- Tối thiểu 20 unit test, đo branch coverage và hướng tới mức ≥80%.
- Tối thiểu 10 kịch bản UI automation.
- Tự động chạy kiểm thử thông qua GitHub Actions.
- Lưu kết quả thực tế, RTM, báo cáo lỗi và minh chứng.

Không tạo kết quả Pass, lỗi hoặc minh chứng giả nhằm đạt chỉ tiêu.

## 2. Phạm vi kiểm thử

| Mã | Chức năng | Phụ trách | Manual TC |
|---|---|---|---:|
| F01 | Login và Logout | Quân | 18 |
| F02 | Product Listing & Sorting | Nhân | 16 |
| F03 | Add to Cart | Khôi | Thuộc 22 TC Cart |
| F04 | Remove from Cart | Khôi | Thuộc 22 TC Cart |
| F05 | Checkout | Bảo | 24 |
| | **Tổng** | | **80** |

**Ngoài phạm vi:** thanh toán ngân hàng thật, quản lý kho, giao nhận, quản trị hệ thống, kiểm thử xâm nhập hoặc kiểm thử tải vào website công cộng.

Việc phân chia Add to Cart và Remove from Cart thành hai chức năng riêng cần được giảng viên xác nhận.

## 3. Phương pháp và công cụ

### 3.1. Kiểm thử hộp đen

Sử dụng Equivalence Partitioning, Boundary Value Analysis, Error Guessing, Use Case Testing, Decision Table và State Transition Testing.

Các trường dữ liệu áp dụng EP/BVA bao gồm những trường có cơ sở yêu cầu và biên kiểm tra được xác nhận, ưu tiên First Name, Last Name và Postal Code trong Checkout.

### 3.2. Kiểm thử hộp trắng

Sử dụng hai hàm Python mô phỏng:

- `calculate_cart_total(items)` – Khôi.
- `validate_checkout_info(first, last, postal)` – Bảo.

Nhóm xây dựng CFG, tính Cyclomatic Complexity, xác định các đường cơ sở và đo độ bao phủ nhánh bằng pytest-cov.

Các hàm này là mã mô phỏng nghiệp vụ do nhóm tự viết, không phải mã nguồn nội bộ của SauceDemo.

### 3.3. Công cụ

| Công cụ | Vai trò |
|---|---|
| Python 3.11 | Ngôn ngữ kiểm thử |
| pytest | Unit testing |
| pytest-cov | Coverage |
| Playwright Python | UI automation |
| GitHub Actions | CI |
| GitHub Issues & PR | Quản lý nhiệm vụ, lỗi và review |
| Google Sheets | TestCase, RTM, BaoCaoLoi, RuiRo, UocLuong, TongKet |
| Google Drive | Lưu minh chứng và hồ sơ |

## 4. Tiêu chí đầu vào

Một hoạt động kiểm thử được thực hiện khi:

1. Chức năng và tiêu chí mong đợi đã được xác định.
2. Có môi trường, tài khoản và dữ liệu kiểm thử phù hợp.
3. Test case có ID, tiền điều kiện, bước thực hiện và kết quả mong đợi.
4. Thành viên được giao nhiệm vụ và có quyền truy cập hồ sơ cần thiết.
5. Các phụ thuộc cần thiết cho hoạt động kiểm thử đã sẵn sàng.

## 5. Tiêu chí đầu ra

Nhóm đặt mục tiêu:

1. Hoàn thành và ghi nhận trạng thái thực thi của 80 manual test case.
2. Hoàn thành tối thiểu 20 unit test và 10 UI automation.
3. Có kết quả coverage và CI của phiên bản cuối.
4. RTM liên kết toàn bộ các yêu cầu thuộc phạm vi được chấp thuận với test case phù hợp.
5. Các lỗi phát hiện được mô tả, có minh chứng và trạng thái xử lý rõ ràng.
6. Hoàn thành báo cáo, slide, video demo và phụ lục theo yêu cầu môn học.

Ngưỡng Pass ≥95% là mục tiêu chất lượng nội bộ, không được dùng để thay đổi kết quả kiểm thử thực tế. Các lỗi chưa xử lý phải được công khai trong báo cáo.

## 6. Quản lý rủi ro

Nhóm sử dụng ma trận Khả năng (K) × Ảnh hưởng (A), với K và A có thang đo 1–5.

| Điểm | Mức độ |
|---|---|
| 1–5 | Thấp |
| 6–14 | Trung bình |
| 15–25 | Cao |

Các nhóm rủi ro cần theo dõi:

- Chậm tiến độ thiết kế và thực thi kiểm thử.
- Khó khăn khi xây dựng kịch bản Playwright.
- Xung đột mã nguồn hoặc lỗi tích hợp Git.
- Website thử nghiệm không ổn định.
- Locator giao diện thay đổi.
- Thiếu minh chứng hoặc thông tin tái hiện lỗi.
- Không đáp ứng được các chỉ tiêu automation và unit test.
- Phân loại sai các hành vi lỗi có chủ đích của tài khoản thử nghiệm.

Điểm K/A và biện pháp xử lý được quản lý tại sheet `RuiRo`; cần được nhóm rà soát thay vì xem là các đánh giá khách quan đã được xác nhận.

## 7. Phân công nhiệm vụ

| Thành viên | Vai trò và trách nhiệm |
|---|---|
| Trần Minh Quân – TV1 | Login, 18 manual TC, 2 UI test, Test Plan, Risk, Estimation, README, CI và tích hợp |
| Nguyễn Huỳnh Ngọc Nhân – TV2 | Requirements, RTM, Product, 16 manual TC và 2 UI test |
| Nguyễn Đăng Khôi – TV3 | Cart, 22 manual TC, State Transition, 3 UI test, hàm mô phỏng và ít nhất 10 unit test |
| Kha Thái Bảo – TV4 | Checkout, 24 manual TC, Decision Table, 3 UI test, hàm mô phỏng, ít nhất 10 unit test và quản lý báo cáo lỗi |

Các thành viên sử dụng nhánh Git riêng, cập nhật Issues và đưa thay đổi vào `main` thông qua Pull Request được review.

## 8. Kế hoạch tiến độ

| Ngày | Hoạt động |
|---|---|
| 17/12 | Hoàn thiện Login; triển khai Test Plan và đặc tả các chức năng còn lại |
| 18/12 | Hoàn thiện thiết kế 80 manual TC và RTM theo kế hoạch |
| 19–20/12 | Thực thi, lưu minh chứng, viết unit/UI tests và CI |
| 21/12 | Tổng hợp báo cáo và slide |
| 22/12 | Video demo, kiểm tra phụ lục và đóng gói |
| 23/12 | Kiểm tra cuối và nộp trước 23:59 |

Các mốc nội bộ được theo dõi qua GitHub Issues; các công việc trễ hạn phải được báo cáo rõ ràng.

## 9. Ước lượng và theo dõi kết quả

Nhóm sử dụng phương pháp ước lượng ba điểm:

\[
E = \frac{a+4m+b}{6}, \qquad SD = \frac{b-a}{6}
\]

Trong đó:

- `a`: thời gian lạc quan.
- `m`: thời gian có khả năng nhất.
- `b`: thời gian bi quan.
- `E`: thời gian kỳ vọng.
- `SD`: độ lệch chuẩn ước lượng.

Mọi ước lượng được cập nhật tại sheet `UocLuong`, sau đó đối chiếu với thời gian thực tế khi hoàn thành.

### Tiến độ đã ghi nhận tại ngày 17/12/2026

**Đã thực hiện:**

- Thiết lập repository, Issues và quy ước làm việc chung.
- Thiết lập Python, pytest, Playwright và tài liệu cấu hình môi trường.
- Hoàn thành 18 test case thủ công F01 – Login; 18/18 Pass theo nhật ký kiểm thử của nhóm.
- Liên kết 10 yêu cầu F01 với 18 test case trên RTM.
- Chạy thành công 2 UI automation Login ở môi trường phát triển.

**Đang thực hiện hoặc chờ xác nhận:**

- PR tích hợp các UI test Login.
- Thiết kế và thực thi các phần F02–F05 của thành viên khác.
- Hoàn thiện đánh giá rủi ro và bảng ước lượng.
- Triển khai GitHub Actions và kiểm tra tích hợp.

**Dự kiến:**

- Hoàn thành 80 manual TC, 20 unit test và 10 UI test theo kế hoạch.
- Kiểm tra hồi quy và tổng hợp kết quả.
- Hoàn thiện báo cáo, slide, video và hồ sơ nộp.

Các con số kết quả sẽ được cập nhật theo Google Sheets và kết quả thực thi thực tế, không sử dụng mục tiêu dự kiến như kết quả đã đạt.