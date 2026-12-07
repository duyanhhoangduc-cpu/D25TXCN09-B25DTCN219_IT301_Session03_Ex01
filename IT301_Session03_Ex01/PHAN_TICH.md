# Phân tích bài GHTK (ghi chú)

## Đề bài muốn gì?
Làm chương trình Python quản lý các đơn giao trong ngày,Mỗi đơn có:
mã đơn, người nhận, quận, tiền thu hộ

CTRình có menu 1-5, dùng đi dùng lại đến khi chọn thoát:
1. In các đơn và cộng tổng tiền thu hộ
2. Thêm đơn mới
3. Tìm đơn theo mã, báo tìm thấy hay không và đã so sánh bao nhiêu mã
4. Đếm đơn theo quận
5. In lời chào rồi thoát

## Mình cần làm những gì?
- Trong `don_hang.py`, làm các hàm đang để `NotImplementedError`:
  - `total_cod`: đếm đơn và cộng tiền
  - `find_order`: tìm từ đầu danh sách; thấy thì dừng 
  - `add_order`: kiểm tra dữ liệu, hợp lệ thì thêm đơn vào cuối
  - `count_by_district`: đếm quận, không phân biệt chữ hoa/thường
- Tạo `main.py` để in menu, nhận lựa chọn và gọi các hàm trên
- `money()` và `format_order()` đã có sẵn để định dạng tiền và thông tin đơn
- Không sửa `kiem_tra.py`; dùng file này để tự kiểm tra bài

## Mấy chỗ dễ sai
-Mã đơn nhập vào phải bỏ khoảng trắng đầu/cuối và đổi thành chữ hoa
-Ko thêm mã đã tồn tại; kiểm tra ko phân biệt hoa thường
-Mã trống, tên trống, quận trống hoặc tiền ko phải số nguyên >= 0
  thì báo đúng `ValueError` trong docstring. Báo lỗi xong danh sách phải giữ nguyên
-Tra cứu tuần tự: tìm mã đầu trong 5 đơn là 1 lần so sánh,
  tìm mã cuối hoặc không có là 5 lần
-Menu nhập chữ, để trống, nhập số ngoài 1-5... thì báo không hợp lệ
  rồi hỏi lại, đừng để chương trình bị dừng

## Thứ tự làm cho đỡ rối
1. Làm và thử các hàm trong `don_hang.py`
2. Làm `main.py` với menu lặp
3. Chạy `python kiem_tra.py` để xem các mục đã đạt chưa

## Độ phức tạp (n là số đơn)

-Cộng sum tiền:O(n) — cần xem qua từng đơn
-find đơn: O(n) — trường hợp xấu phải so sánh hết danh sách
-Đếm theo quận: O(n) — cần kiểm tra từng đơn
-Thêm đơn: O(n) — cần kiểm tra mã có bị trùng trước khi thêm
