# Phân tích và thiết kế: sinh mã quà tặng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `clean_chars` | `chars`: chuỗi ký tự | List ký tự đã bỏ khoảng trắng, viết hoa, bỏ trùng và sắp xếp tăng dần | Chuỗi rỗng hoặc chỉ có khoảng trắng trả về `[]` |
| `count_codes` | `chars`: chuỗi; `length`: số nguyên | Số lượng mã thỏa điều kiện, không tạo danh sách mã | Độ dài 0 trả về 1; bộ ký tự rỗng với độ dài dương trả về 0; chỉ có 1 ký tự thì độ dài 1 có 1 mã, độ dài từ 2 có 0 mã |
| `generate_codes` | `chars`: chuỗi; `length`: số nguyên | List tất cả mã hợp lệ theo thứ tự từ điển | Độ dài 0 trả về `[""]`; bộ ký tự rỗng và độ dài dương trả về `[]`; một ký tự, độ dài từ 2 trả về `[]` |
| `codes_message` | `chars`: chuỗi; `length`: số nguyên | Chuỗi thông báo số mã và tối đa 3 ví dụ | Độ dài <= 0 hoặc bộ ký tự rỗng: `Cấu hình mã không hợp lệ.`; không có mã: `Không sinh được mã nào với cấu hình này.`; vượt 100.000: báo số mã và giới hạn, không sinh danh sách |

## 2. Ba câu hỏi kiểm tra; độ sâu call stack; hàm viết bằng vòng lặp

Ba câu hỏi kiểm tra đệ quy:
1. **Trường hợp cơ sở là gì?** Phải có câu trả lời ngay, không gọi tiếp.
2. **Mỗi lần gọi nhỏ hơn ở điểm nào?** Độ dài giảm 1 để tiến gần trường hợp cơ sở.
3. **Kết quả lớn được tạo từ kết quả nhỏ ra sao?** Đếm thì nhân với số lựa chọn ký tự tiếp theo; sinh mã thì nối thêm ký tự khác ký tự cuối.

| Hàm | Cơ sở | Phần ghép | Tiến về cơ sở | Độ sâu lớn nhất |
|---|---|---|---|---|
| `_count` (được `count_codes` gọi) | `length == 0` trả 1; `n == 0` trả 0; `length == 1` trả n; `n == 1` và length > 1 trả 0 | `(n - 1) * _count(n, length - 1)` | Mỗi lần giảm `length` đi 1 | `length + 1` khung `_count`; ở cấu hình dài 12 là 13 khung |
| `_generate` (được `generate_codes` gọi) | `length == 0` trả `[""]` | Lấy mã ngắn hơn rồi nối từng ký tự không trùng ký tự cuối | Mỗi lần giảm `length` đi 1 | `length + 1` khung `_generate`; ở độ dài 12 là 13 khung |
| `clean_chars` | Không dùng đệ quy | Duyệt từng ký tự, đưa ký tự hợp lệ vào tập hợp | Vòng lặp kết thúc sau khi đọc hết chuỗi | Không có call stack đệ quy |
| `codes_message` | Không dùng đệ quy trực tiếp | Làm sạch, đếm, kiểm tra giới hạn rồi mới sinh ví dụ | Các bước tuần tự | Không có call stack đệ quy riêng |

`clean_chars` dùng vòng lặp vì chỉ cần duyệt một lần qua dữ liệu đầu vào; dùng đệ quy không làm lời giải rõ hơn mà còn tăng call stack.

## 3. Công thức đệ quy cho số mã; liệt kê tay độ dài 2

Gọi `n` là số ký tự sau khi làm sạch và `C(L)` là số mã dài `L`.

- `C(0) = 1`: chỉ có một chuỗi rỗng.
- `C(1) = n`: vị trí đầu tiên có thể chọn bất kỳ ký tự nào.
- Với `L >= 2` và `n >= 2`: `C(L) = (n - 1) * C(L - 1)`, vì ký tự tiếp theo có `n - 1` lựa chọn (không được giống ký tự ngay trước).
- Nếu `n = 0` và `L > 0`, kết quả là 0. Nếu `n = 1` và `L > 1`, kết quả cũng là 0.

Với `AB12`, sau khi sắp xếp là `1, 2, A, B`, nên `n = 4`:
- Độ dài 1: `1`, `2`, `A`, `B` → 4 mã.
- Độ dài 2: `12`, `1A`, `1B`, `21`, `2A`, `2B`, `A1`, `A2`, `AB`, `B1`, `B2`, `BA` → 12 mã.
- Độ dài 3: `C(3) = 3 * 12 = 36` mã.

## 4. Quá trình `generate_codes("AB1", 2)`; vì sao thứ tự tăng dần

Bộ ký tự sau khi làm sạch và sắp xếp là `["1", "A", "B"]`.

