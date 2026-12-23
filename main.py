"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema. Chạy: python main.py"""
from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def view_shows(shows):
    """Menu phụ: chọn cách xếp rồi in lịch."""
    print("1. Theo giờ chiếu")
    print("2. Theo ghế trống")
    match input("Xếp theo (1-2): ").strip():
        case "1":
            mode = "gio"
        case "2":
            mode = "ghe"
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
            return
    rows, passes = sort_shows(shows, mode)
    for code, film, time_text, seats in rows:
        status = "Hết vé" if seats == 0 else f"{seats} ghế trống"
        print(f"{code} | {time_text} | {film} | {status}")
    print(f"(xếp xong sau {passes} lượt)")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống); lỗi in "Lỗi: <thông báo>"."""
    shows = make_shows()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        try:
            match choice:
                case "1":
                    view_shows(shows)
                case "2":
                    code = input("Mã suất: ")
                    film = input("Tên phim: ")
                    time_text = input("Giờ chiếu (HH:MM): ")
                    seats_text = input("Số ghế trống: ")
                    code = add_show(shows, code, film, time_text, seats_text)
                    print(f"Đã thêm suất {code}")
                case "3":
                    code = input("Mã suất: ")
                    qty_text = input("Số vé: ")
                    left = book(shows, code, qty_text)
                    print(f"Đặt vé thành công. Còn {left} ghế")
                case "4":
                    print("Tạm biệt!")
                    break
                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()