# PHÂN TÍCH - TGDĐ SALES BOARD CLI

## 1. Mục tiêu

Xây dựng chương trình quản lý doanh số nhân viên cửa hàng Thế Giới Di Động
Quận 7 bằng Python.

Mỗi nhân viên được biểu diễn bằng một list:

[mã nhân viên, họ tên, doanh số tháng]

Ví dụ:

["NV01", "Nguyễn Hải", 120]

Bảng gốc phải giữ nguyên thứ tự khi người dùng xem xếp hạng.

## 2. Input và Output

### Chức năng 1 - Xem bảng doanh số

Input:
- Lựa chọn 1: xem theo thứ tự trong bảng.
- Lựa chọn 2: xem theo doanh số giảm dần.

Output:
- In danh sách nhân viên kèm số thứ tự.
- Nếu doanh số bằng nhau, nhân viên đứng trước trong bảng gốc được xếp trước.
- Nếu bảng rỗng, in: Chưa có nhân viên nào.
- Nếu nhập lựa chọn sai, in: Lựa chọn không hợp lệ.

### Chức năng 2 - Cập nhật nhân viên

Input:
- Mã nhân viên.
- Doanh số đơn mới là số nguyên dương.
- Hoặc mã nhân viên cần xóa.

Output:
- Cộng doanh số mới vào doanh số hiện tại.
- Xóa nhân viên khỏi bảng khi nhân viên nghỉ việc.
- Nếu mã không tồn tại, in: Lỗi: Không có nhân viên <MÃ>.
- Nếu doanh số không phải số nguyên dương, in:
  Lỗi: Doanh số phải là số nguyên dương.
- Nếu bảng rỗng, in: Chưa có nhân viên nào.
- Nếu chọn thao tác sai, in: Lựa chọn không hợp lệ.

Bảng không được thay đổi nếu dữ liệu cập nhật không hợp lệ.

### Chức năng 3 - Cao nhất và thấp nhất

Input:
- Không cần dữ liệu nhập thêm.

Output:
- In nhân viên có doanh số cao nhất.
- In nhân viên có doanh số thấp nhất.
- Nếu có nhiều người bằng doanh số cao nhất hoặc thấp nhất,
  lấy người đứng trước trong bảng.
- Nếu bảng rỗng, in: Chưa có nhân viên nào.

### Chức năng 4 - Thống kê

Lựa chọn 1: Số nhân viên đạt KPI.

Input:
- Ngưỡng KPI là số nguyên dương.

Output:
- Đếm nhân viên có doanh số lớn hơn hoặc bằng ngưỡng KPI.
- Nếu ngưỡng không hợp lệ, in:
  Lỗi: Ngưỡng KPI phải là số nguyên dương.

Lựa chọn 2: Doanh số trung bình.

Output:
- Tính tổng doanh số chia cho số nhân viên.
- Làm tròn một chữ số thập phân.
- Dùng dấu phẩy làm dấu thập phân.
- Ví dụ: Doanh số trung bình: 104,0 triệu.

Nếu bảng rỗng, in: Chưa có nhân viên nào.

### Chức năng 5 - Thoát

Output:

Đã chốt bảng doanh số. Tạm biệt!

## 3. Luồng chương trình

1. Khởi tạo dữ liệu bằng make_staff().
2. Hiển thị menu chính.
3. Nhận lựa chọn của người dùng.
4. Gọi chức năng tương ứng.
5. Kiểm tra dữ liệu trước khi cập nhật.
6. Nếu dữ liệu sai, thông báo lỗi và quay lại menu.
7. Nếu chọn thoát, kết thúc chương trình.

Mã giả:

BẮT ĐẦU
    staff_list = make_staff()

    LẶP VÔ HẠN
        Hiển thị menu
        Nhập lựa chọn

        NẾU lựa chọn = 1
            Kiểm tra bảng rỗng
            Nhập cách xem
            Hiển thị bảng tương ứng

        NẾU lựa chọn = 2
            Nhập thao tác cập nhật hoặc xóa
            Kiểm tra mã nhân viên và dữ liệu
            Thực hiện nếu hợp lệ

        NẾU lựa chọn = 3
            Kiểm tra bảng rỗng
            Tìm cao nhất và thấp nhất bằng một lượt duyệt

        NẾU lựa chọn = 4
            Kiểm tra bảng rỗng
            Thực hiện thống kê KPI hoặc trung bình

        NẾU lựa chọn = 5
            In thông báo
            THOÁT

        NẾU lựa chọn không hợp lệ
            In thông báo lỗi
