# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem suất chiếu | Cách xếp (chuỗi "1" hoặc "2") | Danh sách `mã \| giờ \| phim \| ghế` (0 ghế: `Hết vé`), dòng `(xếp xong sau k lượt)` | Chọn khác 1, 2: `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.` Cùng khóa: xếp theo mã (S1 trước S5). Lịch đã xếp: 1 lượt; lệch một cặp kề: 2 lượt. Lịch gốc không đổi |
| 2. Thêm suất | Mã, tên phim, giờ, số ghế (đều là chuỗi) | `Đã thêm suất S6` | `Lỗi: Mã suất trống hoặc đã có: <mã>`; `Lỗi: Tên phim không được để trống`; `Lỗi: Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59` (07:59, 24:00, 9:15, 09:60, 09-15, chữ); `Lỗi: Số ghế phải là số nguyên từ 0 đến 200` |
| 3. Đặt vé | Mã suất, số vé (chuỗi) | `Đặt vé thành công. Còn k ghế` | `Lỗi: Không có suất <mã>`; `Lỗi: Số vé phải từ 1 đến 10` (0, 11, chữ); `Lỗi: Suất <mã> chỉ còn k ghế`. Khi lỗi, số ghế không đổi |
| 4. Thoát | Không | `Tạm biệt!` | Chọn menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình (cả menu phụ)

```
shows = make_shows()
LẶP:
    in menu chính, đọc choice
    THỬ:
        "1": in menu phụ, đọc cách xếp
             "1" -> mode = "gio"; "2" -> mode = "ghe"; khác -> báo lỗi, về menu chính
             rows, k = sort_shows(shows, mode); in rows và k
        "2": đọc mã, tên, giờ, ghế; add_show; in thông báo
        "3": đọc mã, số vé; book; in số ghế còn
        "4": in Tạm biệt, dừng lặp
        khác: báo lựa chọn không hợp lệ
    NẾU ValueError: in "Lỗi: <thông báo>"
```

## 3. Hàm so sánh cho hai cách xếp

`comes_before(a, b, mode)` trả True nếu a phải đứng trước b.

- Theo giờ: nếu giờ khác nhau thì `a.giờ < b.giờ`, nếu bằng nhau thì `a.mã < b.mã`. Chuỗi HH:MM luôn đủ 5 ký tự nên so sánh chuỗi đúng thứ tự thời gian.
- Theo ghế: nếu số ghế khác nhau thì `a.ghế > b.ghế`, nếu bằng nhau thì `a.mã < b.mã`.

Mã được so sánh theo chuỗi, nên S10 đứng trước S2.

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

1. Chép list gốc sang `result`, `passes = 0`.
2. Với mỗi lượt i (tối đa n - 1 lượt): tăng `passes`, đặt `swapped = False`.
3. Duyệt j từ 0 đến n - 2 - i: nếu `result[j+1]` phải đứng trước `result[j]` thì đổi chỗ, `swapped = True`.
4. Hết lượt, nếu `swapped` vẫn False thì dừng.
5. Trả `result`, `passes`.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[result = bản chép, i = 0, passes = 0]
    B --> C{i < n - 1?}
    C -- Sai --> Z([Trả result, passes])
    C -- Đúng --> D[passes += 1, swapped = False, j = 0]
    D --> E{j < n - 1 - i?}
    E -- Đúng --> F{result j+1 đứng trước result j?}
    F -- Đúng --> G[Đổi chỗ, swapped = True]
    F -- Sai --> H[j += 1]
    G --> H
    H --> E
    E -- Sai --> I{swapped?}
    I -- Sai --> Z
    I -- Đúng --> J[i += 1]
    J --> C
```

Chạy tay, xếp theo giờ. Ban đầu: S1(19:30), S2(09:15), S3(14:00), S4(10:45), S5(21:50).

| Lượt | Các cặp đổi chỗ | List sau lượt | swapped |
|---|---|---|---|
| 1 | (S1,S2), (S1,S3), (S1,S4) | S2, S3, S4, S1, S5 | True |
| 2 | (S3,S4) | S2, S4, S3, S1, S5 | True |
| 3 | không có | S2, S4, S3, S1, S5 | False, dừng |

Lượt 3 không đổi chỗ nhưng vẫn phải chạy: sau lượt 2 cờ là True nên chương trình chưa biết list đã đúng. Chỉ khi đi hết một lượt mà không có cặp nào sai mới kết luận được là đã xếp xong.