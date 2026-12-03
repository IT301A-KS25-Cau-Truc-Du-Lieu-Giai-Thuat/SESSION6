
"""Xoay vòng danh sách tài xế ưu tiên tại điểm đón sân bay GrabCar."""


def rotate_v1(drivers, k):
    """
    Giải pháp 1: Dùng pop(0) và append().
    Xoay trái từng bước, k âm tương đương xoay phải.
    Độ phức tạp: O(n^2) thời gian, O(n) bộ nhớ phụ.
    Không sửa danh sách gốc.
    """
    result = drivers.copy()

    if len(result) == 0:
        return result

    steps = k % len(result)

    for i in range(steps):
        first_driver = result.pop(0)
        result.append(first_driver)

    return result


def rotate_v2(drivers, k):
    """
    Giải pháp 2: Dùng List Slicing.
    Tách danh sách tại vị trí xoay rồi ghép hai phần lại.
    Độ phức tạp: O(n) thời gian, O(n) bộ nhớ phụ.
    Không sửa danh sách gốc.
    """
    if len(drivers) == 0:
        return []

    steps = k % len(drivers)

    result = drivers[steps:] + drivers[:steps]

    return result


def next_round_message(drivers, k):
    """
    Sử dụng rotate_v2 để xác định thứ tự ưu tiên sau k lượt.
    Độ phức tạp: O(n) thời gian, O(n) bộ nhớ phụ.
    """
    if len(drivers) == 0:
        return "Chưa có tài xế nào trong hàng."

    rotated_drivers = rotate_v2(drivers, k)

    first_driver = rotated_drivers[0]
    next_drivers = rotated_drivers[1:3]

    message = f"Sau {k} lượt, tài xế ưu tiên: {first_driver}"

    if len(next_drivers) > 0:
        message += ", tiếp theo: " + ", ".join(next_drivers)
    else:
        message += ", tiếp theo: "

    return message


if __name__ == "__main__":
    drivers = ["An", "Bình", "Chi", "Dũng", "Em"]

    print(rotate_v2(drivers, 2))
    print(next_round_message(drivers, 2))
    print(next_round_message(drivers, 7))
    print(next_round_message(drivers, -1))
    print(next_round_message([], 3))

    fleet = [f"TX{k}" for k in range(100000)]

    print(
        next_round_message(fleet, 99999),
        "| danh sách gốc:",
        fleet[0]
    )