KẾT THÚC

## 4. Xếp hạng: sort() và sorted()

### sort()

- Sắp xếp trực tiếp trên danh sách ban đầu.
- Thay đổi thứ tự các phần tử của bảng gốc.
- Không tạo danh sách kết quả mới.
- Phù hợp khi muốn sắp xếp luôn dữ liệu ban đầu.

### sorted()

- Trả về một danh sách mới đã được sắp xếp.
- Không làm thay đổi danh sách ban đầu.
- Cần thêm bộ nhớ để lưu danh sách kết quả.
- Phù hợp khi cần xem thứ hạng nhưng vẫn giữ nguyên bảng gốc.

### Lựa chọn

Chọn sorted() vì bảng gốc dùng để chấm công nên thứ tự nhân viên
không được thay đổi khi xem xếp hạng.

Python sử dụng thuật toán sắp xếp ổn định. Vì vậy, nếu hai nhân viên
có cùng doanh số, thứ tự tương đối ban đầu của họ vẫn được giữ nguyên.

Độ phức tạp:
- Thời gian trung bình và trường hợp xấu: O(n log n).
- Bộ nhớ phụ: O(n) cho danh sách kết quả mới.

## 5. Tìm cao nhất và thấp nhất trong một lượt duyệt

Khởi tạo:
- highest là nhân viên đầu tiên.
- lowest là nhân viên đầu tiên.

Duyệt từ nhân viên thứ hai:
- Nếu doanh số lớn hơn highest, cập nhật highest.
- Nếu doanh số nhỏ hơn lowest, cập nhật lowest.

Sử dụng toán tử > và < thay vì >= và <= để giữ người đứng trước
khi doanh số bằng nhau.

Độ phức tạp:
- Thời gian: O(n), vì mỗi nhân viên chỉ được xét một lần.
- Bộ nhớ phụ: O(1), chỉ sử dụng hai biến tham chiếu.

### So sánh với cách sắp xếp

Nếu sắp xếp danh sách rồi lấy phần tử đầu và cuối:
- Thời gian: O(n log n).
- Có thể cần bộ nhớ phụ nếu dùng sorted().
- Nếu dùng sort(), bảng gốc sẽ bị thay đổi thứ tự.

Cách duyệt một lần:
- Thời gian O(n).
- Bộ nhớ phụ O(1).
- Không làm thay đổi bảng gốc.

Vì vậy, best_and_worst sử dụng một vòng lặp duy nhất,
không dùng sort(), sorted(), max() hoặc min().

## 6. Độ phức tạp các chức năng

| Chức năng | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Tìm nhân viên | O(n) | O(1) |
| Xếp hạng | O(n log n) | O(n) |
| Cộng doanh số | O(n) | O(1) |
| Xóa nhân viên | O(n) | O(1) |
| Cao nhất và thấp nhất | O(n) | O(1) |
| Thống kê KPI | O(n) | O(1) |
| Doanh số trung bình | O(n) | O(1) |

## 7. Xử lý các trường hợp đặc biệt

- Doanh số bằng nhau: giữ thứ tự trong bảng gốc.
- Mã nhân viên không tồn tại: báo lỗi, không thay đổi bảng.
- Doanh số không hợp lệ: báo lỗi, không cập nhật.
- Ngưỡng KPI không hợp lệ: báo lỗi.
- Bảng rỗng: không thực hiện thống kê hoặc truy cập phần tử.
- Menu phụ sai: in Lựa chọn không hợp lệ.
- Menu chính sai: in thông báo yêu cầu nhập từ 1 đến 5.
- Sau mỗi lỗi, chương trình tiếp tục chạy và quay lại menu.

## 8. Kết luận

Chương trình sử dụng list để quản lý dữ liệu nhân viên.
sorted() được dùng để xem xếp hạng mà không thay đổi bảng gốc.
best_and_worst duyệt một lần để tìm đồng thời hai giá trị cực trị,
đạt O(n) thời gian và O(1) bộ nhớ phụ.