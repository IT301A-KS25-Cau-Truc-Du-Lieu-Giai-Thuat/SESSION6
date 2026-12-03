# PHÂN TÍCH BÀI TOÁN XOAY VÒNG DANH SÁCH TÀI XẾ

## 1. Phân tích đầu vào và đầu ra

### Đầu vào

- `drivers`: Danh sách tài xế theo thứ tự ưu tiên.
- `k`: Số lượt xoay danh sách.
  - `k > 0`: Xoay trái.
  - `k < 0`: Xoay phải.
  - `k = 0`: Giữ nguyên thứ tự.

### Đầu ra

- `rotate_v1(drivers, k)`: Trả về danh sách mới sau khi xoay bằng giải pháp thứ nhất.
- `rotate_v2(drivers, k)`: Trả về danh sách mới sau khi xoay bằng giải pháp thứ hai.
- `next_round_message(drivers, k)`: Trả về thông báo tài xế được ưu tiên sau `k` lượt.

### Các trường hợp cần xử lý

| Trường hợp | Kết quả |
|---|---|
| Danh sách rỗng | Trả về `[]` hoặc thông báo không có tài xế |
| `k = 0` | Giữ nguyên danh sách |
| `k = n` | Giữ nguyên danh sách |
| `k > n` | Xoay theo phần dư của `k % n` |
| `k < 0` | Xoay sang phải |
| Một tài xế | Danh sách không thay đổi |
| 100.000 tài xế | Phải xử lý trong thời gian yêu cầu |

---

## 2. Ý tưởng giải pháp thứ nhất: Sử dụng pop(0) và append()

### Ý tưởng

- Tạo bản sao của danh sách ban đầu để không làm thay đổi dữ liệu gốc.
- Tính số bước xoay thực tế bằng `k % n`.
- Mỗi lần xoay:
  1. Lấy tài xế đầu tiên bằng `pop(0)`.
  2. Đưa tài xế vừa lấy xuống cuối danh sách bằng `append()`.
- Lặp lại cho đến khi đủ số bước xoay.

### Ví dụ

Danh sách ban đầu:

`["An", "Bình", "Chi", "Dũng", "Em"]`

Xoay trái 2 bước:

**Bước 1:**
- Lấy An ra khỏi đầu danh sách.
- Đưa An xuống cuối.

`["Bình", "Chi", "Dũng", "Em", "An"]`

**Bước 2:**
- Lấy Bình ra khỏi đầu danh sách.
- Đưa Bình xuống cuối.

`["Chi", "Dũng", "Em", "An", "Bình"]`

Kết quả:

`["Chi", "Dũng", "Em", "An", "Bình"]`

### Pseudocode

```text
Tạo bản sao của danh sách drivers

Nếu danh sách rỗng:
    Trả về danh sách mới

Tính steps = k % số phần tử

Lặp steps lần:
    Lấy phần tử đầu tiên bằng pop(0)
    Thêm phần tử đó vào cuối bằng append()

Trả về danh sách mới
```

### Độ phức tạp

- Thời gian: O(n²) trong trường hợp xấu nhất.
- Bộ nhớ phụ: O(n).

Nguyên nhân: `pop(0)` phải dịch chuyển các phần tử còn lại sang trái để lấp vị trí trống.

---

## 3. Ý tưởng giải pháp thứ hai: Sử dụng List Slicing

### Ý tưởng

Thay vì xoay từng bước, ta chia danh sách thành hai phần tại vị trí `k % n`, sau đó nối hai phần theo thứ tự ngược lại.

- Phần 1: Các phần tử từ vị trí xoay đến cuối danh sách.
- Phần 2: Các phần tử từ đầu danh sách đến trước vị trí xoay.
- Nối phần 1 với phần 2 để tạo danh sách mới.

### Ví dụ

Danh sách ban đầu:

`["An", "Bình", "Chi", "Dũng", "Em"]`

Xoay trái 2 bước:

- Phần 1: `["Chi", "Dũng", "Em"]`
- Phần 2: `["An", "Bình"]`

Nối hai phần:

`["Chi", "Dũng", "Em", "An", "Bình"]`

### Pseudocode

```text
Nếu danh sách rỗng:
    Trả về []

Tính steps = k % số phần tử

Phần 1 = danh sách từ vị trí steps đến cuối
Phần 2 = danh sách từ đầu đến trước vị trí steps

Nối phần 1 và phần 2

Trả về danh sách mới
```

### Độ phức tạp

- Thời gian: O(n).
- Bộ nhớ phụ: O(n).

Nguyên nhân: Slicing và phép nối tạo danh sách mới, cần sao chép các tham chiếu phần tử. Tuy nhiên, không phải xoay từng bước và không phải dịch chuyển phần tử trong danh sách gốc.

---

## 4. So sánh hai giải pháp

| Tiêu chí | Giải pháp 1: pop(0) | Giải pháp 2: Slicing |
|---|---|---|
| Ý tưởng | Xoay từng bước | Chia danh sách rồi nối |
| Thời gian | O(n²) | O(n) |
| Bộ nhớ phụ | O(n) | O(n) |
| Số lần xử lý | Phụ thuộc số bước xoay | Xử lý danh sách theo số phần tử |
| Hiệu quả dữ liệu lớn | Chậm hơn | Nhanh hơn |

