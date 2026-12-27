# Phân tích và thiết kế: bộ lọc sắp xếp Tiki

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem sản phẩm** | Chọn `1` (`str`) | In toàn bộ danh sách sản phẩm theo đúng thứ tự đăng bán ban đầu (đánh số từ `1`, dạng `1. TK01 \| Tai nghe Sony \| 890k \| 4.8 sao \| 1200 đã bán`). | **Bẫy 4:** Sau khi chạy chức năng 2 (sắp xếp), chọn lại chức năng 1 vẫn giữ nguyên thứ tự đăng bán vì `sort_products` trả về list mới, không sửa `products`. |
| **2. Sắp xếp theo tiêu chí** | Chọn `2` (`str`), sau đó nhập chuỗi tiêu chí cách nhau bằng dấu phẩy (`str`), ví dụ `"Giá tăng, đánh giá giảm"` | Chuẩn hóa (bỏ khoảng trắng thừa, gộp khoảng trắng giữa từ, chuyển chữ thường, bỏ phần rỗng); in `Sắp xếp theo: <tc1> > <tc2> ...` rồi in danh sách đã sắp xếp theo đúng thứ tự ưu tiên. | **Bẫy 1:** Xếp từ tiêu chí phụ nhất tới tiêu chí chính nên `"giá tăng, đánh giá giảm"` cho `TK03, TK06, TK02, TK04, TK01, TK05`.<br>**Bẫy 2:** Bằng nhau ở mọi tiêu chí (`TK03`, `TK06`) giữ nguyên thứ tự đăng bán.<br>**Bẫy 3:** Theo thứ tự xuất hiện trong chuỗi:<br>- Ngoài `ALLOWED`: `Lỗi: Tiêu chí không hợp lệ: <tc>`<br>- Trùng lặp: `Lỗi: Tiêu chí bị lặp: <tc>`<br>- Hai chiều cùng một trường: `Lỗi: Tiêu chí mâu thuẫn: <tc>`<br>- Chuỗi rỗng hoặc chỉ có dấu phẩy/khoảng trắng: `Lỗi: Cần ít nhất một tiêu chí`<br>**Bẫy 5:** 20.000 sản phẩm, 3 tiêu chí chạy xong dưới 2 giây, chỉ dùng `sorted()`, không dùng `list.sort()`. |
| **3. Đăng bán sản phẩm** | Chọn `3` (`str`), nhập `name` (`str`), `price_text` (`str`), `rating_text` (`str`), `sold_text` (`str`) | Thêm `[mã, tên, giá, đánh giá, đã bán]` vào cuối `products` với mã tự sinh `TK07`, `TK08`, ...; in `Đã đăng bán <mã>`. | - Tên rỗng/chỉ khoảng trắng: `Lỗi: Tên sản phẩm không được để trống`<br>- Giá không phải số nguyên trong `[1, 100000]`: `Lỗi: Giá phải là số nguyên từ 1 đến 100000 (nghìn đồng)`<br>- Đánh giá sai dạng `X.Y` hoặc ngoài `[1.0, 5.0]`: `Lỗi: Đánh giá phải có dạng X.Y từ 1.0 đến 5.0`<br>- Số đã bán không phải số nguyên `>= 0`: `Lỗi: Số đã bán phải là số nguyên không âm` |
| **4. Thoát** | Chọn `4` (`str`) | In `Tạm biệt!` và kết thúc vòng lặp chương trình. | Không áp dụng. |
| **Menu sai** | Chuỗi khác `1`, `2`, `3`, `4` (`str`) | Không có (quay lại menu). | In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` và hiển thị lại menu chính. |

## 2. Luồng chương trình

### Vòng lặp chính (`main.py`)

```text
Khởi tạo products = make_products()
Lặp vô hạn:
    Hiển thị menu chính (show_menu)
    Đọc choice = input("Chọn chức năng (1-4): ").strip()
    Nếu choice == "1":
        In danh sách gốc bằng show_rows(products)
    Ngược lại nếu choice == "2":
        In danh sách tiêu chí hợp lệ (ALLOWED)
        Đọc raw_criteria
        Thử:
            criteria = parse_criteria(raw_criteria)
            In "Sắp xếp theo: " + nối criteria bằng " > "
            result = sort_products(products, criteria)
            In danh sách result bằng show_rows(result)
        Nếu có ValueError error:
            In "Lỗi: " + error
    Ngược lại nếu choice == "3":
        Đọc name, price_text, rating_text, sold_text
        Thử:
            code = add_product(products, name, price_text, rating_text, sold_text)
            In "Đã đăng bán " + code
        Nếu có ValueError error:
            In "Lỗi: " + error
    Ngược lại nếu choice == "4":
        In "Tạm biệt!"
        Thoát vòng lặp
    Ngược lại:
        In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
