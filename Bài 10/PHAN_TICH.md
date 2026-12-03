# PHÂN TÍCH BÀI 10: HÀNG CHỜ ĐƠN GRABFOOD – CIRCULAR QUEUE

## 1. Phân tích Input / Output

### 1.1. Constructor `KitchenQueue(capacity)`

- **Input:**
  - `capacity`: Số nguyên dương, biểu thị sức chứa tối đa của hàng chờ.
- **Output:**
  - Tạo đối tượng `KitchenQueue` với vùng lưu trữ cố định gồm `capacity` ô.
  - Nếu `capacity` không phải số nguyên dương, phát sinh `ValueError("Sức chứa phải là số nguyên dương")`.

### 1.2. Phương thức `enqueue(code)`

- **Input:**
  - `code`: Mã đơn hàng cần thêm vào cuối hàng.
- **Output:**
  - Trả về `True` nếu thêm đơn thành công.
  - Trả về `False` nếu hàng đã đầy.
- **Trường hợp đặc biệt:**
  - Khi hàng đầy, không thay đổi dữ liệu đang lưu.
  - Khi vị trí ghi mới vượt quá ô cuối cùng, vị trí ghi quay về ô đầu tiên nếu còn chỗ trống.

### 1.3. Phương thức `dequeue()`

- **Input:** Không có.
- **Output:**
  - Trả về mã đơn ở đầu hàng và xóa đơn đó khỏi hàng.
  - Trả về `None` nếu hàng rỗng.
- **Trường hợp đặc biệt:**
  - Khi lấy đơn cuối cùng, số lượng đơn trở về 0.
  - Ô vừa lấy được gán lại bằng `None` để không giữ tham chiếu đến dữ liệu cũ.

### 1.4. Phương thức `peek()`

- **Input:** Không có.
- **Output:**
  - Trả về mã đơn đang đứng đầu hàng.
  - Trả về `None` nếu hàng rỗng.
- Không xóa hoặc thay đổi dữ liệu trong hàng.

### 1.5. Phương thức `size()`

- **Input:** Không có.
- **Output:** Trả về số lượng đơn hiện đang chờ trong hàng dưới dạng số nguyên.

### 1.6. Phương thức `is_full()`

- **Input:** Không có.
- **Output:**
  - Trả về `True` nếu số lượng đơn bằng sức chứa.
  - Trả về `False` nếu hàng vẫn còn chỗ trống.

### 1.7. Phương thức `to_list()`

- **Input:** Không có.
- **Output:** Trả về một danh sách mới chứa các mã đơn theo đúng thứ tự từ đầu hàng đến cuối hàng.
- Nếu hàng rỗng, trả về danh sách rỗng `[]`.
- Không làm thay đổi vùng lưu trữ `_data`.

---

## 2. Thiết kế giải pháp

### 2.1. Lựa chọn cấu trúc dữ liệu

Sử dụng cấu trúc dữ liệu **Circular Queue (Hàng đợi vòng)** được triển khai bằng mảng có kích thước cố định.

Khác với hàng đợi sử dụng list thông thường và `pop(0)`, Circular Queue không cần dịch chuyển các phần tử sau mỗi lần lấy đơn.

Vùng lưu trữ được tạo một lần trong constructor:

```python
self._data = [None] * capacity
```

### 2.2. Các thuộc tính cần thiết

| Thuộc tính | Ý nghĩa |
|---|---|
| `_data` | Mảng lưu trữ các mã đơn, có kích thước cố định |
| `_capacity` | Sức chứa tối đa của hàng chờ |
| `_front` | Vị trí ô đang chứa đơn đầu hàng |
| `_size` | Số lượng đơn hiện đang chờ |

Không cần lưu riêng vị trí cuối hàng vì có thể tính trực tiếp từ `_front` và `_size`.

### 2.3. Công thức tính vị trí

**Vị trí ghi đơn mới:**

```python
rear = (self._front + self._size) % self._capacity
```

Giải thích:

- `_front`: Vị trí đơn đầu hàng.
- `_size`: Số lượng đơn hiện có.
- `_capacity`: Tổng số ô trong vùng lưu trữ.
- Phép chia lấy dư `%` giúp vị trí quay về đầu vùng khi vượt quá ô cuối cùng.

**Cập nhật vị trí đầu hàng sau khi lấy đơn:**

```python
self._front = (self._front + 1) % self._capacity
```

Sau khi lấy đơn, vị trí đầu hàng chuyển sang ô tiếp theo. Nếu đang ở ô cuối cùng, vị trí sẽ quay về ô 0.

