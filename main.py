"""File thực thi chính điều hành Hệ thống Chấm công Linh hoạt Rikkei hrm."""

# MOCK DATA KHỞI TẠO BAN ĐẦU THEO ĐÚNG YÊU CẦU ĐỀ BÀI
from hrm_package.time_calc import evaluate_flex_time as evaluate_shifts
from hrm_package.attendance_logic import clock_out as register_clock_out
from hrm_package.attendance_logic import clock_in as register_clock_in
from hrm_package.ui_display import display_records as show_table
attendance_book = [
    {"id": "NV01", "name": "Nguyễn Văn A", "times": ("08:30", "17:30")},
    {"id": "NV02", "name": "Trần Thị B", "times": ("09:30", None)},
    {"id": "NV03", "name": "Lê Văn C", "times": ("10:15", "19:15")}
]

# ADVANCED IMPORT: Sử dụng cú pháp đổi tên (alias) theo đúng quy định nộp bài


def main():
    """Vòng lặp hiển thị Menu Terminal điều phối chức năng."""
    while True:
        print("\n=== HỆ THỐNG CHẤM CÔNG RIKKEI (FLEX-TIME) ===")
        print("1. Xem bảng chấm công ngày")
        print("2. Chấm công Vào (Clock-in)")
        print("3. Chấm công Ra (Clock-out)")
        print("4. Đánh giá vi phạm")
        print("5. Thoát chương trình")
        print("=============================================")

        choice_str = input("Chọn chức năng (1-5): ").strip()

        # --- GUARD CLAUSE 1: Chặn trường hợp bấm Enter để trống ---
        if not choice_str:
            print("[Lỗi]: Vui lòng chọn một số chức năng từ 1 đến 5!")
            continue

        # --- KHỐI TRY-EXCEPT THU HẸP TỐI ĐA ĐỂ BẪY LỖI NHẬP CHỮ ---
        try:
            user_choice = int(choice_str)
            is_valid_format = True
        except ValueError:
            is_valid_format = False

        # --- GUARD CLAUSE 2: Chặn ký tự lạ ---
        if not is_valid_format:
            print("[Lỗi]: Định dạng sai! Vui lòng chỉ nhập số nguyên từ 1 đến 5.")
            continue

        # --- ĐIỀU HƯỚNG CHỨC NĂNG BẰNG MATCH-CASE ---
        match user_choice:
            case 1:
                show_table(attendance_book)

            case 2:
                register_clock_in(attendance_book)

            case 3:
                register_clock_out(attendance_book)

            case 4:
                evaluate_shifts(attendance_book)

            case 5:
                print("\nCảm ơn bạn đã sử dụng hệ thống Flex-Time Attendance. Tạm biệt!")
                break

            case _:
                # Tấm lưới bảo vệ tóm gọn các số nguyên nằm ngoài vùng 1-5
                print(
                    "[Lỗi]: Lựa chọn không hợp lệ! Vui lòng nhập số trong khoảng từ 1 đến 5.")


if __name__ == "__main__":
    main()