```

### Tóm tắt các hàm nghiệp vụ (`bo_loc.py`)

- `parse_criteria(text)`: Tách theo `,`, chuẩn hóa từng phần (`" ".join(part.split()).lower()`), bỏ phần rỗng; kiểm tra lần lượt không hợp lệ, lặp, mâu thuẫn; cuối cùng kiểm tra rỗng. Trả list tiêu chí theo thứ tự ưu tiên (đầu list là tiêu chí chính).
- `sort_products(products, criteria)`: Tạo bản sao `result = list(products)` để không sửa danh sách gốc; duyệt ngược `reversed(criteria)` và gọi `sorted()` với `key=lambda product: product[col_index]` và `reverse=(direction == "giảm")`.
- `add_product(products, name, price_text, rating_text, sold_text)`: Kiểm tra lần lượt tên, giá, đánh giá, số đã bán; sinh mã kế tiếp `TK{max_num + 1:02d}`; thêm vào cuối `products` và trả mã.

## 3. Xếp nhiều lượt và tính ổn định: chạy tay

### Vì sao phải xếp từ tiêu chí phụ nhất tới tiêu chí chính?

Hàm `sorted()` của Python sử dụng thuật toán **Timsort**, là thuật toán **ổn định (stable sort)**: khi hai phần tử có cùng khóa ở lượt hiện tại, chúng giữ nguyên thứ tự tương đối từ trước lượt đó (kể cả khi `reverse=True`).

- Nếu xếp **tiêu chí chính trước, tiêu chí phụ sau**, lượt sau (phụ) sẽ phá vỡ thứ tự đã tạo ở lượt trước (chính); kết quả cuối chỉ đảm bảo đúng theo tiêu chí phụ.
- Nếu xếp **tiêu chí phụ nhất trước, tiêu chí chính sau**, ở lượt cuối (tiêu chí chính), toàn bộ các nhóm có khóa chính khác nhau được sắp đúng vị trí; các phần tử **cùng khóa chính** vẫn giữ nguyên thứ tự đã được sắp theo tiêu chí phụ từ lượt trước. Những phần tử bằng nhau ở **mọi tiêu chí** tiếp tục giữ nguyên thứ tự đăng bán ban đầu.

### Chạy tay `"giá tăng, đánh giá giảm"` trên 6 sản phẩm

Thứ tự lượt xếp:
1. Lượt 1 (tiêu chí phụ): `đánh giá giảm` (cột `3`, `reverse=True`)
2. Lượt 2 (tiêu chí chính): `giá tăng` (cột `2`, `reverse=False`)

**Ban đầu (`make_products()` — thứ tự đăng bán):**

1. `TK01` | Tai nghe Sony | 890k | 4.8 sao | 1200
2. `TK02` | Sạc dự phòng Anker | 590k | 4.8 sao | 3500
3. `TK03` | Bình giữ nhiệt Lock&Lock | 350k | 4.6 sao | 3500
4. `TK04` | Chuột Logitech | 590k | 4.7 sao | 2100
5. `TK05` | Bàn phím Akko | 1290k | 4.8 sao | 900
6. `TK06` | Đèn bàn Xiaomi | 350k | 4.6 sao | 1500

**Sau lượt 1 — `đánh giá giảm` (giữ thứ tự đăng bán khi cùng đánh giá):**

1. `TK01` | 890k | **4.8** *(trước TK02, TK05 theo đăng bán)*
2. `TK02` | 590k | **4.8**
3. `TK05` | 1290k | **4.8**
4. `TK04` | 590k | **4.7**
5. `TK03` | 350k | **4.6** *(trước TK06 theo đăng bán)*
6. `TK06` | 350k | **4.6**

**Sau lượt 2 — `giá tăng` (giữ thứ tự sau lượt 1 khi cùng giá):**

1. `TK03` | **350k** | 4.6 *(TK03, TK06 bằng cả giá lẫn đánh giá → giữ thứ tự đăng bán)*
2. `TK06` | **350k** | 4.6
3. `TK02` | **590k** | 4.8 *(cùng giá 590k, TK02 đứng trước TK04 nhờ lượt 1)*
4. `TK04` | **590k** | 4.7
5. `TK01` | **890k** | 4.8
6. `TK05` | **1290k** | 4.8

Kết quả mã sản phẩm: `TK03, TK06, TK02, TK04, TK01, TK05` (khớp yêu cầu).

## 4. So với khóa tuple; Big-O

### Khi nào viết được khóa tuple?

Một lần gọi `sorted(products, key=lambda p: (...))` với khóa tuple phù hợp khi:
- Tổ hợp tiêu chí và chiều sắp xếp là **cố định** hoặc biết trước số lượng ít.
- Các trường xếp giảm là **kiểu số** (có thể đảo dấu `-p[i]`), hoặc chuỗi đã được bọc trong lớp so sánh ngược.

### Vì sao bộ lọc này chọn xếp nhiều lượt bằng `sorted`?

- Người dùng có thể ghép **tùy ý nhiều tiêu chí theo mọi thứ tự** (với 5 tiêu chí hợp lệ, số hoán vị hợp lệ rất lớn), không thể viết tay từng hàm `key` tuple cho từng tổ hợp.
- Xếp nhiều lượt cho phép dùng trực tiếp cờ `reverse=True/False` của `sorted()` cho từng trường một cách tự nhiên, không cần mẹo đảo dấu hay viết lớp wrapper cho trường chuỗi nếu sau này mở rộng thêm `tên giảm`.
- Tận dụng trực tiếp tính ổn định của Timsort, mã ngắn gọn, dễ kiểm chứng và dễ mở rộng khi thêm trường mới vào `FIELDS`/`ALLOWED`.

### Độ phức tạp Big-O ($n$ sản phẩm, $c$ tiêu chí)

| Cách làm | Thời gian (Time) | Bộ nhớ phụ (Space) |
|---|---|---|
| **Xếp nhiều lượt bằng `sorted`** | $O(c \cdot n \log n)$ (gồm $c$ lượt Timsort, mỗi lượt $O(n \log n)$). Trên thực tế `sorted` cài bằng C nên 20.000 sản phẩm × 3 tiêu chí chạy rất nhanh (vài chục ms). | $O(n)$ (mỗi lượt tạo list mới gồm $n$ tham chiếu). |
| **Một lần `sorted` với khóa tuple** | Xây dựng khóa tốn $O(c \cdot n)$; sắp xếp tốn $O(n \log n)$ lần so sánh, mỗi lần so sánh tối đa $O(c)$ khi nhiều phần tử bằng nhau → trường hợp xấu nhất vẫn là $O(c \cdot n \log n)$ (thực tế thường nhanh hơn khi các phần tử sớm khác nhau ở tiêu chí chính). | $O(c \cdot n)$ để lưu các tuple khóa độ dài $c$ cho $n$ phần tử (cộng $O(n)$ list kết quả). |

## 5. Lưu đồ đọc chuỗi tiêu chí (`parse_criteria`)

```mermaid
flowchart TD
    A(["Bắt đầu: nhận text"]) --> B["Khởi tạo criteria = [], seen_criteria = set(), seen_fields = set()"]
    B --> C["Tách parts = text.split(',')"]
    C --> D{"Còn raw_part?"}
    D -- "Có" --> E["Chuẩn hóa: criterion = ' '.join(raw_part.split()).lower()"]
    E --> F{"criterion rỗng?"}
    F -- "Có" --> D
    F -- "Không" --> G{"criterion trong ALLOWED?"}
    G -- "Không" --> E1["Báo ValueError: 'Tiêu chí không hợp lệ: ' + criterion"]
    G -- "Có" --> H{"criterion trong seen_criteria?"}
    H -- "Có" --> E2["Báo ValueError: 'Tiêu chí bị lặp: ' + criterion"]
    H -- "Không" --> I["Tách field_name = criterion.rsplit(' ', 1)[0]"]
    I --> J{"field_name trong seen_fields?"}
    J -- "Có" --> E3["Báo ValueError: 'Tiêu chí mâu thuẫn: ' + criterion"]
    J -- "Không" --> K["Thêm criterion vào criteria & seen_criteria; thêm field_name vào seen_fields"]
    K --> D
    D -- "Hết" --> L{"criteria rỗng?"}
    L -- "Có" --> E4["Báo ValueError: 'Cần ít nhất một tiêu chí'"]
    L -- "Không" --> M(["Trả về criteria"])
```
