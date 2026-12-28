# PHÂN TÍCH LỖI - TÌM KIẾM NHỊ PHÂN (`gom_tuyen.py`)

Danh sách tuyến mẫu: `routes = ["BT-02", "Q1-01", "Q1-07", "Q3-02", "TD-05", "TD-11"]` (chỉ số từ `0` đến `5`).

---

### 1. Chạy tay `find_route(routes, "TD-11")` (mã lỗi hiện tại, giới hạn 5 vòng)

| Vòng | `lo` | `hi` | `mid = (lo + hi) // 2` | `routes[mid]` | So sánh & Quyết định | Độ dài đoạn (`hi - lo + 1`) |
| :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| 1 | 0 | 5 | 2 | `"Q1-07"` | `"Q1-07" < "TD-11"` → `lo = mid = 2` | 6 → 4 |
| 2 | 2 | 5 | 3 | `"Q3-02"` | `"Q3-02" < "TD-11"` → `lo = mid = 3` | 4 → 3 |
| 3 | 3 | 5 | 4 | `"TD-05"` | `"TD-05" < "TD-11"` → `lo = mid = 4` | 3 → 2 |
| 4 | 4 | 5 | 4 | `"TD-05"` | `"TD-05" < "TD-11"` → `lo = mid = 4` | 2 → 2 (**không đổi**) |
| 5 | 4 | 5 | 4 | `"TD-05"` | `"TD-05" < "TD-11"` → `lo = mid = 4` | 2 → 2 (**treo vô hạn**) |

---

### 2. Câu hỏi soát lỗi nào trả lời "không"? Từ vòng nào? Dòng lệnh nào gây ra?

- **Câu hỏi soát lỗi trả lời "không":** Câu hỏi 3 — *"Đoạn có ngắn đi ít nhất một phần tử sau mỗi vòng không?"*
- **Bắt đầu từ vòng nào:** Từ **vòng 4** (khi đoạn còn 2 phần tử `lo = 4, hi = 5`, `mid = (4 + 5) // 2 = 4 == lo`). Độ dài đoạn giữ nguyên là `2`.
- **Dòng lệnh gây ra:** Dòng `lo = mid` (trong nhánh `elif routes[mid] < route:`). Đáng lẽ phải loại bỏ `mid` đã xét bằng `lo = mid + 1`.

---

### 3. Chỉ sửa `lo = mid + 1`, chạy tay `find_route(routes, "AA-00")`

Giả sử đã sửa dòng `lo = mid` thành `lo = mid + 1`, nhưng **vẫn giữ nguyên** `hi = mid`.

| Vòng | `lo` | `hi` | `mid = (lo + hi) // 2` | `routes[mid]` | So sánh & Quyết định | Độ dài đoạn (`hi - lo + 1`) |
| :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| 1 | 0 | 5 | 2 | `"Q1-07"` | `"Q1-07" > "AA-00"` → `hi = mid = 2` | 6 → 3 |
| 2 | 0 | 2 | 1 | `"Q1-01"` | `"Q1-01" > "AA-00"` → `hi = mid = 1` | 3 → 2 |
| 3 | 0 | 1 | 0 | `"BT-02"` | `"BT-02" > "AA-00"` → `hi = mid = 0` | 2 → 1 |
| 4 | 0 | 0 | 0 | `"BT-02"` | `"BT-02" > "AA-00"` → `hi = mid = 0` | 1 → 1 (**không đổi**) |
| 5 | 0 | 0 | 0 | `"BT-02"` | `"BT-02" > "AA-00"` → `hi = mid = 0` | 1 → 1 (**treo vô hạn**) |

- **Hàm có dừng không?** **Không**, hàm bị lặp vô hạn ở `lo = 0, hi = 0, mid = 0`.
- **Dòng lỗi thứ hai:** Dòng `hi = mid` (trong nhánh `else:`). Đáng lẽ phải sửa thành `hi = mid - 1` để thu hẹp đoạn.

---

### 4. Vì sao tra `Q1-07`, `BT-02` và `Q1-01` không bị treo dù mã chứa cả hai lỗi?

Vì cả ba mã tuyến này đều **tìm thấy (`routes[mid] == route`) và trả về `mid`** trước khi đoạn bị thu hẹp xuống mức làm kẹt `lo` hoặc `hi`:
- **`"Q1-07"` (index 2):** Trúng ngay ở **vòng 1** (`lo = 0, hi = 5, mid = 2`).
- **`"BT-02"` (index 0):** Vòng 1 (`mid = 2` → `hi = 2`), vòng 2 (`mid = 1` → `hi = 1`), vòng 3 (`lo = 0, hi = 1, mid = 0`) → trúng ngay khi đoạn còn 2 phần tử, chưa kịp rơi vào trạng thái `lo = hi = 0`.
- **`"Q1-01"` (index 1):** Vòng 1 (`mid = 2` → `hi = 2`), vòng 2 (`lo = 0, hi = 2, mid = 1`) → trúng ngay.

