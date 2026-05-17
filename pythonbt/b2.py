arr = []

n = int(input("Nhập số phần tử của mảng: "))
for i in range(n):
    while True:
        x = int(input(f"Nhập phần tử thứ {i}: "))
        if x not in arr:
            arr.append(x)
            break
        print("Phần tử đã tồn tại, vui lòng nhập giá trị khác.")

if not arr:
    print("Không có số lớn nhất")
else:
    max_value = arr[0]
    index = 0
    for i in range(1, len(arr)):
        if arr[i] > max_value:
            max_value = arr[i]
            index = i
    print(f"Số lớn nhất: {max_value}")
    print(f"Vị trí: {index}")
