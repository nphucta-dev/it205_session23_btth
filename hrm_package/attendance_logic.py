"""Module phụ trách logic nghiệp vụ tiếp nhận chấm công Vào / Ra."""

import datetime


def is_valid_time_format(time_str: str) -> bool:
    """Hàm bổ trợ kiểm tra chuỗi nhập vào có đúng định dạng HH:MM hay không."""
    try:
        datetime.datetime.strptime(time_str, "%H:%M")
        return True
    except ValueError:
        return False


def clock_in(attendance_book: list):
    """Tiếp nhận nhân viên mới và ghi nhận giờ vào (Clock-in)."""
    print("\n--- TIẾP NHẬN CHẤM CÔNG VÀO (CLOCK-IN) ---")
    emp_id = input("Nhập mã nhân viên: ").strip().upper()
    
    # GUARD CLAUSE 1: Chặn để trống mã nhân viên
    if not emp_id:
        print("[Lỗi]: Mã nhân viên không được phép để trống!")
        return

    # GUARD CLAUSE 2: Kiểm tra trùng mã ID bằng vòng lặp không dùng else
    is_duplicate = False
    for record in attendance_book:
        if record.get("id") == emp_id:
            is_duplicate = True

    if is_duplicate:
        print(f"[Lỗi]: Mã nhân viên {emp_id} đã tồn tại trong hệ thống!")
        return

    emp_name = input("Nhập tên nhân viên: ").strip()
    # GUARD CLAUSE 3: Chặn để trống tên
    if not emp_name:
        print("[Lỗi]: Tên nhân viên không được để trống!")
        return

    time_in = input("Nhập giờ vào (HH:MM): ").strip()
    # GUARD CLAUSE 4: Kiểm tra định dạng thời gian vào
    if not is_valid_time_format(time_in):
        print("[Lỗi]: Định dạng thời gian không hợp lệ! Vui lòng nhập đúng dạng HH:MM (Ví dụ: 08:45).")
        return

    # Tạo mới dictionary và nạp vào mảng dữ liệu gốc
    new_record = {
        "id": emp_id,
        "name": emp_name,
        "times": (time_in, None)  # Giờ ra mặc định là None
    }
    attendance_book.append(new_record)
    print(f"🟢 Thành công: Đã ghi nhận {emp_name} ({emp_id}) chấm công vào lúc {time_in}!")


def clock_out(attendance_book: list):
    """Tìm kiếm nhân viên và ghi đè Tuple để ghi nhận giờ ra (Clock-out)."""
    print("\n--- TIẾP NHẬN CHẤM CÔNG RA (CLOCK-OUT) ---")
    emp_id = input("Nhập mã nhân viên muốn chấm công ra: ").strip().upper()

    # Tìm kiếm vị trí nhân viên trong danh sách
    target_record = None
    for record in attendance_book:
        if record.get("id") == emp_id:
            target_record = record

    # GUARD CLAUSE 1: Chặn nếu không tìm thấy mã nhân viên
    if target_record is None:
        print(f"[Lỗi]: Không tìm thấy nhân viên nào có mã {emp_id}!")
        return

    time_out = input("Nhập giờ ra (HH:MM): ").strip()
    # GUARD CLAUSE 2: Kiểm tra định dạng giờ ra
    if not is_valid_time_format(time_out):
        print("[Lỗi]: Định dạng thời gian ra không hợp lệ! Vui lòng nhập đúng dạng HH:MM.")
        return

    # XỬ LÝ TUPLE CỐT LÕI: Trích xuất giờ vào cũ
    time_in_old = target_record["times"][0]

    # Kiểm tra logic: Giờ ra không được nhỏ hơn giờ vào
    t_in = datetime.datetime.strptime(time_in_old, "%H:%M")
    t_out = datetime.datetime.strptime(time_out, "%H:%M")
    if t_out < t_in:
        print(f"[Lỗi]: Giờ ra ({time_out}) không được phép trước giờ vào ({time_in_old})!")
        return

    # TẠO TUPLE MỚI HOÀN TOÀN VÀ GHI ĐÈ LẠI VÀO KEY TIMES
    target_record["times"] = (time_in_old, time_out)
    print(f"🟢 Thành công: Đã ghi nhận {target_record['name']} ({emp_id}) chấm công ra lúc {time_out}!")