def chetnost(chislo):
  if chislo % 2 == 0:#проверяем делится ли число на 2 без остатка
    return "Число чётное"
  else:
    return "Число нечётное"
print(chetnost(5))#вызываем функцию с разными числами для проверки
print(chetnost(8))
print(chetnost(23))

