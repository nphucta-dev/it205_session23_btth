"""Module xử lý các thuật toán so sánh thời gian và đánh giá vi phạm luật Flex-time."""

import datetime


def evaluate_flex_time(attendance_book: list):
    """Duyệt danh sách và đối chiếu giờ giấc theo luật ca làm việc linh hoạt.
    
    Áp dụng Guard Clauses triệt tiêu hoàn toàn else/elif lồng nhau.
    """
    print("\n================ ĐÁNH GIÁ VI PHẠM SỰ KIỆN CHẤM CÔNG ================")
    
    # GUARD CLAUSE: Chặn đánh giá nếu chưa có ai chấm công
    if not attendance_book:
        print("Chưa có dữ liệu nhân sự để tiến hành thực hiện đánh giá.")
        print("====================================================================")
        return

    # Khởi tạo mốc giới hạn 10:00 chuẩn bằng đối tượng datetime
    limit_time = datetime.datetime.strptime("10:00", "%H:%M")

    for record in attendance_book:
        emp_id = record.get("id", "Unknown")
        emp_name = record.get("name", "Ẩn danh")
        clock_in, clock_out = record.get("times", (None, None))

        print(f"[{emp_id}] {emp_name}: ", end="")

        # Trường hợp 1: Chưa chấm công ra
        if clock_out is None:
            print("🟠 Đang làm việc (Chưa đủ dữ liệu chấm công ra để đánh giá).")
            continue

        # Ép chuỗi thời gian sang đối tượng datetime để so sánh khoa học
        t_in = datetime.datetime.strptime(clock_in, "%H:%M")
        t_out = datetime.datetime.strptime(clock_out, "%H:%M")

        # Trường hợp 2: Vi phạm đi muộn quá 90 phút (Vào muộn sau 10:00)
        if t_in > limit_time:
            print(f"🔴 Vi phạm: Đến muộn quá 90 phút (Giờ vào thực tế: {clock_in}).")
            continue

        # Tính toán tổng số giây làm việc thực tế
        work_duration_seconds = (t_out - t_in).total_seconds()
        # Đổi ra số tiếng (9 tiếng tính ra giây = 9 * 3600 = 32400 giây)
        required_seconds = 9 * 3600

        # Trường hợp 3: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ theo luật Flex
        if work_duration_seconds < required_seconds:
            print(f"🔴 Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ (Thời gian làm: {work_duration_seconds / 3600:.1f} tiếng).")
            continue

        # Trường hợp 4: Hợp lệ hoàn toàn khi vượt qua tất cả các chốt chặn lỗi phía trên
        print("🟢 Hợp lệ: Hoàn thành tốt ca làm việc linh hoạt.")

    print("====================================================================")