n = int(input("Nhập số phần tử của mảng: "))

arr = []
for i in range(n):
    c = input(f"Nhập ký tự thứ {i}: ")
    arr.append(c)

digits = [c for c in arr if c.isdigit()]

if not digits:
    print("Không có ký tự số")
else:
    print(" ".join(digits))
