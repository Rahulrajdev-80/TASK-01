# ---------- Task 1 ----------
print("Hello, World!", end=" ")
print("Welcome to Python")

items = ["Laptop", "Mouse", "Keyboard"]
print(items[0], items[1], items[2], sep=" | ")


# ---------- Task 2 ----------
person_name = "Ravi"
person_age = 22
person_city = "Chennai"

print(f"{person_name} - {person_age} - {person_city}")


# ---------- Task 3 ----------
n, a, is_student = "Meena", 20, "True"
print(n, a, is_student, sep=" | ")


# ---------- Task 4 ----------
text = "python"
print(text[0])
print(text[2])
print(text[5])


# ---------- Task 5 ----------
print(25 + 10)
print(50 - 20)
print(8 * 5)
print(100 / 10)
print(10 % 3)
print(2 ** 4)
print(20 // 3)


# ---------- Task 6 ----------
result = 3 + 2 * 5 ** 2
print(result)


# ---------- Task 7 ----------
value = 10
value += 25
print(value)

value = 100
value /= 10
print(value)


# ---------- Task 8 ----------
print(10 > 5)
print(20 < 15)
print(5 == 5)
print(10 != 8)
print(7 >= 7)
print(6 <= 2)


# ---------- Task 9 ----------
fruit1 = "apple"
fruit2 = "Apple"

print(fruit1 == fruit2)
# Because the friut1 = small letter 'a'
#fruit2='A' capital letter'

# ---------- Task 10 ----------
print((10 > 5) and (5 == 5))
print((5 > 10) or (10 == 10))
print(not (5 > 2))


# ---------- Task 11 ----------
nums = [10, 20, 30, 40, 50]

print(20 in nums)
print(60 in nums)
print(30 not in nums)


# ---------- Task 12 ----------
x = 10
y = 20

swap = x
x = y
y = swap

print(x, y)


# ---------- Task 13 ----------
num1 = 6
num2 = 3

print(num1 ^ num2)