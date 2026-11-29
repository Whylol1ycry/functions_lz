def chetnost(chislo):
  if chislo % 1 != 0:#проверяем, есть ли у числа дробная часть (остаток от деления на 1)
    return "Число дробное"
  elif chislo % 2 == 0:#проверяем, делится ли целое число на 2 без остатка
    return "Число чётное"
  else:
    return "Число нечётное"
print(chetnost(5))#вызываем функцию с разными числами для проверки
print(chetnost(8))
print(chetnost(23))
print(chetnost(4.5))#проверяем работу с дробным числом


