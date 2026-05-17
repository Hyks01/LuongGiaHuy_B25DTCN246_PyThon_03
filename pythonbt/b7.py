n = int(input("Nhập số phần tử của mảng: "))

if n < 0:
    print("Số lượng phần tử không được nhỏ hơn 0")
elif n == 0:
    print("Không phải dãy số fibonacci")
else:
    arr = []
    for i in range(n):
        x = int(input(f"Nhập phần tử thứ {i}: "))
        arr.append(x)

    is_fib = True
    for i in range(2, n):
        if arr[i] != arr[i - 1] + arr[i - 2]:
            is_fib = False
            break

    if is_fib:
        print("Là dãy số fibonacci")
    else:
        print("Không phải dãy số fibonacci")
