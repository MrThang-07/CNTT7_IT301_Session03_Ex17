"""Sinh mã quà tặng cho chiến dịch khuyến mãi của ví MoMo."""

LIMIT = 100000


def clean_chars(chars):
    """Bỏ khoảng trắng, đổi sang chữ in hoa, loại ký tự trùng và sắp xếp."""
    result = set()
    for char in chars:
        if not char.isspace():
            result.add(char.upper())
    return sorted(result)


def _count(n, length):
    """Đếm bằng đệ quy theo độ dài, không tạo danh sách mã."""
    if length == 0:
        return 1
    if n == 0:
        return 0
    if length == 1:
        return n
    if n == 1:
        return 0
    return (n - 1) * _count(n, length - 1)


def count_codes(chars, length):
    """Số mã dài length, hai ký tự đứng cạnh nhau không trùng nhau."""
    clean = clean_chars(chars)
    if length < 0:
        return 0
    return _count(len(clean), length)


def _generate(clean, length):
    """Sinh mã bằng cách nối từng ký tự vào các mã ngắn hơn."""
    if length == 0:
        return [""]
    shorter_codes = _generate(clean, length - 1)
    result = []
    for code in shorter_codes:
        for char in clean:
            if not code or code[-1] != char:
                result.append(code + char)
    return result


def generate_codes(chars, length):
    """Sinh mọi mã hợp lệ theo thứ tự từ điển."""
    clean = clean_chars(chars)
    if length < 0:
        return []
    return _generate(clean, length)


def codes_message(chars, length):
    """Tạo thông báo phù hợp với cấu hình sinh mã."""
    clean = clean_chars(chars)
    if length <= 0 or not clean:
        return "Cấu hình mã không hợp lệ."

    total = count_codes(clean, length)
    if total == 0:
        return "Không sinh được mã nào với cấu hình này."
    if total > LIMIT:
        return f"Có {total} mã, vượt giới hạn {LIMIT} mã mỗi lần sinh."

    codes = generate_codes(clean, length)
    examples = ", ".join(codes[:3])
    return f"Đã sinh {total} mã, ví dụ: {examples}"


if __name__ == "__main__":
    print(codes_message("AB12", 3))
    print(generate_codes("AB12", 2))
    print(codes_message(" b a 1 a ", 2))
    print(codes_message("7", 3))
    print(codes_message("0123456789", 12))
    print(codes_message("", 4))
    print("Số mã dài 8 từ chữ A-Z và số 0-9:", count_codes("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789", 8))
