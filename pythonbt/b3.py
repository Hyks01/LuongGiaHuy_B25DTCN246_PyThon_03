n = int(input("Nhập số phần tử của mảng: "))

if n < 0:
    print("Số lượng phần tử không hợp lệ")
elif n == 0:
    print("Mảng không có phần tử")
else:
    arr = []
    for i in range(n):
        x = float(input(f"Nhập phần tử thứ {i}: "))
        arr.append(x)

    count = 0
    for x in arr:
        if x < 0 and x == int(x):
            count += 1

    print(count)
