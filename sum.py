def spisok(numbers):  #принимаем список чисел
  summa = 0
  for chislo in numbers:  #проходим по каждому числу в списке
    summa += chislo
  return summa
print(spisok([2, 3, 4, 5]))  #передаём списки для проверки
print(spisok([10, 13, 24, 15]))
print(spisok([34, 12, 98, 25]))



