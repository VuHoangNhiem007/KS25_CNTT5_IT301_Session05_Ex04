# Phân tích và thiết kế: tiền điện bậc thang

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem tiền điện tất cả hộ | Lựa chọn 1 | Mã hộ, tên, kWh tiêu thụ và tiền điện | Hộ không dùng điện hiển thị 0 kWh và 0đ |
| Xem chi tiết bậc | Lựa chọn 2 và mã khách hàng | Chi tiết kWh và tiền ở từng bậc | Không dùng điện: Tháng này không dùng điện. |
| Ghi chỉ số mới | Mã khách hàng, chỉ số mới | Đã ghi mã, số kWh và tiền điện | Không có khách hàng; chỉ số không hợp lệ; chỉ số mới nhỏ hơn chỉ số cũ |
| Tổng tiền cả tổ | Lựa chọn 3 | Tổng tiền điện của tất cả hộ | Danh sách rỗng thì tổng tiền bằng 0 |
| Hộ dùng nhiều điện nhất | Lựa chọn 4 | Mã, tên và số kWh của hộ dùng nhiều nhất | Danh sách rỗng trả về None |
| Thoát | Lựa chọn 5 | Đã chốt sổ ghi điện. Tạm biệt! | Kết thúc chương trình |

### Các trường hợp bẫy

- 0 kWh: tiền điện bằng 0đ, không có bậc nào trong kết quả `breakdown`.
- 50 kWh: chỉ tính bậc 1.
- 51 kWh: tính 50 kWh bậc 1 và 1 kWh bậc 2.
- Trên 400 kWh: phần vượt 400 kWh được tính theo bậc 6 không giới hạn.
- Mã khách hàng không tồn tại: báo `Không có khách hàng <MÃ>`.
- Chỉ số mới không phải số nguyên không âm: báo `Chỉ số phải là số nguyên không âm`.
- Chỉ số mới nhỏ hơn chỉ số cũ: báo `Chỉ số mới không được nhỏ hơn chỉ số cũ (<cũ>)`.
- Chỉ số mới bằng chỉ số cũ: được chấp nhận, lượng điện tiêu thụ bằng 0.
- Menu phụ nhập sai: in `Lựa chọn không hợp lệ.`
- Menu chính nhập sai: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

## 2. Luồng chương trình

### Chức năng 1: Xem tiền điện

1. Hiển thị menu phụ.
2. Nếu chọn 1:
   - Duyệt danh sách hộ.
   - Tính điện tiêu thụ bằng chỉ số mới trừ chỉ số cũ.
   - Gọi `bill()` để tính tiền điện.
   - In mã, tên, kWh và tiền.
3. Nếu chọn 2:
   - Nhập mã khách hàng.
   - Tìm hộ theo mã.
   - Gọi `breakdown()` để tính chi tiết từng bậc.
   - Nếu không có điện, in thông báo không dùng điện.
   - Nếu có điện, in từng bậc.
4. Nếu nhập lựa chọn khác, in thông báo lựa chọn không hợp lệ.

### Chức năng 2: Ghi chỉ số mới

1. Nhập mã khách hàng và chỉ số mới.
2. Gọi `update_reading()`.
3. Tìm khách hàng theo mã.
4. Kiểm tra chỉ số mới có phải số nguyên không âm không.
5. Kiểm tra chỉ số mới có nhỏ hơn chỉ số cũ không.
6. Nếu hợp lệ, cập nhật chỉ số mới.
7. Tính điện tiêu thụ và tiền điện.
8. In kết quả. Nếu có lỗi, in thông báo và giữ nguyên dữ liệu.

### Chức năng 3: Tổng tiền cả tổ

1. Gọi `total_bill()` với danh sách hộ và bảng giá.
2. Tính tổng tiền điện của từng hộ bằng `bill()`.
3. Cộng lại và in tổng tiền cả tổ.

### Chức năng 4: Hộ dùng nhiều điện nhất

