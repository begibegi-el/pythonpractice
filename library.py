with open("books.txt", "a", encoding="UTF-8") as file:
    pass

with open("books.txt", "r", encoding="UTF-8") as file:
    lines = file.readlines()
    if len(lines) == 0:
        with open("books.txt", "w", encoding="UTF-8") as file1:
            file1.write("1|Мастер и Маргарита|Булгаков|1967|5|2\n"
                        "2|Война и мир|Толстой|1869|10|7\n")
        with open("books.txt", "r", encoding="UTF-8") as file:
            lines = file.readlines()

ids = set()
catalog = []
for line in lines:
    line = line.strip("\n")
    parts = line.split("|")
    book = {
        'ID': int(parts[0]),
        'Название': parts[1],
        'Фамилия автора': parts[2],
        'Год выпуска': parts[3],
        'Кол-во экземпляров': int(parts[4]),
        'Выдано': int(parts[5]),
    }
    catalog.append(book)
    ids.add(book["ID"])

def save_books(catalog):
    with open("books.txt", 'w', encoding="UTF-8") as file:
        for i in catalog:
            file.write(f"{i['ID']}|{i['Название']}|{i['Фамилия автора']}|{i['Год выпуска']}|{i['Кол-во экземпляров']}|{i['Выдано']}\n")

while True:
    choice = input("---МЕНЮ---\n"
        "1. Показать все книги\n"
        "2. Добавить книгу\n"
        "3. Найти по фрагменту названия или автора\n"
        "4. Изменить книгу\n"
        "5. Удалить книгу\n"
        "6. Выдать экземпляры\n"
        "7. Принять возврат\n"
        "8. Статистика: наименований, всего экземпляров, выдано, свободно\n"
        "0. Выход\n")

    if choice == '1':
        print("---КНИГИ---")
        if len(catalog) == 0:
            print("Каталог пуст!")
        else:
            for book in catalog:
                free = book['Кол-во экземпляров'] - book['Выдано']
                print(f"ID - {book['ID']}, Название - {book['Название']}, Автор - {book['Фамилия автора']}, Год - {book['Год выпуска']}, Всего - {book['Кол-во экземпляров']}, Выдано - {book['Выдано']}, Свободно - {free}")

    elif choice == '2':
        id = int(input("Введите ID книги: "))
        while id in ids:
            id = int(input("Этот ID уже занят! Попробуйте ещё раз ввести ID: "))
        ids.add(id)
        title = input("Введите название книги: ")
        author = input("Автор: ")
        year = input("Год выпуска: ")
        copy = int(input("Общее кол-во экземпляров: "))
        issued = int(input("Выдано: "))
        while issued > copy or copy < 0 or issued < 0:
            print("Упс! Попробуйте снова ввести.")
            copy = int(input("Общее кол-во экземпляров: "))
            issued = int(input("Выдано: "))
        catalog.append({
            'ID': id,
            'Название': title,
            'Фамилия автора': author,
            'Год выпуска': year,
            'Кол-во экземпляров': copy,
            'Выдано': issued
        })
        save_books(catalog)
        print("Операция прошла успешно!")

    elif choice == '3':
        found = False
        search = input("Введите фрагмент названия или автора: ").lower()
        for book in catalog:
            if (search in book['Название'].lower()) or (search in book['Фамилия автора'].lower()):
                free = book['Кол-во экземпляров'] - book['Выдано']
                print(f"ID - {book['ID']}, Название - {book['Название']}, Автор - {book['Фамилия автора']}, Год - {book['Год выпуска']}, Всего - {book['Кол-во экземпляров']}, Выдано - {book['Выдано']}, Свободно - {free}")
                found = True
        if not found:
            print("Ничего не найдено!")

    elif choice == '4':
        id = int(input("Напишите ID книги, которую хотите изменить: "))
        while id not in ids:
            id = int(input("Этой книги нет в каталоге! Попробуйте еще раз: "))
        for book in catalog:
            if id == book['ID']:
                book['Название'] = input("Введите название книги: ")
                book['Фамилия автора'] = input("Автор: ")
                book['Год выпуска'] = input("Год выпуска: ")
                copy = int(input("Общее кол-во экземпляров: "))
                issued = int(input("Выдано: "))
                while issued > copy or copy < 0 or issued < 0:
                    print("Упс! Попробуйте снова ввести.")
                    copy = int(input("Общее кол-во экземпляров: "))
                    issued = int(input("Выдано: "))
                book['Кол-во экземпляров'] = copy
                book['Выдано'] = issued
                save_books(catalog)
                print("Операция прошла успешно!")
                break

    elif choice == '5':
        id = int(input("Введите ID книги, которую нужно удалить: "))
        while id not in ids:
            id = int(input("Этой книги нет в каталоге. Попробуйте ввести еще раз: "))
        for book in catalog:
            if id == book['ID']:
                catalog.remove(book)
                break
        ids.remove(id)
        save_books(catalog)
        print("Операция прошла успешно!")

    elif choice == '6':
        id = int(input("Введите ID книги, которую нужно выдать: "))
        while id not in ids:
            id = int(input("Этой книги нет в каталоге. Попробуйте ввести еще раз: "))
        for book in catalog:
            if id == book['ID']:
                free = book['Кол-во экземпляров'] - book['Выдано']
                if free == 0:
                    print("Свободных экземпляров нет!")
                    break
                count = int(input("Сколько книг выдать?: "))
                while count > free or count <= 0:
                    count = int(input("Не можем выдать книг больше, чем свободных. Введите ещё раз: "))
                book['Выдано'] += count
                save_books(catalog)
                print("Операция прошла успешно!")
                break

    elif choice == '7':
        id = int(input("Введите ID книги, которую нужно вернуть: "))
        while id not in ids:
            id = int(input("Этой книги нет в каталоге. Попробуйте ввести еще раз: "))
        for book in catalog:
            if id == book['ID']:
                if book['Выдано'] == 0:
                    print("Нечего принимать, все экземпляры уже в библиотеке!")
                    break
                count = int(input(f"Сколько книг возвращаете? (выдано {book['Выдано']}): "))
                while count > book['Выдано'] or count <= 0:
                    count = int(input("Некорректное количество! Введите заново: "))
                book['Выдано'] -= count
                save_books(catalog)
                print("Операция прошла успешно!")
                break

    elif choice == '8':
        sumcopy = 0
        sumissued = 0
        for book in catalog:
            sumcopy += book['Кол-во экземпляров']
            sumissued += book['Выдано']
        free = sumcopy - sumissued
        print(f"Всего наименований - {len(catalog)}, всего экземпляров - {sumcopy}, всего выдано - {sumissued}, всего свободно - {free}")

    elif choice == '0':
        save_books(catalog)
        break
