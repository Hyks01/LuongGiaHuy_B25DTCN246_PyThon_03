n = int(input("Nhập số phần tử của mảng: "))

if n < 0:
    print("Số lượng phần tử không được âm")
elif n == 0:
    print("Mảng không có phần tử")
else:
    arr = []
    for i in range(n):
        c = input(f"Nhập phần tử thứ {i}: ")
        arr.append(c)

    total = 0
    found = False
    for c in arr:
        try:
            total += int(c)
            found = True
        except ValueError:
            pass

    if not found:
        print("Không có phần tử nào là số")
    else:
        print(total)
