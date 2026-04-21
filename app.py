# Nechta element kerakligini so‘raymiz
n = int(input("Nechta Fibonacci soni kerak: "))

# Boshlang‘ich qiymatlar
a = 0
b = 1

print("Fibonacci ketma-ketligi:")

# Agar n 1 dan katta bo‘lsa
if n <= 0:
    print("Noto‘g‘ri son")
else:
    for i in range(n):
        print(a, end=" ")
        # Keyingi sonlarni hisoblaymiz
        c = a + b
        a = b
        b = c
