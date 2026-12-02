# Dữ liệu mẫu của cửa hàng
STAFF_DATA = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60]
]


def make_staff():
    # Tạo bản sao để thay đổi dữ liệu không ảnh hưởng dữ liệu mẫu
    return [staff.copy() for staff in STAFF_DATA]


def find_staff(staff_list, staff_id):
    staff_id = staff_id.strip().upper()

    for staff in staff_list:
        if staff[0] == staff_id:
            return staff

    return None


def rank_staff(staff_list):
    # sorted tạo danh sách mới, không thay đổi bảng gốc
    # Python sort ổn định nên nhân viên bằng doanh số giữ thứ tự ban đầu
    return sorted(staff_list, key=lambda staff: staff[2], reverse=True)


def update_sales(staff_list, staff_id, amount):
    staff_id = staff_id.strip().upper()

    if not isinstance(amount, int) or isinstance(amount, bool) or amount <= 0:
        raise ValueError("Lỗi: Doanh số phải là số nguyên dương.")

    staff = find_staff(staff_list, staff_id)

    if staff is None:
        raise ValueError(f"Lỗi: Không có nhân viên {staff_id}")

    staff[2] += amount
    return staff


def remove_staff(staff_list, staff_id):
    staff_id = staff_id.strip().upper()
    staff = find_staff(staff_list, staff_id)

    if staff is None:
        raise ValueError(f"Lỗi: Không có nhân viên {staff_id}")

    staff_list.remove(staff)
    return staff


def best_and_worst(staff_list):
    # Bảng rỗng không có nhân viên cao nhất hoặc thấp nhất
    if not staff_list:
        return None, None

    highest = staff_list[0]
    lowest = staff_list[0]

    # Chỉ duyệt một lần; dùng > và < để giữ người đứng trước khi bằng nhau
    for staff in staff_list[1:]:
        if staff[2] > highest[2]:
            highest = staff

        if staff[2] < lowest[2]:
            lowest = staff

    return highest, lowest


def count_kpi(staff_list, threshold):
    if (
        not isinstance(threshold, int)
        or isinstance(threshold, bool)
        or threshold <= 0
    ):
        raise ValueError("Lỗi: Ngưỡng KPI phải là số nguyên dương.")

    return sum(1 for staff in staff_list if staff[2] >= threshold)


def average_sales(staff_list):
    if not staff_list:
        return None

    total = sum(staff[2] for staff in staff_list)
    return total / len(staff_list)


def format_staff(staff):
    return f"{staff[0]} | {staff[1]} | {staff[2]} triệu"


def get_staff_list(staff_list, mode):
    if mode == 1:
        return staff_list

    if mode == 2:
        return rank_staff(staff_list)

    raise ValueError("Lựa chọn không hợp lệ.")