### 2.4. Minh họa bẫy 2 – Chỗ trống ở đầu vùng lưu trữ

Giả sử hàng có sức chứa 3 đơn.

**Bước 1: Thêm GF1, GF2, GF3**

| Chỉ số ô | 0 | 1 | 2 |
|---|---|---|---|
| Dữ liệu | GF1 | GF2 | GF3 |

- `_front = 0`
- `_size = 3`
- Hàng đã đầy.

**Bước 2: Lấy GF1 và GF2**

| Chỉ số ô | 0 | 1 | 2 |
|---|---|---|---|
| Dữ liệu | None | None | GF3 |

- `_front = 2`
- `_size = 1`
- Còn một đơn là GF3.

**Bước 3: Thêm GF4**

Tính vị trí ghi:

```python
rear = (2 + 1) % 3
rear = 0
```

| Chỉ số ô | 0 | 1 | 2 |
|---|---|---|---|
| Dữ liệu | GF4 | None | GF3 |

**Bước 4: Thêm GF5**

Tính vị trí ghi:

```python
rear = (2 + 2) % 3
rear = 1
```

| Chỉ số ô | 0 | 1 | 2 |
|---|---|---|---|
| Dữ liệu | GF4 | GF5 | GF3 |

Thứ tự thực tế của hàng chờ:

```python
['GF3', 'GF4', 'GF5']
```

Như vậy, hàng đợi vòng tận dụng được những ô trống ở đầu vùng lưu trữ mà không cần di chuyển GF3.

---

## 3. So sánh với cách sử dụng list và pop(0)

### 3.1. Cách cũ

```python
queue = ["GF1", "GF2", "GF3", "GF4"]
queue.pop(0)
```

Khi lấy GF1, Python phải dịch chuyển các tham chiếu còn lại về phía trước.

Ví dụ:

```text
Trước: [GF1, GF2, GF3, GF4]
Sau:   [GF2, GF3, GF4]
```

Nếu hàng có 50 đơn, mỗi lần lấy đơn phải dịch chuyển 49 tham chiếu.

### 3.2. Số tham chiếu phải dịch chuyển

Với hàng có 50 chỗ và lấy hết 200.000 đơn theo cách `pop(0)`:

- Mỗi lần lấy phải dịch chuyển tối đa 49 tham chiếu.
- Tổng số tham chiếu phải dịch chuyển:

```text
200.000 x 49 = 9.800.000 tham chiếu
```

Đây là số tham chiếu dịch chuyển nếu mỗi lần hàng đều có 50 đơn trước khi lấy.

Trong thực tế, số lượng dịch chuyển phụ thuộc vào độ dài hàng tại từng thời điểm.

### 3.3. Cách sử dụng Circular Queue

Circular Queue chỉ cập nhật:

- Vị trí `_front`.
- Số lượng `_size`.
- Giá trị tại ô cần ghi hoặc xóa.

Không cần dịch chuyển phần tử.

Vì vậy, `enqueue()` và `dequeue()` đều có độ phức tạp O(1).

---

## 4. Nếu muốn mở rộng hàng chờ

Nếu sau này bếp cần hàng chờ tự động mở rộng khi đầy, có thể sử dụng cơ chế mảng động.

Khi hàng đầy:

1. Tạo một vùng lưu trữ mới có kích thước lớn hơn.
2. Duyệt qua các đơn từ đầu hàng đến cuối hàng theo thứ tự FIFO.
3. Sao chép từng đơn sang vùng mới bắt đầu từ chỉ số 0.
4. Gán vùng lưu trữ mới cho `_data`.
5. Cập nhật `_capacity`.
6. Đặt lại `_front = 0`.
7. Giữ nguyên số lượng đơn `_size`.

Công thức lấy dữ liệu khi sao chép:

```python
for i in range(self._size):
    old_index = (self._front + i) % self._capacity
    new_data[i] = self._data[old_index]
```

Sau khi sao chép, các đơn sẽ nằm liên tục từ ô 0 theo đúng thứ tự FIFO.

Ví dụ:

```text
Vùng cũ:
[GF4, GF5, None, GF1, GF2, GF3]

Thứ tự hàng:
GF1 -> GF2 -> GF3 -> GF4 -> GF5

Vùng mới:
[GF1, GF2, GF3, GF4, GF5, None, None, None]
```

Lưu ý: Việc mở rộng làm phát sinh thao tác sao chép O(n), nhưng chỉ xảy ra khi cần tăng dung lượng. Thiết kế này không áp dụng cho bài hiện tại vì đề yêu cầu sức chứa cố định.

---