1. Lời gọi độ dài 0 trả về `[""]`.
2. Từ chuỗi rỗng, nối lần lượt `1`, `A`, `B` → lời gọi độ dài 1 trả `["1", "A", "B"]`.
3. Với tiền tố `"1"`, nối `A`, `B` (bỏ `1`) → `1A`, `1B`.
4. Với tiền tố `"A"`, nối `1`, `B` (bỏ `A`) → `A1`, `AB`.
5. Với tiền tố `"B"`, nối `1`, `A` (bỏ `B`) → `B1`, `BA`.

Kết quả: `["1A", "1B", "A1", "AB", "B1", "BA"]`.

Các tiền tố được duyệt theo thứ tự tăng dần; ở mỗi tiền tố, ký tự nối thêm cũng theo thứ tự tăng dần. Vì vậy kết quả được tạo theo thứ tự từ điển và không cần sắp xếp lại.

## 5. Độ phức tạp

Gọi `n` là số ký tự sau làm sạch, `L` là độ dài mã, `C = n * (n - 1) ** (L - 1)` khi `n >= 2, L >= 1`.

| Hàm | Thời gian | Bộ nhớ |
|---|---|---|
| `clean_chars` | `O(m + n log n)` với `m` là độ dài chuỗi đầu vào (duyệt và sắp xếp) | `O(n)` |
| `count_codes` | `O(L)` phép nhân số nguyên (không tính chi phí tăng theo số bit của số lớn) | `O(L)` do call stack |
| `generate_codes` | `O(sum(k * C(k)))` qua các độ dài từ 1 đến L; có thể chặn trên `O(L^2 * C)` khi n >= 2 | `O(L * C)` để giữ các danh sách mã trung gian và kết quả |
| `codes_message` | Khi vượt giới hạn: `O(L)` để đếm; nếu không vượt: thêm chi phí sinh mã | Không tạo danh sách mã khi vượt giới hạn |

**Vì sao đếm trước khi sinh:** số mã tăng rất nhanh. Với 10 ký tự và độ dài 12 có `313810596090` mã. Nếu sinh trước rồi mới kiểm tra, chương trình có thể tốn thời gian và bộ nhớ rất lớn. Đếm trước giúp từ chối cấu hình vượt 100.000 ngay lập tức.

## Nghiên cứu mở rộng

### `itertools.product`

`itertools.product` tạo tích Descartes: mỗi kết quả là một tuple gồm một phần tử lấy từ mỗi đầu vào. Tham số `repeat=L` tương đương dùng cùng bộ ký tự ở L vị trí. Nếu đầu vào đã được sắp xếp, các tuple được phát ra theo thứ tự từ điển; phần tử bên phải thay đổi nhanh nhất.

Hàm trả về một iterator, nên có thể lấy từng tuple một thay vì phải tạo sẵn toàn bộ danh sách kết quả. Tuy nhiên, `product` lưu các đầu vào thành các pool để dùng lại; nó không lưu toàn bộ các tuple kết quả. Trong bài này, chương trình nghiên cứu duyệt hết iterator, kiểm tra các cặp ký tự liền nhau rồi mới thêm mã hợp lệ vào list.

### Kết quả thử nghiệm

Đo bằng `timeit`, trung bình 3 lần cho mỗi cách. Bộ ký tự là `0123456789`. Số bộ `product` phải xét là `10 ** L`; số mã hợp lệ là `10 * 9 ** (L - 1)`.

| Độ dài | Số mã | Giống nhau? | generate_codes (giây) | product + lọc (giây) | Số bộ product xét |
|---:|---:|---|---:|---:|---:|
| 3 | 810 | Có | 0.000101 | 0.000205 | 1.000 |
| 4 | 7.290 | Có | 0.000866 | 0.002286 | 10.000 |
| 5 | 65.610 | Có | 0.009194 | 0.024209 | 100.000 |

**Phiên bản Python và máy đo:** Python 3.13.5, môi trường Linux x86_64 của phiên chạy bài. Thời gian chỉ có tính tham khảo; chạy trên máy cá nhân có thể khác.

**Cách chọn cho hệ thống:** Chọn `generate_codes` theo đệ quy cho bài này. Cách này chỉ tạo các mã không vi phạm quy tắc ngay từ đầu, không cần duyệt rồi loại bỏ các trường hợp có hai ký tự cạnh nhau giống nhau. Ở độ dài 5, cách product xét 100.000 tuple trong khi chỉ có 65.610 mã hợp lệ. Cả hai cách cho kết quả giống nhau, nhưng sinh trực tiếp tránh được các trường hợp chắc chắn không hợp lệ.

### Nguồn đã đọc

1. Python Documentation – `itertools.product`: https://docs.python.org/3/library/itertools.html#itertools.product
2. Python Documentation – `timeit`: https://docs.python.org/3/library/timeit.html
