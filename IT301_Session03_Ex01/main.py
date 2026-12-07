from don_hang import (add_order,count_by_district,find_order,format_order,make_orders,total_cod,)

def show_menu():
    print("===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def main():
    orders = make_orders()

    while True:
        show_menu()
        try:
            choice = int(input("Chọn chức năng (1-5): ").strip())
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        if choice < 1 or choice > 5:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        if choice == 1:
            for number, order in enumerate(orders, start=1):
                print(f"{number}. {format_order(order)}")
            order_count, cod_total = total_cod(orders)
            print(f"Tổng: {order_count} đơn, thu hộ {money(cod_total)}")
        elif choice == 2:
            code = input("Nhập mã đơn: ")
            name = input("Nhập người nhận: ")
            district = input("Nhập quận: ")
            cod_text = input("Nhập tiền thu hộ: ")
            try:
                order = add_order(orders, code, name, district, cod_text)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                print(f"Đã thêm đơn {order[0]}. Hiện có {len(orders)} đơn.")
        elif choice == 3:
            code = input("Nhập mã đơn: ")
            order, comparisons = find_order(orders, code)
            if order is None:
                normalized_code = code.strip().upper()
                print(
                    f"Không tìm thấy đơn {normalized_code} "
                    f"(đã so sánh {comparisons} mã)."
                )
            else:
                print(
                    f"Tìm thấy: {format_order(order)} "
                    f"(đã so sánh {comparisons} mã)."
                )
        elif choice == 4:
            district = input("Nhập tên quận: ")
            count = count_by_district(orders, district)
            print(f"Quận {district.strip()} có {count} đơn.")
        else:
            print("Đã lưu ca làm việc. Tạm biệt!")
            break


if __name__ == "__main__":
    main()
