arr = []

def input_array():
    arr.clear()
    n = int(input("Nhap so phan tu: "))
    for i in range(n):
        x = int(input(f"  Phan tu [{i}]: "))
        arr.append(x)
    print("Da nhap mang thanh cong.")

def display_array():
    if not arr:
        print("Mang rong.")
        return
    print("Mang hien tai:", arr)
    print("So phan tu:", len(arr))

def add_element():
    x = int(input("Nhap gia tri phan tu can them: "))
    pos = input(f"Nhap vi tri chen (0 - {len(arr)}, Enter de them cuoi): ").strip()
    if pos == "":
        arr.append(x)
    else:
        i = int(pos)
        if 0 <= i <= len(arr):
            arr.insert(i, x)
        else:
            print("Vi tri khong hop le.")
            return
    print("Da them phan tu thanh cong.")

def edit_element():
    if not arr:
        print("Mang rong.")
        return
    display_array()
    i = int(input(f"Nhap chi so can sua (0 - {len(arr)-1}): "))
    if 0 <= i < len(arr):
        x = int(input(f"Nhap gia tri moi cho phan tu [{i}]: "))
        arr[i] = x
        print("Da sua phan tu thanh cong.")
    else:
        print("Chi so khong hop le.")

def delete_element():
    if not arr:
        print("Mang rong.")
        return
    display_array()
    i = int(input(f"Nhap chi so can xoa (0 - {len(arr)-1}): "))
    if 0 <= i < len(arr):
        print(f"Da xoa phan tu [{i}] = {arr[i]}")
        arr.pop(i)
    else:
        print("Chi so khong hop le.")

def show_menu():
    print("\n========== MENU ==========")
    print("1. Nhap vao mang")
    print("2. Hien thi mang")
    print("3. Them phan tu")
    print("4. Sua phan tu")
    print("5. Xoa phan tu")
    print("6. Thoat")
    print("==========================")

while True:
    show_menu()
    choice = input("Lua chon cua ban: ").strip()

    if choice == "1":
        input_array()
    elif choice == "2":
        display_array()
    elif choice == "3":
        add_element()
    elif choice == "4":
        edit_element()
    elif choice == "5":
        delete_element()
    elif choice == "6":
        print("Thoat chuong trinh. Tam biet!")
        break
    else:
        print("Lua chon khong hop le. Vui long chon lai.")
