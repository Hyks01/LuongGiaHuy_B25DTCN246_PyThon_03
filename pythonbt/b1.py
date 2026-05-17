arr = []
n = 10

for i in range(n):
    x = int(input(f"Phan tu [{i}]: "))
    arr.append(x)

result = [x for x in arr if x > 10]

if result:
    print(*result)
else:
    print("Khong co so nao lon hon 10")
