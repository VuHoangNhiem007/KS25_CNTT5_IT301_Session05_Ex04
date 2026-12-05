
"""Nghiệp vụ tính tiền điện bậc thang cho một tổ dân phố, Điện lực EVN Hà Nội.

Mỗi hộ là một list: [mã khách hàng, tên chủ hộ, chỉ số cũ, chỉ số mới] (kWh). Điện tiêu thụ = chỉ số mới - chỉ số cũ.
Bảng giá bậc thang (minh họa, chưa gồm VAT) là list các bộ (số kWh của bậc, đơn giá đồng/kWh); bậc cuối có số kWh None (không giới hạn).
Các hàm tính toán viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

TIERS = [(50, 1893), (50, 1956), (100, 2271), (100, 2860), (100, 3197), (None, 3302)]
SAMPLE_CUSTOMERS = [
    ["PE001", "Nguyễn Văn Hòa", 1200, 1430],
    ["PE002", "Trần Thị Lan", 880, 920],
    ["PE003", "Lê Minh Tâm", 5040, 5440],
    ["PE004", "Đỗ Khánh Vy", 300, 300],
]


def make_customers():
    """Có sẵn. Trả về bản sao danh sách hộ mẫu."""
    return [c[:] for c in SAMPLE_CUSTOMERS]


def money(amount):
    """Có sẵn. 505350 -> "505.350đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def usage(customer):
    """Có sẵn. Số kWh tiêu thụ của một hộ."""
    return customer[3] - customer[2]


def bill(kwh, tiers):
    """Tiền điện (đồng) của kwh kWh theo bảng tiers. Đệ quy trên các bậc, không vòng lặp."""
    # Không dùng điện hoặc đã hết các bậc
    if kwh <= 0 or tiers == []:
        return 0

    # Lấy bậc hiện tại
    limit, price = tiers[0]

    # Bậc cuối không giới hạn
    if limit is None:
        return kwh * price

    # Số điện tính ở bậc hiện tại
    used = min(kwh, limit)
    amount = used * price

    # Tính phần điện còn lại ở các bậc tiếp theo
    return amount + bill(kwh - used, tiers[1:])


def breakdown(kwh, tiers, level=1):
    """List bộ (bậc, số kWh, tiền) cho các bậc có dùng điện, bậc 1 trước. Đệ quy, không vòng lặp."""
    # Không dùng điện hoặc đã hết các bậc
    if kwh <= 0 or tiers == []:
        return []

    # Lấy bậc hiện tại
    limit, price = tiers[0]

    # Bậc cuối không giới hạn
    if limit is None:
        return [(level, kwh, kwh * price)]

    # Tính số điện và tiền ở bậc hiện tại
    used = min(kwh, limit)
    amount = used * price

    # Ghép bậc hiện tại với kết quả các bậc tiếp theo
    return [(level, used, amount)] + breakdown(
        kwh - used, tiers[1:], level + 1
    )


def total_bill(customers, tiers):
    """Tổng tiền điện của mọi hộ. Đệ quy trên list hộ, không vòng lặp."""
    # Danh sách không còn hộ nào
    if customers == []:
        return 0

    # Tính tiền hộ đầu tiên
    customer_bill = bill(usage(customers[0]), tiers)

    # Cộng với tiền điện các hộ còn lại
    return customer_bill + total_bill(customers[1:], tiers)


def top_user(customers):
    """Hộ dùng nhiều kWh nhất; bằng nhau lấy hộ đứng trước; rỗng trả None. Đệ quy, không vòng lặp, không max()."""
    # Danh sách rỗng
    if customers == []:
        return None

    # Chỉ có một hộ
    if len(customers) == 1:
        return customers[0]

    # Tìm hộ dùng nhiều điện nhất trong phần còn lại
    best = top_user(customers[1:])

    # So sánh hộ đầu tiên với hộ dùng nhiều nhất ở phần còn lại
    if usage(customers[0]) >= usage(best):
        return customers[0]

    return best


def update_reading(customers, code, reading_text):
    """Ghi chỉ số mới cho hộ có mã code, trả về hộ đó. Lỗi (dữ liệu giữ nguyên): "Không có khách hàng <MÃ>",
    "Chỉ số phải là số nguyên không âm", "Chỉ số mới không được nhỏ hơn chỉ số cũ (<cũ>)"."""
    # Chuẩn hóa mã khách hàng
    code = code.strip().upper()

    # Tìm khách hàng
    customer = None
    for item in customers:
        if item[0] == code:
            customer = item
            break

    # Không tìm thấy khách hàng
    if customer is None:
        raise ValueError(f"Không có khách hàng {code}")

    # Kiểm tra chỉ số mới phải là số nguyên không âm
    reading_text = str(reading_text).strip()

    if not reading_text.isdigit():
        raise ValueError("Chỉ số phải là số nguyên không âm")

    new_reading = int(reading_text)

    # Chỉ số mới không được nhỏ hơn chỉ số cũ
    if new_reading < customer[2]:
        raise ValueError(
            f"Chỉ số mới không được nhỏ hơn chỉ số cũ ({customer[2]})"
        )

    # Cập nhật chỉ số mới
    customer[3] = new_reading

    return customer
