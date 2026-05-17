n = int(input("Nhập số phần tử của mảng: "))

if n < 0:
    print("Số lượng phần tử không được nhỏ hơn 0")
elif n == 0:
    print("Mảng không có phần tử nào")
else:
    arr = []
    for i in range(n):
        x = float(input(f"Nhập phần tử thứ {i}: "))
        arr.append(x)

    unique = sorted(set(arr), reverse=True)

    if len(unique) < 2:
        print("Không tìm được số lớn thứ 2")
    else:
        print(int(unique[1]) if unique[1] == int(unique[1]) else unique[1])
