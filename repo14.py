#1
"""
a = ''
b = []
while type(a) != int:
    try:
        a = input()
        a = int(a)
    except ValueError:
        print("введенное число - не число. Повторите ввод!")
for i in range(a+1):
    b.append(i)
print(*b)



#2
any_list = [4, 3.2, 16, 9, 13.5, 67]
for i, item  in enumerate(any_list):
    try:
        print(f"{item} / {i} = {item/i}")
    except ZeroDivisionError:
        print(f"Деление на ноль! Элемент: {item}")
"""

#3
a = []
while len(a) < 5:
    try:
        b = int(input())
        a.append(b)
    except ValueError:
        pass
print(f"Числа в списке: {a}")