---

### 5. Chứng minh bằng lời: sau khi sửa, hàm luôn dừng

Sau khi sửa thành `lo = mid + 1` và `hi = mid - 1`:
- Tại mỗi vòng lặp, ta luôn có `lo <= mid <= hi`.
- Nếu `routes[mid] != route`:
  - Trường hợp 1 (`routes[mid] < route`): `lo` mới được gán bằng `mid + 1`. Vì `mid >= lo`, nên `lo_mới = mid + 1 >= lo + 1 > lo`. Do đó độ dài đoạn mới `hi - lo_mới + 1 <= hi - lo` (giảm ít nhất 1 phần tử).
  - Trường hợp 2 (`routes[mid] > route`): `hi` mới được gán bằng `mid - 1`. Vì `mid <= hi`, nên `hi_mới = mid - 1 <= hi - 1 < hi`. Do đó độ dài đoạn mới `hi_mới - lo + 1 <= hi - lo` (giảm ít nhất 1 phần tử).
- Vì độ dài đoạn `hi - lo + 1` là một số nguyên dương giảm chặt ít nhất 1 đơn vị sau mỗi vòng chưa tìm thấy, sau một số hữu hạn bước chắc chắn sẽ xảy ra `lo > hi` và vòng lặp `while` phải dừng (trả về `None` nếu không tìm thấy).

---

### 6. Với list 500 tuyến, sau khi sửa hàm cần nhiều nhất bao nhiêu vòng?

- **Số vòng tối đa:** **9 vòng**.
- **Giải thích:** Mỗi vòng lặp chưa tìm thấy, tìm kiếm nhị phân loại bỏ ít nhất một nửa số phần tử của đoạn đang xét (kích thước tối đa sau $k$ vòng là $\lfloor 500 / 2^k \rfloor$).
  - Ta có $2^8 = 256 < 500 < 512 = 2^9$.
  - Theo công thức $\lfloor \log_2(n) \rfloor + 1 = \lfloor \log_2(500) \rfloor + 1 = 8 + 1 = 9$ vòng.
  - Sau tối đa 9 vòng, đoạn chắc chắn rỗng hoặc đã xác định được vị trí tuyến.

---

### 7. Độ phức tạp thời gian và bộ nhớ phụ của `find_route`

- **Độ phức tạp thời gian:**
  - Trường hợp xấu nhất / trung bình: $O(\log n)$ (mỗi bước chia đôi không gian tìm kiếm).
  - Trường hợp tốt nhất: $O(1)$ (mã cần tìm nằm ngay ở `mid` đầu tiên).
- **Độ phức tạp bộ nhớ phụ:** $O(1)$ (chỉ dùng ba biến nguyên `lo`, `hi`, `mid`, không tạo mảng phụ hay đệ quy).

---

### 8. Sáu bộ dữ liệu thử và kết quả chạy thực tế

| STT | Kịch bản kiểm thử | Dữ liệu đầu vào (`routes`, `route`) | Kết quả mong đợi | Kết quả thực tế | Đánh giá |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | List rỗng | `([], "Q1-07")` | `None` | `None` | Đạt |
| 2 | Một tuyến (nhỏ hơn & lớn hơn) | `(["Q1-07"], "AA-00")` / `(["Q1-07"], "ZZ-99")` | `None` / `None` | `None` / `None` | Đạt |
| 3 | Hai tuyến (tìm từng tuyến) | `(["BT-02", "TD-11"], "BT-02")` / `("TD-11")` | `0` / `1` | `0` / `1` | Đạt |
| 4 | Tuyến đầu | `(["BT-02", "Q1-01", "Q1-07", "Q3-02", "TD-05", "TD-11"], "BT-02")` | `0` | `0` | Đạt |
| 5 | Tuyến cuối | `(["BT-02", "Q1-01", "Q1-07", "Q3-02", "TD-05", "TD-11"], "TD-11")` | `5` | `5` | Đạt |
| 6 | Mã không có | `(["BT-02", "Q1-01", "Q1-07", "Q3-02", "TD-05", "TD-11"], "Q2-04")` | `None` | `None` | Đạt |
