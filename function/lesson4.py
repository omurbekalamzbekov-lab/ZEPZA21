# try:
#     while True:
#         print('k')
# except KeyboardInterrupt:
#     print('стоп')



# n = {
#     'apple': 'яблока',
#     'car': 'машына',
#     'cat': 'кошка',
#     'dog': 'собака'
#     'book' 'книга',
#
# }
#
# word = input('ведите англииское слова:')
# try:
#     print(n[word])
# except KeyError:
#     print('Такого словаре нет!!!')


# def calculate():
#     while tuple:
#         try:
#             a = float(input('Введите первое число'))
#             b = float(input('введите второе число'))
#             operation = input("Введите оперфцию(+, -, *, /): ")
#             if operation == '+':
#                 result = a + b
#             elif operation == '-':
#                 result = a - b
#             elif operation == '*':
#                 result = a * b
#             elif operation == '/':
#                 result = a / b
#             else:
#                 print('Непрравильно операция!')
#                 continue
#             print('Результат:', result)
#             break
#         except ZeroDivisionError:
#             print('На ноль делить нельзя! попробуйте зоноа. ')
#         except ValueError:
#             print('Ошибка! нужно вводить число.')
# calculate()