1. Gọi `top_user()` với danh sách hộ.
2. So sánh lượng điện tiêu thụ của các hộ.
3. Nếu bằng nhau, giữ hộ đứng trước.
4. In mã, tên và số kWh của hộ dùng nhiều nhất.

### Chức năng 5: Thoát

In thông báo chốt sổ và kết thúc vòng lặp menu.

## 3. Bốn hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `bill` | kWh nhỏ hơn hoặc bằng 0, hoặc hết bảng giá thì trả về 0 | Tính tiền bậc hiện tại rồi gọi lại `bill()` với số kWh còn lại và bảng giá bỏ bậc đầu | Mỗi lần bỏ một bậc giá nên cuối cùng hết bảng giá |
| `breakdown` | kWh nhỏ hơn hoặc bằng 0, hoặc hết bảng giá thì trả về danh sách rỗng | Tính bậc hiện tại rồi gọi lại `breakdown()` với kWh còn lại, bảng giá còn lại và tăng số bậc | Mỗi lần bỏ một bậc giá nên cuối cùng hết bảng giá |
| `total_bill` | Danh sách hộ rỗng thì trả về 0 | Tính tiền hộ đầu tiên rồi gọi lại với danh sách hộ còn lại | Mỗi lần bỏ một hộ nên cuối cùng danh sách rỗng |
| `top_user` | Danh sách rỗng trả về None; một hộ trả về chính hộ đó | Tìm hộ dùng nhiều nhất trong phần còn lại rồi so sánh với hộ đầu tiên | Mỗi lần bỏ một hộ nên cuối cùng chỉ còn một hộ |

### Chạy tay bill(230, TIERS)

Bảng giá:

- Bậc 1: 50 kWh, 1.893đ/kWh.
- Bậc 2: 50 kWh, 1.956đ/kWh.
- Bậc 3: 100 kWh, 2.271đ/kWh.
- Bậc 4: 100 kWh, 2.860đ/kWh.
- Bậc 5: 100 kWh, 3.197đ/kWh.
- Bậc 6: Không giới hạn, 3.302đ/kWh.

| Tầng | kWh còn lại | Bậc | kWh tính ở bậc | Tiền bậc |
|---|---:|---:|---:|---:|
| 1 | 230 | 1 | 50 | 94.650đ |
| 2 | 180 | 2 | 50 | 97.800đ |
| 3 | 130 | 3 | 100 | 227.100đ |
| 4 | 30 | 4 | 30 | 85.800đ |

Tổng tiền:

94.650 + 97.800 + 227.100 + 85.800 = 505.350đ.

Sau tầng 4, số kWh còn lại bằng 0 nên hàm dừng và trả về tổng tiền.

## 4. Độ sâu đệ quy

### Hàm bill và breakdown

Độ sâu đệ quy phụ thuộc vào số bậc điện được sử dụng, không phụ thuộc trực tiếp vào số kWh.

Bảng giá có 6 bậc nên số lần gọi đệ quy tối đa chỉ khoảng 6 tầng, kể cả khi hộ sử dụng lượng điện rất lớn.

Vì bậc cuối không giới hạn nên toàn bộ số điện vượt 400 kWh được tính trong một lần gọi ở bậc 6.

### Hàm total_bill và top_user

Độ sâu đệ quy phụ thuộc vào số lượng hộ trong danh sách.

Mỗi lần gọi hàm xử lý một hộ rồi gọi lại với danh sách còn lại.

Với tổ dân phố có 2.000 hộ, độ sâu đệ quy có thể lên đến khoảng 2.000 tầng.

Python mặc định giới hạn độ sâu đệ quy khoảng 1.000 tầng. Vì vậy, với 2.000 hộ, `total_bill()` và `top_user()` có thể gặp lỗi `RecursionError` do vượt giới hạn đệ quy.

Bài kiểm tra 400 hộ vẫn có thể chạy bình thường vì số tầng chưa vượt giới hạn mặc định của Python.

