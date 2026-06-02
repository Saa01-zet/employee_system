import atexit

class Employee:
    def __init__(self, surname, name, age):
        self.surname = surname
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.surname} {self.name}, {self.age} лет"

class EmployeeSystem:
    def __init__(self, file_name):
        self.file_name = file_name
        self.employees = self.load_employees_from_file(file_name)
        self.last_search = []

    def load_employees_from_file(self, file_name):
        try:
            f = open(file_name, 'r', encoding='utf-8')
            employees = []
            for line in f:
                line = line.strip()
                if line != '':
                    data = line.split(',')
                    surname = data[0]
                    name = data[1]
                    age = int(data[2])
                    employees.append(Employee(surname, name, age))
            f.close()
            print(f"Загружено {len(employees)} сотрудников")
            return employees
        except FileNotFoundError:
            print(f"Файл {file_name} не найден, создаю новый")
            return []
        except:
            print("Ошибка при загрузке")
            return []

    def save_employees_to_file(self, file_name=None):
        if file_name == None:
            file_name = self.file_name

        if file_name == '':
            file_name = input("Введите имя файла: ")

        try:
            f = open(file_name, 'w', encoding='utf-8')
            for emp in self.employees:
                f.write(emp.surname + ',' + emp.name + ',' + str(emp.age) + '\n')
            f.close()
            print(f"Сохранено {len(self.employees)} сотрудников")
            self.file_name = file_name
        except:
            print("Ошибка при сохранении")

    def add_employee(self, surname, name, age):
        if surname == '' or name == '':
            print("Фамилия и имя не могут быть пустыми!")
            return

        if age <= 0 or age > 120:
            print("Некорректный возраст!")
            return

        new_emp = Employee(surname, name, age)
        self.employees.append(new_emp)
        print(f"Сотрудник добавлен")

    def edit_employee(self, surname, new_name, new_age):
        found = False
        for i in range(len(self.employees)):
            if self.employees[i].surname == surname:
                self.employees[i].name = new_name
                self.employees[i].age = new_age
                found = True
                print("Сотрудник изменен")
                break
        if not found:
            print("Не найден")

    def delete_employee(self, surname):
        for i in range(len(self.employees)):
            if self.employees[i].surname == surname:
                self.employees.pop(i)
                print("Сотрудник удален")
                return
        print("Не найден")

    def find_by_surname(self, surname):
        res = []
        for e in self.employees:
            if surname.lower() in e.surname.lower():
                res.append(e)
        return res

    def find_by_age(self, age):
        res = []
        for e in self.employees:
            if e.age == age:
                res.append(e)
        return res

    def print_emps(self, emps):
        if len(emps) == 0:
            print("Ничего не найдено")
            return

        print("\n" + "=" * 50)
        print(" № | Фамилия            | Имя         | Возраст")
        k = 1
        for e in emps:
            print(f" {k:2} | {e.surname:18} | {e.name:10} | {e.age:5}")
            k = k + 1
        print(f"Всего: {len(emps)}")

    def save_results(self, filename):
        if len(self.last_search) == 0:
            print("Нет результатов поиска")
            return

        try:
            f = open(filename, 'w', encoding='utf-8')
            for e in self.last_search:
                f.write(e.surname + ',' + e.name + ',' + str(e.age) + '\n')
            f.close()
            print(f"Сохранено {len(self.last_search)} записей")
        except:
            print("Ошибка")

    def auto_save(self):
        print("\nАвтосохранение...")
        self.save_employees_to_file()

def main():
    print("=== Сотрудники ===\n")

    name = input("Введите имя файла: ")

    while name == '':
        name = input("Введите имя: ")

    s = EmployeeSystem(name)
    atexit.register(s.auto_save)

    while True:
        print("МЕНЮ")
        print("1. Добавить")
        print("2. Редактировать")
        print("3. Удалить")
        print("4. Найти по фамилии")
        print("5. Найти по возрасту")
        print("6. Найти по первой букве")
        print("7. Все сотрудники")
        print("8. Сохранить результаты поиска")
        print("9. Сохранить всех")
        print("0. Выход")

        vibor = input("Выберите: ")

        if vibor == "1":
            print("\n--- Добавление ---")
            fam = input("Фамилия: ")
            imya = input("Имя: ")
            try:
                v = int(input("Возраст: "))
                s.add_employee(fam, imya, v)
            except:
                print("Ошибка!")

        elif vibor == "2":
            print("\n--- Редактирование ---")
            fam = input("Фамилия: ")
            imya = input("Новое имя: ")
            try:
                v = int(input("Новый возраст: "))
                s.edit_employee(fam, imya, v)
            except:
                print("Ошибка!")

        elif vibor == "3":
            print("\n--- Удаление ---")
            fam = input("Фамилия: ")
            s.delete_employee(fam)

        elif vibor == "4":
            print("\n--- Поиск по фамилии ---")
            fam = input("Фамилия: ")
            rez = s.find_by_surname(fam)
            s.print_emps(rez)
            s.last_search = rez

        elif vibor == "5":
            print("\n--- Поиск по возрасту ---")
            try:
                v = int(input("Возраст: "))
                rez = s.find_by_age(v)
                s.print_emps(rez)
                s.last_search = rez
            except:
                print("Ошибка!")

        elif vibor == "6":
            print("\n--- Поиск по первой букве ---")
            b = input("Буква: ")
            if len(b) != 1:
                print("Одну букву!")
            else:
                rez = []
                for e in s.employees:
                    if e.surname[0].lower() == b.lower():
                        rez.append(e)
                s.print_emps(rez)
                s.last_search = rez

        elif vibor == "7":
            print("\n--- Все ---")
            s.print_emps(s.employees)

        elif vibor == "8":
            print("\n--- Сохранить поиск ---")
            if len(s.last_search) > 0:
                fname = input("Имя файла: ")
                if fname != '':
                    s.save_results(fname)
                else:
                    print("Пустое имя")
            else:
                print("Сначала поищите")

        elif vibor == "9":
            print("\n--- Сохранить всех ---")
            fname = input("Имя файла (Enter - текущий): ")
            if fname != '':
                s.save_employees_to_file(fname)
            else:
                s.save_employees_to_file()

        elif vibor == "0":
            print("\nДо свидания!")
            break

        else:
            print("Неверно! 0-9")


if __name__ == "__main__":
    main()