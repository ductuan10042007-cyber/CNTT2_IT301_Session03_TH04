import unittest
import subprocess
import sys

from doanh_so import (
    make_staff,
    find_staff,
    rank_staff,
    update_sales,
    remove_staff,
    best_and_worst,
    count_kpi,
    average_sales,
    get_staff_list
)


class TestTGDDSalesBoard(unittest.TestCase):

    def test_make_staff(self):
        staff_list = make_staff()

        self.assertEqual(len(staff_list), 5)
        self.assertEqual(staff_list[0][0], "NV01")
        self.assertEqual(staff_list[2][0], "NV03")

        staff_list[0][2] = 999
        self.assertEqual(make_staff()[0][2], 120)

    def test_rank_staff(self):
        staff_list = make_staff()
        original = [staff.copy() for staff in staff_list]

        ranked = rank_staff(staff_list)

        self.assertEqual(
            [staff[0] for staff in ranked],
            ["NV03", "NV01", "NV02", "NV04", "NV05"]
        )

        self.assertEqual(staff_list, original)
        self.assertIsNot(ranked, staff_list)

    def test_update_and_remove_staff(self):
        staff_list = make_staff()

        updated = update_sales(staff_list, "NV01", 30)

        self.assertEqual(updated[2], 150)
        self.assertEqual(find_staff(staff_list, "NV01")[2], 150)

        removed = remove_staff(staff_list, "NV05")

        self.assertEqual(removed[0], "NV05")
        self.assertIsNone(find_staff(staff_list, "NV05"))
        self.assertEqual(len(staff_list), 4)

        with self.assertRaisesRegex(ValueError, "Không có nhân viên NV99"):
            update_sales(staff_list, "NV99", 10)

        with self.assertRaisesRegex(ValueError, "Không có nhân viên NV99"):
            remove_staff(staff_list, "NV99")

    def test_best_and_worst(self):
        staff_list = [
            ["NV01", "Nguyễn Hải", 100],
            ["NV02", "Trần Mai", 50],
            ["NV03", "Lê Phong", 100],
            ["NV04", "Phạm Quỳnh", 50]
        ]

        highest, lowest = best_and_worst(staff_list)

        self.assertEqual(highest[0], "NV01")
        self.assertEqual(lowest[0], "NV02")

        self.assertEqual(best_and_worst([]), (None, None))

    def test_statistics(self):
        staff_list = make_staff()

        self.assertEqual(count_kpi(staff_list, 100), 2)
        self.assertEqual(count_kpi(staff_list, 95), 4)
        self.assertEqual(average_sales(staff_list), 104.0)
        self.assertIsNone(average_sales([]))

    def test_invalid_data_and_empty_board(self):
        staff_list = make_staff()
        original = [staff.copy() for staff in staff_list]

        with self.assertRaises(ValueError):
            update_sales(staff_list, "NV01", 0)

        with self.assertRaises(ValueError):
            update_sales(staff_list, "NV01", -10)

        with self.assertRaises(ValueError):
            count_kpi(staff_list, 0)

        self.assertEqual(staff_list, original)

        for staff in staff_list.copy():
            remove_staff(staff_list, staff[0])

        self.assertEqual(staff_list, [])
        self.assertEqual(best_and_worst(staff_list), (None, None))
        self.assertIsNone(average_sales(staff_list))

        with self.assertRaises(ValueError):
            get_staff_list(staff_list, 3)

    def test_main_cli(self):
        user_input = "\n".join([
            "9",
            "1",
            "2",
            "3",
            "4",
            "1",
            "100",
            "4",
            "2",
            "2",
            "1",
            "NV01",
            "20",
            "2",
            "1",
            "NV99",
            "10",
            "2",
            "1",
            "NV02",
            "0",
            "2",
            "2",
            "NV05",
            "1",
            "1",
            "3",
            "4",
            "1",
            "100",
            "5"
        ]) + "\n"

        result = subprocess.run(
            [sys.executable, "main.py"],
            input=user_input,
            text=True,
            capture_output=True,
            timeout=10
        )

        output = result.stdout

        self.assertEqual(result.returncode, 0)

        self.assertIn(
            "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.",
            output
        )

        self.assertIn(
            "1. NV03 | Lê Phong | 150 triệu",
            output
        )

        self.assertIn(
            "Cao nhất: NV03 | Lê Phong | 150 triệu",
            output
        )

        self.assertIn(
            "Đạt KPI 100 triệu: 2/5 nhân viên.",
            output
        )

        self.assertIn(
            "Doanh số trung bình: 104,0 triệu",
            output
        )

        self.assertIn(
            "Lỗi: Không có nhân viên NV99",
            output
        )

        self.assertIn(
            "Lỗi: Doanh số phải là số nguyên dương.",
            output
        )

        self.assertIn(
            "Đã chốt bảng doanh số. Tạm biệt!",
            output
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)