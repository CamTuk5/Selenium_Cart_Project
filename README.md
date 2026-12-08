Dự án kiểm thử tự động chức năng giỏ hàng (SauceDemo) - Nhóm 8
Cấu trúc thư mục
- docs/
  - Test_Cases_QuanLyGioHang.xlsx: File kịch bản kiểm thử gốc gồm 14 test case.
  - Ket_Qua_Test_Cart.xlsx: File báo cáo kết quả chạy tự động.
- pages/
  - login_page.py: Xử lý thao tác trang đăng nhập.
  - inventory_page.py: Xử lý thao tác trang danh sách và chi tiết sản phẩm.
  - cart_page.py: Xử lý thao tác trong trang giỏ hàng.
- tests/
  - conftest.py: Khởi tạo trình duyệt, đăng nhập sẵn và tự động xuất kết quả ra file Excel.
  - test_cart_part1.py: Các kịch bản từ TC_01 đến TC_06 trên tài khoản chuẩn.
  - test_cart_part2.py: Các kịch bản từ TC_07 đến TC_12 trên tài khoản chuẩn.
  - test_cart_part3_bugs.py: Các kịch bản TC_13 và TC_14 dùng tài khoản problem_user để bắt lỗi thực tế.
- requirements.txt: Danh sách các thư viện cần cài đặt.
Cách cài đặt và chạy thử
1. Cài đặt thư viện:
   pip install -r requirements.txt
2. Chạy toàn bộ bộ kiểm thử:
   python -m pytest -v
3. Xem kết quả:
   Sau khi chạy xong, hệ thống tự động điền trạng thái (Passed/Failed) và kết quả thực tế vào file docs/Ket_Qua_Test_Cart.xlsx.
Kết quả thực hiện
- Tổng số kịch bản: 14 (từ TC_01 đến TC_14).
- Đạt (Passed): 12 kịch bản chức năng chuẩn trên tài khoản standard_user.
- Không đạt (Failed): 2 kịch bản (TC_13, TC_14) phát hiện lỗi nút thêm và xóa sản phẩm trên tài khoản problem_user.