## 5. Bộ dữ liệu kiểm thử

Các trường hợp dưới đây được tính toán dự kiến trước khi chạy chương trình.

| STT | Trường hợp kiểm thử | Input / Thao tác | Kết quả mong đợi |
|---|---|---|---|
| 1 | FIFO | Thêm A, B, C; lấy 2 đơn | Lấy A, B; còn C |
| 2 | Hàng đầy và rỗng | Capacity = 2; thêm A, B, C | A và B thành công; C thất bại; lấy hết trả None |
| 3 | Quay vòng | Capacity = 3; thêm A, B, C; lấy 2; thêm D, E | Hàng là C, D, E |
| 4 | Hàng 1 chỗ | Capacity = 1; thêm và lấy 5 lần | Mỗi lần thêm thành công, đơn tiếp theo khi đầy bị từ chối |
| 5 | Sức chứa không hợp lệ | Capacity = 0, -3, 2.5, "3" | Phát sinh ValueError |
| 6 | Không giữ tham chiếu thừa | Thêm A rồi lấy A | Tất cả ô trong `_data` đều là None |
| 7 | Vùng lưu trữ cố định | Kiểm tra mã nguồn KitchenQueue | Không sử dụng pop, insert, append, remove hoặc del trên `_data` |
| 8 | Hiệu năng | Thực hiện 200.000 lượt thêm và lấy | Còn đúng 40 đơn, từ 199960 đến 199999 |

### Kết quả kiểm thử thực tế

Sau khi chạy:

```bash
pytest -q
```

Kết quả cần đạt:

```text
8 passed
```

Sau khi chạy:

```bash
python hang_cho_vong.py
```

Kết quả cần đạt:

```text
Thêm 4 đơn: [True, True, True, False]
Nấu: GF1 | đầu hàng: GF2 | hàng: ['GF2', 'GF3']
Thêm GF5: True | hàng: ['GF2', 'GF3', 'GF5'] | đầy: True
Nấu hết: ['GF2', 'GF3', 'GF5', None] | còn: 0
200.000 đơn, đã nấu: 199960 | đang chờ: 40 | đầu hàng: GF199960
```

---

## 6. Phân tích độ phức tạp Big-O

Gọi:

- `n`: Số đơn hiện đang chờ.
- `capacity`: Sức chứa tối đa của hàng.

| Phương thức | Độ phức tạp thời gian | Giải thích |
|---|---|---|
| `__init__()` | O(capacity) | Khởi tạo mảng gồm capacity ô |
| `enqueue()` | O(1) | Tính vị trí và ghi một đơn |
| `dequeue()` | O(1) | Lấy đơn, xóa ô và cập nhật front |
| `peek()` | O(1) | Truy cập trực tiếp ô đầu hàng |
| `size()` | O(1) | Trả về biến `_size` |
| `is_full()` | O(1) | So sánh `_size` với `_capacity` |
| `to_list()` | O(n) | Duyệt qua các đơn đang chờ |

### Độ phức tạp bộ nhớ

- Vùng lưu trữ `_data`: O(capacity).
- Các biến quản lý `_front`, `_size`, `_capacity`: O(1).
- Bộ nhớ phụ của các thao tác thêm, lấy và xem đầu hàng: O(1).
- Phương thức `to_list()` tạo danh sách kết quả mới: O(n).

**Tổng kết:** Circular Queue sử dụng O(capacity) bộ nhớ cho vùng lưu trữ cố định. Các thao tác thêm đơn, lấy đơn và xem đầu hàng đều có thời gian O(1), không phụ thuộc vào số lượng đơn đang chờ.

---

## 7. Kết luận

Qua bài tập, em đã áp dụng cấu trúc dữ liệu Circular Queue để giải quyết bài toán hàng chờ đơn hàng có sức chứa cố định.

Giải pháp sử dụng mảng `_data` kết hợp với `_front` và `_size` để quản lý vị trí đầu hàng và số lượng phần tử.

Ưu điểm của giải pháp:

- Đảm bảo nguyên tắc FIFO (First In, First Out).
- Không cần dịch chuyển phần tử khi thêm hoặc lấy đơn.
- Tận dụng được các ô trống ở đầu vùng lưu trữ.
- Không thay đổi kích thước mảng ban đầu.
- Không giữ tham chiếu đến đơn hàng đã lấy.
- Đạt O(1) cho thao tác `enqueue()` và `dequeue()`.

Circular Queue phù hợp với hệ thống hàng chờ có dung lượng cố định và yêu cầu hiệu năng ổn định như màn hình quản lý đơn hàng tại bếp trung tâm.
