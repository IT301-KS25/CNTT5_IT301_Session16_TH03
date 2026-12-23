"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def is_number(text):
    """True nếu text chỉ gồm các chữ số 0-9."""
    return text != "" and all(c in "0123456789" for c in text)


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    text = text.strip()
    if (len(text) != 5 or text[2] != ":" or not is_number(text[:2] + text[3:])
            or not "08:00" <= text <= "23:59" or text[3:] > "59"):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    return text


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    code = code.strip().upper()
    for show in shows:
        if show[0].upper() == code:
            return show
    raise ValueError(f"Không có suất {code}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    code = code.strip().upper()
    film = film.strip()
    seats_text = seats_text.strip()
    if code == "" or any(show[0].upper() == code for show in shows):
        raise ValueError(f"Mã suất trống hoặc đã có: {code}")
    if film == "":
        raise ValueError("Tên phim không được để trống")
    time_text = check_time(time_text)
    if not is_number(seats_text) or int(seats_text) > 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    shows.append([code, film, time_text, int(seats_text)])
    return code


def comes_before(a, b, mode):
    """True nếu suất a phải đứng trước suất b."""
    if mode == "gio":
        if a[2] != b[2]:
            return a[2] < b[2]
    elif a[3] != b[3]:
        return a[3] > b[3]
    return a[0] < b[0]


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    result = shows[:]
    passes = 0
    for i in range(len(result) - 1):
        passes += 1
        swapped = False
        for j in range(len(result) - 1 - i):
            if comes_before(result[j + 1], result[j], mode):
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result, passes


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    show = find_show(shows, code)
    qty_text = qty_text.strip()
    if not is_number(qty_text) or not 1 <= int(qty_text) <= 10:
        raise ValueError("Số vé phải từ 1 đến 10")
    qty = int(qty_text)
    if qty > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")
    show[3] -= qty
    return show[3]