### Đếm số phần tử bị dịch chuyển

Với danh sách 5 tài xế và `k = 7`:

Ta có:

`steps = 7 % 5 = 2`

**Giải pháp 1:**

| Lần xoay | Số phần tử phải dịch chuyển |
|---|---:|
| Lần 1: pop(0) | 4 |
| Lần 2: pop(0) | 3 |
| Tổng | 7 |

Giải pháp 1 phải dịch chuyển tổng cộng 7 tham chiếu phần tử.

**Giải pháp 2:**

- Không dịch chuyển phần tử trong danh sách gốc.
- Tạo hai danh sách con bằng slicing.
- Nối hai danh sách con thành danh sách mới.
- Tổng lượng dữ liệu được sao chép tỷ lệ thuận với n, tức O(n).

Lưu ý: Slicing không miễn phí về bộ nhớ và thời gian; nó vẫn phải sao chép các tham chiếu phần tử.

---

## 5. Chọn giải pháp cho next_round_message()

Em chọn **giải pháp thứ hai (List Slicing)** vì:

- Có độ phức tạp O(n), tốt hơn O(n²) của giải pháp thứ nhất.
- Xử lý danh sách lớn hiệu quả hơn.
- Không làm thay đổi danh sách tài xế ban đầu.
- Dễ đọc, dễ triển khai và dễ bảo trì.

Hàm `next_round_message()` sử dụng kết quả từ `rotate_v2()` để xác định:
- Tài xế đứng đầu danh sách sau khi xoay.
- Hai tài xế tiếp theo trong danh sách.
- Trường hợp danh sách rỗng hoặc chỉ có một tài xế.

---

## 6. Truy vết khi k = 7

Danh sách ban đầu:

`["An", "Bình", "Chi", "Dũng", "Em"]`

Số phần tử: 5.

Số bước xoay thực tế:

`steps = 7 % 5 = 2`

### Giải pháp 1: pop(0) và append()

| Bước | Thao tác | Danh sách |
|---|---|---|
| Ban đầu | Chưa xoay | An, Bình, Chi, Dũng, Em |
| 1 | Đưa An xuống cuối | Bình, Chi, Dũng, Em, An |
| 2 | Đưa Bình xuống cuối | Chi, Dũng, Em, An, Bình |

Tổng số tham chiếu phải dịch chuyển: 4 + 3 = 7.

### Giải pháp 2: List Slicing

| Bước | Thao tác | Kết quả |
|---|---|---|
| 1 | Tính `steps = 7 % 5` | 2 |
| 2 | Lấy phần từ vị trí 2 đến cuối | Chi, Dũng, Em |
| 3 | Lấy phần từ đầu đến vị trí 1 | An, Bình |
| 4 | Nối hai phần | Chi, Dũng, Em, An, Bình |

Giải pháp 2 không cần thực hiện thao tác dịch chuyển phần tử bằng `pop(0)`.

---

## 7. Đo thời gian thực thi bằng timeit

Sử dụng `timeit` để đo thời gian chạy của hai giải pháp với các kích thước dữ liệu:

- 10.000 tài xế.
- 20.000 tài xế.
- 40.000 tài xế.

Trong mỗi trường hợp, đặt `k = n - 1`.

Ví dụ mã đo:

```python
import timeit
from xoay_vong import rotate_v1, rotate_v2

for n in [10000, 20000, 40000]:
    drivers = [f"TX{i}" for i in range(n)]
    k = n - 1

    time_v1 = timeit.timeit(
        lambda: rotate_v1(drivers, k),
        number=1
    )

    time_v2 = timeit.timeit(
        lambda: rotate_v2(drivers, k),
        number=1
    )

    print("Số tài xế:", n)
    print("Giải pháp 1:", time_v1, "giây")
    print("Giải pháp 2:", time_v2, "giây")
    print()
```

### Nhận xét

- Giải pháp 1 có thể tăng thời gian rất nhanh khi số lượng tài xế tăng do phải dịch chuyển phần tử nhiều lần.
- Giải pháp 2 có thời gian tăng gần tuyến tính theo số lượng tài xế.
- Kết quả thời gian cụ thể cần được lấy từ lần chạy thực tế trên máy tính.

---

## 8. Kết luận

Bài toán xoay vòng danh sách có thể được giải quyết bằng nhiều cách khác nhau.

- Giải pháp 1 sử dụng `pop(0)` và `append()`, dễ hiểu nhưng có độ phức tạp O(n²).
- Giải pháp 2 sử dụng List Slicing, có độ phức tạp O(n), phù hợp hơn với dữ liệu lớn.
- Cả hai giải pháp đều tạo danh sách mới và không làm thay đổi danh sách ban đầu.

Vì vậy, em lựa chọn giải pháp thứ hai để sử dụng trong hàm `next_round_message()` nhằm tối ưu hiệu năng khi hệ thống có số lượng tài xế lớn.