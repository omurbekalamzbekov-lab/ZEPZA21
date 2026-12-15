# student = {
#     'фамиля': 'Алмазбеков',
#     'Атын': 'Омурбек',
#
# }
#
#
# pak = 18
#
# groups = {
#     'мугалим': 20,
#     'мугалим': 15,
#     'мугалим': 25,
#     'мугалим': 18,
#     'мугалим': 12,
# }
#
# for teacher , count in groups.items():
#     if count > pak:
#         excluded = count - pak
#         print(f"{teacher}: окуучулар {count},исключено {excluded},осталось {pak}")
#     elif count < pak:
#         free = count - pak
#         print(f'{teacher}: окуучулар {count},открыт набор на {free} мест')
#     else:
#         print(f'{teacher}: гурппа полная ({count}),все в порядке")



# 2


# for bulls in range(0,11):
#     for cows in range(0,21):
#         calves = 100 - bulls - cows
#         if calves < 0:
#             continue
#         if bulls * 10 + cows * 5 + calves * 1 == 100:
#             print(bulls, cows, calves)
#             break
#     else:
#         continue
#     break
# else:
#     print(-1,-1,-1)





# 3

# x = float(input("x (км в первый день): "))
# y = float(input("y (нужный пробег): "))
#
# day = 1
# while x < y:
#     x *= 2
#     day += 1
# print(day)





# 4

# a = float(input("введите цифру: "))
# b = float(input("введите цифру: "))
# op = input('введите символы +-*//: ')
# if op == '+':
#     result = a + b
# elif op == '-':
#     result = a - b
# elif op == '*':
#     result = a * b
# elif op == '/':
#     if b == 0:
#         result = 'ошибка: деление на ноль'
#     else:
#         result = a / b
# elif op == "//":
#     if b == 0:
#         result = "ошибка деление на ноль"
#     else:
#         result = a // b
# else:
#     result = "ошибка: неизвестная операция"
# print(result)



# 5


# attempts = []
#
# while True:
#     value = input("Введите цифру: ").strip()
#     attempts.append(value)
#
#     if value == "1":
#         break
#
# print(f"Количество попыток: {len(attempts)}")
# print(f"Список попыток: {attempts}")





# 6


# fruits = ["яблоко", "банан", "груша"]
# fruits.append("апельсин")
# fruits[0] = "киви"
# print(fruits)




# 7


# команда терменалы
# 1.> ls
# 2.> ls - a
# 3.> cd
# 4.> cd ..
# 5.> mkdir
# 6.> rm - rf
# 7.> touch
# 8.> pwd
# 9.> clear



# 8
# fruits = ["яблоко", "банан", "вишня"]
# fruits.append("груша")
# print(len(fruits))
#
# point = (10, 20)
# x, y = point
# print(x, y)
# point[0] = 5
#
# student = {"имя": "Анна", "возраст": 20, "курс": 2}
# student["оценка"] = 5
# print(student["имя"])
# print(student.get("группа", "нет"))
# for key, value in student.items():
#     print(key, "->", value)
#
#
# numbers = {1, 2, 2, 3, 3, 3}
# print(numbers)
# numbers.add(4)
# other = {3, 4, 5}
# print(numbers & other)
# print(numbers | other)
# print(2 in numbers)

# 9
# def check_password(password):
#
#     if len(password) < 8:
#         return "Короткий!"
#
#
#     if "123" in password or "abs" in password:
#         return "Нельзя повторять!"
#
#     has_digit = any(ch.isdigit() for ch in password)
#     has_letter = any(ch.isalpha() for ch in password)
#     has_symbol = any(not ch.isalnum() for ch in password)
#
#
#     if not has_digit:
#         return "Ошибка: в пароле нет цифр!"
#     if not has_letter:
#         return "Ошибка: в пароле нет букв!"
#     if not has_symbol:
#         return "Ошибка: в пароле нет символов!"
#
#     return "Надежный пароль"
#
#
# def main():
#     while True:
#         password = input("Пароль: ")
#         result = check_password(password)
#
#         if result == "Надежный пароль":
#             print(result)
#             break
#         else:
#             print(result)
#
#
# if __name__ == "__main__":
#     main()
#



# 10

# Вариант с while (подходит, когда число итераций неизвестно заранее):
#
# total = 0
# number = int(input("Введите число (0 для выхода): "))
#
# while number != 0:
#     total += number
#     number = int(input("Введите число (0 для выхода): "))
#
# print("Сумма:", total)
#
#
# Вариант с for (подходит, когда число итераций известно)
#
# total =
# for i in range(5):
#     number = int(input(f"Введите число {i + 1} из 5: "))
#     total += number
#
# print("Сумма:", total)``````