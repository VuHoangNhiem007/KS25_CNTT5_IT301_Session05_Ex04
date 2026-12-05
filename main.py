
"""Chương trình menu dòng lệnh tiền điện tổ dân phố. Chạy: python main.py"""
from tien_dien import TIERS, make_customers, money, usage, bill, breakdown, total_bill, top_user, update_reading


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== EVN HÀ NỘI - TIỀN ĐIỆN TỔ DÂN PHỐ 12 =====")
    print("1. Xem tiền điện")
    print("2. Ghi chỉ số mới")
    print("3. Tổng tiền cả tổ")
    print("4. Hộ dùng nhiều điện nhất")
    print("5. Thoát")


def view_menu(customers):
    """Chức năng 1, menu phụ: 1 mọi hộ "<mã> | <tên> | <kWh> kWh | <tiền>"; 2 chi tiết từng bậc của một hộ."""
    print("1. Tất cả các hộ  2. Chi tiết bậc của một hộ")
    choice = input("Chọn cách xem: ").strip()

    if choice == "1":
        # Hiển thị tiền điện của tất cả các hộ
        for customer in customers:
            kwh = usage(customer)
            amount = bill(kwh, TIERS)

            print(
                f"{customer[0]} | {customer[1]} | "
                f"{kwh} kWh | {money(amount)}"
            )

    elif choice == "2":
        # Nhập mã khách hàng cần xem chi tiết
        code = input("Mã khách hàng: ").strip().upper()

        # Tìm hộ theo mã
        customer = None
        for item in customers:
            if item[0] == code:
                customer = item
                break

        if customer is None:
            print(f"Lỗi: Không có khách hàng {code}")
            return

        # Tính chi tiết từng bậc
        kwh = usage(customer)
        details = breakdown(kwh, TIERS)

        if details == []:
            print("Tháng này không dùng điện.")
        else:
            for level, used, amount in details:
                print(
                    f"Bậc {level}: {used} kWh = {money(amount)}"
                )

    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    # Lấy danh sách hộ mẫu
    customers = make_customers()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            view_menu(customers)

        elif choice == "2":
            # Nhập mã khách hàng và chỉ số mới
            code = input("Mã khách hàng: ")
            reading_text = input("Chỉ số mới: ")

            try:
                customer = update_reading(
                    customers, code, reading_text
                )

                kwh = usage(customer)
                amount = bill(kwh, TIERS)

                print(
                    f"Đã ghi {customer[0]}: "
                    f"{kwh} kWh, {money(amount)}."
                )

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            # Tính tổng tiền điện của cả tổ
            amount = total_bill(customers, TIERS)
            print(f"Tổng tiền điện cả tổ: {money(amount)}")

        elif choice == "4":
            # Tìm hộ sử dụng nhiều điện nhất
            customer = top_user(customers)

            if customer is not None:
                print(
                    f"Dùng nhiều nhất: {customer[0]} - "
                    f"{customer[1]} ({usage(customer)} kWh)"
                )

        elif choice == "5":
            print("Đã chốt sổ ghi điện. Tạm biệt!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
