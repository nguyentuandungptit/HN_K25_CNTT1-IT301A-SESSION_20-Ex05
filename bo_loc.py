"""Bộ lọc "Sắp xếp theo" nhiều tiêu chí trên trang tìm kiếm của Tiki: xếp nhiều lượt nhờ tính ổn định của sorted."""

FIELDS = {"giá": 2, "đánh giá": 3, "đã bán": 4, "tên": 1}
ALLOWED = ("giá tăng", "giá giảm", "đánh giá giảm", "đã bán giảm", "tên tăng")


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng), đánh giá, đã bán] theo thứ tự đăng bán."""
    return [["TK01", "Tai nghe Sony", 890, 4.8, 1200], ["TK02", "Sạc dự phòng Anker", 590, 4.8, 3500],
            ["TK03", "Bình giữ nhiệt Lock&Lock", 350, 4.6, 3500], ["TK04", "Chuột Logitech", 590, 4.7, 2100],
            ["TK05", "Bàn phím Akko", 1290, 4.8, 900], ["TK06", "Đèn bàn Xiaomi", 350, 4.6, 1500]]


def parse_criteria(text):
    """Tách chuỗi tiêu chí cách nhau bằng dấu phẩy (bỏ khoảng trắng, không phân biệt hoa thường, bỏ phần rỗng).

    Trả list tiêu chí theo thứ tự ưu tiên (đầu list là tiêu chí chính). Kiểm tra theo thứ tự xuất hiện:
    tiêu chí ngoài ALLOWED, tiêu chí lặp, hai chiều của cùng một trường (mâu thuẫn); cuối cùng list rỗng.
    """
    criteria = []
    seen_criteria = set()
    seen_fields = set()

    for raw_part in text.split(","):
        # Gộp khoảng trắng thừa và chuyển về chữ thường để chuẩn hóa so sánh
        criterion = " ".join(raw_part.split()).lower()
        if not criterion:
            continue

        if criterion not in ALLOWED:
            raise ValueError(f"Tiêu chí không hợp lệ: {criterion}")

        if criterion in seen_criteria:
            raise ValueError(f"Tiêu chí bị lặp: {criterion}")

        field_name = criterion.rsplit(" ", 1)[0]
        if field_name in seen_fields:
            raise ValueError(f"Tiêu chí mâu thuẫn: {criterion}")

        seen_criteria.add(criterion)
        seen_fields.add(field_name)
        criteria.append(criterion)

    if not criteria:
        raise ValueError("Cần ít nhất một tiêu chí")

    return criteria


def sort_products(products, criteria):
    """List MỚI xếp theo criteria (list đã kiểm tra); bằng nhau ở mọi tiêu chí thì giữ thứ tự đăng bán.

    Xếp nhiều lượt bằng sorted, mỗi lượt một trường, từ tiêu chí phụ nhất tới tiêu chí chính; không sửa products.
    """
    result = list(products)
    for criterion in reversed(criteria):
        field_name, direction = criterion.rsplit(" ", 1)
        col_index = FIELDS[field_name]
        is_reverse = direction == "giảm"
        result = sorted(result, key=lambda product: product[col_index], reverse=is_reverse)
    return result


def add_product(products, name, price_text, rating_text, sold_text):
    """Thêm sản phẩm vào cuối với mã kế tiếp (TK07, TK08, ...); trả mã."""
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Tên sản phẩm không được để trống")

    price_clean = price_text.strip()
    if not (price_clean.isascii() and price_clean.isdigit()):
        raise ValueError("Giá phải là số nguyên từ 1 đến 100000 (nghìn đồng)")
    price = int(price_clean)
    if not (1 <= price <= 100000):
        raise ValueError("Giá phải là số nguyên từ 1 đến 100000 (nghìn đồng)")

    rating_clean = rating_text.strip()
    valid_rating_format = (
        len(rating_clean) == 3
        and rating_clean[1] == "."
        and rating_clean[0].isascii()
        and rating_clean[0].isdigit()
        and rating_clean[2].isascii()
        and rating_clean[2].isdigit()
    )
    if not valid_rating_format:
        raise ValueError("Đánh giá phải có dạng X.Y từ 1.0 đến 5.0")
    rating = float(rating_clean)
    if not (1.0 <= rating <= 5.0):
        raise ValueError("Đánh giá phải có dạng X.Y từ 1.0 đến 5.0")

    sold_clean = sold_text.strip()
    if not (sold_clean.isascii() and sold_clean.isdigit()):
        raise ValueError("Số đã bán phải là số nguyên không âm")
    sold = int(sold_clean)

    next_number = max((int(item[0][2:]) for item in products), default=0) + 1
    code = f"TK{next_number:02d}"
    products.append([code, clean_name, price, rating, sold])
    return code
