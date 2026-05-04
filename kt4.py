class User:
    count = 0
# дефаем се что надо и можно + раздаем права
    def __init__(self, name: str, login: str, password: str, grade: int):
        User.count += 1
        self._name = name
        self._login = login
        self._password = password
        self._grade = grade

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value

    @property
    def login(self):
        return self._login

    @login.setter
    def login(self, value):
        print("Невозможно изменить логин!")

    @property
    def password(self):
        return "********"

    @password.setter
    def password(self, value):
        self._password = value

    @property
    def grade(self):
        return "неизвестное свойство grade "

    @grade.setter
    def grade(self, value):
        pass

    def show_info(self):
        print(f"Name: {self.name}, Login: {self.login}")

    def __lt__(self, other):
        return self._grade < other._grade

    def __gt__(self, other):
        return self._grade > other._grade

    def __eq__(self, other):
        return self._grade == other._grade


class SuperUser(User):
    count = 0

    def __init__(self, name: str, login: str, password: str, grade: int, role: str):
        super().__init__(name, login, password, grade)
        SuperUser.count += 1
        self._role = role

    @property
    def role(self):
        return self._role

    @role.setter
    def role(self, value):
        self._role = value

    def show_info(self):
        print(f"Name: {self.name}, Login: {self.login}, Role: {self.role}")


# проверка
user1 = User('Paul McCartney', 'paul', '1234', 85)
user2 = User('George Harrison', 'george', '5678', 80)  # исправлено для соответствия примеру
user3 = User('Richard Starkey', 'ringo', '8520', 85)
admin = SuperUser('John Lennon', 'john', '0000', 95, 'admin')

print("\nshow_info()")
user1.show_info()
admin.show_info()

print("\nКоличество пользователей")
users = User.count
admins = SuperUser.count
print(f"всего обычных пользователей: {users}")
print(f"всего супер-пользователей: {admins}")

print("\nСравнение по grade")
print(user1 < user2)
print(admin > user3)
print(user1 == user3) 