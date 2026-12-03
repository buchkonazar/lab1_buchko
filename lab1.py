# Лабораторна робота 1
# Автор: Ім'я Прізвище

# ---------- 1. Hello, World ----------
print("Hello, World!")

# ---------- 2. Змінні різних типів ----------
integer_var = 42                    # int
float_var = 3.14                    # float
complex_var = 2 + 3j                # complex
string_var = "Привіт"               # str
bool_var = True                     # bool
none_var = None                     # NoneType
list_var = [1, 2, 3]                # list
tuple_var = (4, 5, 6)               # tuple
set_var = {7, 8, 9}                 # set
frozenset_var = frozenset([1, 2])   # frozenset
dict_var = {"name": "Ivan", "age": 18}  # dict
bytes_var = b"abc"                  # bytes
bytearray_var = bytearray(b"abc")   # bytearray
range_var = range(5)                # range

variables = [
    integer_var, float_var, complex_var, string_var, bool_var, none_var,
    list_var, tuple_var, set_var, frozenset_var, dict_var,
    bytes_var, bytearray_var, range_var,
]

print("\n--- Значення змінних та їх типи ---")
for v in variables:
    print(f"Значення: {v!r:<25} Тип: {type(v)}")

# ---------- 3. Оператори ----------
a = 17
b = 5

print("\n--- Арифметичні оператори ---")
print("a + b  =", a + b)
print("a - b  =", a - b)
print("a * b  =", a * b)
print("a / b  =", a / b)
print("a // b =", a // b)   # цілочисельне ділення
print("a % b  =", a % b)    # остача
print("a ** b =", a ** b)   # піднесення до степеня

print("\n--- Оператори порівняння ---")
print("a == b:", a == b)
print("a != b:", a != b)
print("a > b :", a > b)
print("a < b :", a < b)
print("a >= b:", a >= b)
print("a <= b:", a <= b)

print("\n--- Логічні оператори ---")
x, y = True, False
print("x and y:", x and y)
print("x or y :", x or y)
print("not x  :", not x)

print("\n--- Оператори присвоєння ---")
c = 10
c += 5;  print("c += 5  ->", c)
c -= 3;  print("c -= 3  ->", c)
c *= 2;  print("c *= 2  ->", c)
c /= 4;  print("c /= 4  ->", c)
c = 17
c //= 5; print("c //= 5 ->", c)
c %= 2;  print("c %= 2  ->", c)
c = 3
c **= 3; print("c **= 3 ->", c)

print("\n--- Бітові оператори ---")
print("a & b  =", a & b)
print("a | b  =", a | b)
print("a ^ b  =", a ^ b)
print("~a     =", ~a)
print("a << 1 =", a << 1)
print("a >> 1 =", a >> 1)

print("\n--- Оператори тотожності ---")
l1 = [1, 2, 3]
l2 = [1, 2, 3]
l3 = l1
print("l1 is l3    :", l1 is l3)
print("l1 is l2    :", l1 is l2)
print("l1 == l2    :", l1 == l2)
print("l1 is not l2:", l1 is not l2)

print("\n--- Тернарний оператор ---")
print("Більше" if a > b else "Менше")
