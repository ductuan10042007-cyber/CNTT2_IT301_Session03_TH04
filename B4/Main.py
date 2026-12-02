from doanh_so import (
    make_staff,
    rank_staff,
    update_sales,
    remove_staff,
    best_and_worst,
    count_kpi,
    average_sales,
    format_staff,
    get_staff_list
)


def show_menu():
    print("\n===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
    print("1. Xem bảng doanh số")
    print("2. Cập nhật nhân viên")
    print("3. Cao nhất và thấp nhất")
    print("4. Thống kê")
    print("5. Thoát")


def read_positive_integer(message, error_message):
    value = input(message).strip()

    try:
        number = int(value)

        if number <= 0:
            raise ValueError

        return number
    except ValueError:
        print(error_message)
        return None


def show_staff(staff_list):
    if not staff_list:
        print("Chưa có nhân viên nào.")
        return

    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")

    choice = input("Chọn cách xem: ").strip()

    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    result = get_staff_list(staff_list, int(choice))

    for index, staff in enumerate(result, start=1):
        print(f"{index}. {format_staff(staff)}")


def update_staff(staff_list):
    if not staff_list:
        print("Chưa có nhân viên nào.")
        return

    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")

    choice = input("Chọn thao tác: ").strip()

    if choice == "1":
        staff_id = input("Mã nhân viên: ").strip().upper()
        amount = read_positive_integer(
            "Doanh số đơn mới (triệu): ",
            "Lỗi: Doanh số phải là số nguyên dương."
        )

        if amount is None:
            return

        try:
            staff = update_sales(staff_list, staff_id, amount)
            print(f"Đã cập nhật: {format_staff(staff)}")
        except ValueError as error:
            print(error)

    elif choice == "2":
        staff_id = input("Mã nhân viên cần xóa: ").strip().upper()

        try:
            staff = remove_staff(staff_list, staff_id)
            print(f"Đã xóa nhân viên: {format_staff(staff)}")
        except ValueError as error:
            print(error)

    else:
        print("Lựa chọn không hợp lệ.")


def show_best_and_worst(staff_list):
    if not staff_list:
        print("Chưa có nhân viên nào.")
        return

    highest, lowest = best_and_worst(staff_list)

    print(f"Cao nhất: {format_staff(highest)}")
    print(f"Thấp nhất: {format_staff(lowest)}")


def show_statistics(staff_list):
    if not staff_list:
        print("Chưa có nhân viên nào.")
        return

    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")

    choice = input("Chọn thống kê: ").strip()

    if choice == "1":
        threshold = read_positive_integer(
            "Ngưỡng KPI (triệu): ",
            "Lỗi: Ngưỡng KPI phải là số nguyên dương."
        )

        if threshold is None:
            return

        total = count_kpi(staff_list, threshold)

        print(
            f"Đạt KPI {threshold} triệu: "
            f"{total}/{len(staff_list)} nhân viên."
        )

    elif choice == "2":
        average = average_sales(staff_list)
        formatted_average = f"{average:.1f}".replace(".", ",")
        print(f"Doanh số trung bình: {formatted_average} triệu")

    else:
        print("Lựa chọn không hợp lệ.")


def main():
    staff_list = make_staff()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_staff(staff_list)

        elif choice == "2":
            update_staff(staff_list)

        elif choice == "3":
            show_best_and_worst(staff_list)

        elif choice == "4":
            show_statistics(staff_list)

        elif choice == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, "
                "vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()