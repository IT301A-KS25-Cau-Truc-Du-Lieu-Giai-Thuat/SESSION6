
# my_array = [3, 5, 7]

# # truy cập phần tử mảng
# print(my_array[2])
# print(my_array[0])
# print(my_array[len(my_array)-1])

# # thêm phần tử vào mảng
# my_array.insert(0, 1)
# print(my_array)

# my_array.append(9)
# print(my_array)

# my_array.insert(len(my_array), 11)
# print(my_array)

# middle = int(len(my_array)/2)
# print(middle)

# my_array.insert(middle, 6)
# print(my_array)

# position = int(input("Mời bạn nhập vào vị trí muốn thêm phần tử: "))
# new_number = int(input("Mời bạn nhập phần tử muốn thêm mới: "))

# my_array.insert(position, new_number)
# print(my_array)




my_array = [3, 5, 7, 6, 8, 10, 11, 12, 13, 14, 15, 16]

# xóa đầu
my_array.pop(0)
print(my_array)

# xóa cuối cách 1
my_array.pop()
print(my_array)

# xóa cuối cách 2
my_array.pop(len(my_array)-1)
print(my_array)

# xóa cuối cách 3
my_array.remove(my_array[len(my_array)-1])
print(my_array)

# xóa giữa cách 1
my_array.pop(int(len(my_array)/2))
print(my_array)

# xóa giữa cách 2
my_array.remove(7)
print(my_array)

# xóa vị trí bất kì
position = int(input("Mời bạn nhập vào vị trí muốn xóa: "))
my_array.remove(my_array[position])
print(my_array)
