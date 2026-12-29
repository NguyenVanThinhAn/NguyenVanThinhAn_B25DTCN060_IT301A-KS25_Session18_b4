"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    # Ý tưởng: bỏ khoảng trắng, viết hoa, tách phần chữ cuối (A-F) và phần số hàng (1-40).
    # Độ phức tạp: thời gian O(1), bộ nhớ phụ O(1).
    cleaned = text.strip().upper()
    if len(cleaned) < 2:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row_text, letter = cleaned[:-1], cleaned[-1]
    if not row_text.isdigit() or letter not in "ABCDEF":
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    row = int(row_text)
    if row < 1 or row > 40:
        raise ValueError("Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F")
    return (row, letter)


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    # Ý tưởng: so sánh không phân biệt hoa thường với danh sách GROUPS cố định.
    # Độ phức tạp: thời gian O(1), bộ nhớ phụ O(1).
    target = name.strip().lower()
    for i in range(len(GROUPS)):
        if GROUPS[i].lower() == target:
            return i
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    # Ý tưởng: chuẩn hóa và kiểm tra mã vé (VJ + 4 số), nhóm, ghế và không trùng mã vé/ghế trước khi thêm vào danh sách.
    # Độ phức tạp: thời gian O(n), bộ nhớ phụ O(1).
    ticket_code = ticket.strip().upper()
    if len(ticket_code) != 6 or not ticket_code.startswith("VJ") or not ticket_code[2:].isdigit():
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    rank = group_rank(group)
    row, letter = parse_seat(seat)
    seat_code = f"{row}{letter}"

    for item in passengers:
        if item[0].upper() == ticket_code:
            raise ValueError(f"Hành khách đã check-in: {ticket_code}")
        if item[2].upper() == seat_code:
            raise ValueError(f"Ghế {seat_code} đã có người")

    passengers.append([ticket_code, GROUPS[rank], seat_code])
    return ticket_code


def passenger_key(passenger):
    """Khóa so sánh ba tiêu chí: (hạng nhóm tăng, -hàng để giảm dần, chữ ghế tăng)."""
    # Ý tưởng: đổi dấu số hàng để so sánh tuple một lượt mà vẫn xếp hàng lớn lên trước.
    # Độ phức tạp: thời gian O(1), bộ nhớ phụ O(1).
    rank = group_rank(passenger[1])
    row, letter = parse_seat(passenger[2])
    return (rank, -row, letter)


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    # Ý tưởng: chép sang list mới rồi chạy Insertion sort với khóa (group_rank, -row, letter).
    # Độ phức tạp: thời gian tốt nhất O(n), xấu nhất O(n^2); bộ nhớ phụ O(n) cho bản chép.
    result = [item[:] for item in passengers]
    for i in range(1, len(result)):
        current = result[i]
        current_key = passenger_key(current)
        j = i - 1
        while j >= 0 and passenger_key(result[j]) > current_key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = current
    return result


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    # Ý tưởng: kiểm tra k hợp lệ (1..n), lấy k khách đầu từ boarding_order rồi xóa khỏi passengers gốc theo mã vé.
    # Độ phức tạp: thời gian O(n^2) do xếp lại bằng Insertion sort, bộ nhớ phụ O(n).
    n = len(passengers)
    k_clean = k_text.strip()
    if not k_clean.isdigit():
        raise ValueError(f"Số khách phải từ 1 đến {n}")
    k = int(k_clean)
    if k < 1 or k > n:
        raise ValueError(f"Số khách phải từ 1 đến {n}")

    ordered = boarding_order(passengers)
    invited = [item[0] for item in ordered[:k]]
    invited_set = set(invited)
    passengers[:] = [item for item in passengers if item[0] not in invited_set]
    return invited
