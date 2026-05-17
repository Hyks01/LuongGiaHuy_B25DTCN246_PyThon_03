def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

arr = []

while True:
    print("\n================== MENU ==================")
    print("1. Nhập số phần tử cần nhập và giá trị các phần tử")
    print("2. In ra giá trị các phần tử đang quản lý")
    print("3. In ra giá trị các phần tử chẵn và tính tổng")
    print("4. In ra giá trị lớn nhất và nhỏ nhất trong mảng")
    print("5. In ra các phần tử là số nguyên tố trong mảng và tính tổng")
    print("6. Nhập vào một số và thống kê trong mảng có bao nhiêu phần tử đó")
    print("7. Thêm một phần tử vào vị trí chỉ định")
    print("8. Thoát")
    print("==========================================")
    choice = input("Lựa chọn của bạn: ")

    if choice == "1":
        n = int(input("Nhập số phần tử: "))
        arr = []
        for i in range(n):
            x = int(input(f"Nhập phần tử thứ {i}: "))
            arr.append(x)

    elif choice == "2":
        if not arr:
            print("Mảng hiện tại rỗng.")
        else:
            print("Các phần tử trong mảng:", arr)

    elif choice == "3":
        even = [x for x in arr if x % 2 == 0]
        if not even:
            print("Không có phần tử chẵn.")
        else:
            print("Các phần tử chẵn:", even)
            print("Tổng:", sum(even))

    elif choice == "4":
        if not arr:
            print("Mảng rỗng.")
        else:
            print("Giá trị lớn nhất:", max(arr))
            print("Giá trị nhỏ nhất:", min(arr))

    elif choice == "5":
        primes = [x for x in arr if is_prime(x)]
        if not primes:
            print("Không có phần tử nào là số nguyên tố.")
        else:
            print("Các số nguyên tố:", primes)
            print("Tổng:", sum(primes))

    elif choice == "6":
        x = int(input("Nhập số cần thống kê: "))
        count = arr.count(x)
        print(f"Số {x} xuất hiện {count} lần trong mảng.")

    elif choice == "7":
        value = int(input("Nhập giá trị cần thêm: "))
        pos = int(input(f"Nhập vị trí chèn (0 đến {len(arr)}): "))
        if 0 <= pos <= len(arr):
            arr.insert(pos, value)
            print(f"Đã thêm {value} vào vị trí {pos}. Mảng hiện tại: {arr}")
        else:
            print("Vị trí không hợp lệ.")

    elif choice == "8":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng chọn lại.")
