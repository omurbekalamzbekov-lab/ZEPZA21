

#
#
#


# import json
# import os
#
# FILE_NAME = "books.json"
#
#
# def load_books():
#
#     if not os.path.exists(FILE_NAME):
#         return []
#     try:
#         with open(FILE_NAME, "r", encoding="utf-8") as f:
#             data = json.load(f)
#         return data if isinstance(data, list) else []
#     except (json.JSONDecodeError, OSError):
#         print("Не удалось прочитать файл, начинаем с пустого списка.")
#         return []
#
#
# def save_books(books):
#
#     try:
#         with open(FILE_NAME, "w", encoding="utf-8") as f:
#             json.dump(books, f, ensure_ascii=False, indent=4)
#     except OSError as e:
#         print(f"Ошибка записи файла: {e}")
#
#
# def input_year(prompt):
#
#     while True:
#         value = input(prompt).strip()
#         try:
#             return int(value)
#         except ValueError:
#             print("Год должен быть целым числом. Попробуйте ещё раз.")
#
#
# def add_book(books):
#     title = input("Название книги: ").strip()
#     author = input("Автор: ").strip()
#     if not title or not author:
#         print("Название и автор не могут быть пустыми.")
#         return
#     year = input_year("Год издания: ")
#     books.append({"title": title, "author": author, "year": year})
#     save_books(books)
#     print("Книга добавлена.")
#
#
# def remove_book(books):
#     title = input("Название книги для удаления: ").strip().lower()
#     for book in books:
#         if book["title"].lower() == title:
#             books.remove(book)
#             save_books(books)
#             print("Книга удалена.")
#             return
#     print("Книга не найдена.")
#
#
# def print_books(books):
#     if not books:
#         print("Список книг пуст.")
#         return
#     for i, b in enumerate(books, 1):
#         print(f'{i}. "{b["title"]}" — {b["author"]}, {b["year"]}')
#
#
# def search_book(books):
#     query = input("Введите автора или название: ").strip().lower()
#     if not query:
#         print("Пустой запрос.")
#         return
#     found = [b for b in books
#     if query in b["title"].lower() or query in b["author"].lower()]
#     if found:
#         print("Найдено:")
#         print_books(found)
#     else:
#         print("Ничего не найдено.")
#
#
# def sort_books(books):
#     print("Сортировать по: 1 - названию, 2 - автору, 3 - году")
#     keys = {"1": "title", "2": "author", "3": "year"}
#     choice = input("Ваш выбор: ").strip()
#     if choice not in keys:
#         print("Некорректный выбор.")
#         return
#     key = keys[choice]
#     if key == "year":
#         books.sort(key=lambda b: b[key])
#     else:
#         books.sort(key=lambda b: b[key].lower())
#     save_books(books)
#     print("Книги отсортированы.")
#     print_books(books)
#
#
# def edit_book(books):
#     title = input("Название книги для редактирования: ").strip().lower()
#     for book in books:
#         if book["title"].lower() == title:
#             print("Оставьте поле пустым, чтобы не менять его.")
#             new_title = input(f'Название [{book["title"]}]: ').strip()
#             new_author = input(f'Автор [{book["author"]}]: ').strip()
#             new_year = input(f'Год [{book["year"]}]: ').strip()
#             if new_title:
#                 book["title"] = new_title
#             if new_author:
#                 book["author"] = new_author
#             if new_year:
#                 try:
#                     book["year"] = int(new_year)
#                 except ValueError:
#                     print("Год не изменён: нужно целое число.")
#             save_books(books)
#             print("Информация обновлена.")
#             return
#     print("Книга не найдена.")
#
#
# def main():
#     books = load_books()
#     actions = {
#         "1": add_book,
#         "2": remove_book,
#         "3": search_book,
#         "4": print_books,
#         "5": sort_books,
#         "6": edit_book,
#     }
#     while True:
#         print("\n=== Библиотека ===")
#         print("1. Добавить книгу")
#         print("2. Удалить книгу")
#         print("3. Найти книгу")
#         print("4. Показать все книги")
#         print("5. Сортировать книги (бонус)")
#         print("6. Редактировать книгу (бонус)")
#         print("0. Выход")
#         choice = input("Выберите действие: ").strip()
#         if choice == "0":
#             print("До свидания!")
#             break
#         action = actions.get(choice)
#         if action:
#             action(books)
#         else:
#             print("Некорректный выбор, введите число от 0 до 6.")
#
#
# if __name__ == "__main__":
#     main()
#
#
#
