"""Module xử lý giao diện hiển thị bảng biểu chấm công."""

from tabulate import tabulate


def display_records(attendance_book: list):
    """In danh sách chấm công thành một bảng đẹp mắt bằng thư viện ngoài tabulate."""
    # GUARD CLAUSE: Chặn trường hợp hệ thống chưa có dữ liệu chấm công
    if not attendance_book:
        print("\n[Thông báo]: Bảng chấm công hôm nay đang trống rỗng.")
        return

    # Chuẩn bị tiêu đề cột cho bảng
    headers = ["Mã NV", "Tên Nhân Viên", "Giờ Vào", "Giờ Ra"]
    table_data = []

    for record in attendance_book:
        # Xử lý luật hiển thị: Nếu Giờ Ra là None thì ghi là [Đang làm việc]
        clock_in, clock_out = record.get("times", (None, None))
        
        display_clock_out = "[Đang làm việc]"
        if clock_out is not None:
            display_clock_out = clock_out

        # Gom dữ liệu theo từng hàng để đưa vào bảng
        row = [
            record.get("id", "Unknown"),
            record.get("name", "Ẩn danh"),
            clock_in if clock_in else "--:--",
            display_clock_out
        ]
        table_data.append(row)

    print("\n--- BẢNG CHẤM CÔNG NGÀY ---")
    # Xuất bảng sử dụng style grid trực quan
    print(tabulate(table_data, headers=headers, tablefmt="grid"))
    print(f"Tổng số nhân sự đã ghi nhận: {len(attendance_book)}")