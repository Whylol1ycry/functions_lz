import math#подключаем библиотеку для числа пи
def krug(radius):
  s = radius**2 * math.pi#считаем площадь и длину по формулам
  c = 2 * math.pi * radius
  return f"Площадь: {s}, Длина {c}"
r = float(input("Введите радиус круга: "))#вводим радиус с клавиатуры
print(krug(r))


