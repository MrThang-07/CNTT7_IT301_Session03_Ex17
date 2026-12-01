"""So sánh sinh mã đệ quy với itertools.product rồi lọc."""
import itertools
import timeit
from sinh_ma import generate_codes


CHARS = "0123456789"


def product_codes(chars, length):
    """Sinh mọi bộ ký tự bằng product, sau đó lọc cặp ký tự cạnh nhau."""
    result = []
    for item in itertools.product(chars, repeat=length):
        valid = True
        for index in range(1, len(item)):
            if item[index] == item[index - 1]:
                valid = False
                break
        if valid:
            result.append("".join(item))
    return result


def compare(length, number=3):
    recursive = generate_codes(CHARS, length)
    product_result = product_codes(CHARS, length)
    same = recursive == product_result
    recursive_time = timeit.timeit(
        lambda: generate_codes(CHARS, length), number=number
    ) / number
    product_time = timeit.timeit(
        lambda: product_codes(CHARS, length), number=number
    ) / number
    examined = len(CHARS) ** length
    return len(recursive), same, recursive_time, product_time, examined


if __name__ == "__main__":
    print("Độ dài | Số mã | Giống nhau | Đệ quy (giây) | product + lọc (giây) | Bộ product xét")
    for length in (3, 4, 5):
        total, same, recursive_time, product_time, examined = compare(length)
        print(
            f"{length} | {total} | {same} | {recursive_time:.6f} | "
            f"{product_time:.6f} | {examined}"
        )
