from pyfiglet import Figlet #ASCII by frewkassss555
from rich.console import Console
from rich.text import Text

console = Console()

fig = Figlet(font='doom', width=200)

by = fig.renderText('by').splitlines()
name = fig.renderText('frewkassss555').splitlines()

height = max(len(by), len(name))

by += [''] * (height - len(by))
name += [''] * (height - len(name))

console.print()

for left, right in zip(by, name):
    line = Text()
    line.append(left, style="bold white")
    line.append("  ")
    line.append(right, style="bold bright_magenta")
    console.print(line)

console.print()

class User: #Python OOP lab
    users = [] #База данных юзеров
    users_count=0 #Переменная для хранения количества пользователей
    def __init__(self,username,password): #__init__
        if User.username_exists(username)==False:
            self.username=username
            self.__password=password
        else:
            raise ValueError('Такой пользователь уже существует')
        User.users_count+=1
        User.users.append(self)

    def check_password(self,password): #Проверка пароля
        if self.__password==password:
            return True
        else:
            return False
    def show_info(self):
        return f'Имя пользователя: {self.username}' #Вывести юзернейм

    def change_password(self,old_password,new_password): #Метод смены пароля
        if len(new_password)<8:
            raise ValueError('Пароль короче 8 символов')
        if self.__password==new_password:
            raise ValueError('Нельзя изменить на такой же пароль')
        if old_password == self.__password:
            self.__password=new_password
            return 'Пароль успешно изменён'
        else:
            return 'Неверный пароль'

    @classmethod #Второй способ ввода
    def from_string(cls,data):
        parts=data.split(',')
        username=parts[0]
        password=parts[1]
        return cls(username,password)

    @staticmethod #Проверка коректности юзернейма
    def is_valid_username(username):
        if len(username.strip())>=3 and ' ' not in username:
            return True
        else:
            return False 

    @classmethod #Вывод всех юзеров
    def show_all_users(cls):
        if len(cls.users)==0:
            return 'Пользователей нет'
        else:
            for user in cls.users:
                print(user.username)

    @classmethod #Повтор юзернейма
    def username_exists(cls,username):
        for user in cls.users:
            if user.username==username:
                return True
        return False


class Admin(User): #Admin Panel
    def __init__(self,username,password,admin_level):
        super().__init__(username,password)
        self.admin_level=admin_level
    def delete_user(self,user):
        if self.admin_level>=2:
            if user in User.users:
                User.users.remove(user)
                User.users_count-=1
                return 'Пользователь успешно удалён'
            else:
                return 'Пользователь не найден'
        else:
            return 'Недостаточно прав'


# =================================
# СОЗДАНИЕ ПОЛЬЗОВАТЕЛЕЙ
# =================================

user1 = User('Alex', 'alex12345')
user2 = User('Max', 'max123456')
user3 = User('John', 'john12345')
user4 = User('Daniel', 'daniel123')
user5 = User('Mike', 'mike12345')

# =================================
# СОЗДАНИЕ АДМИНИСТРАТОРОВ
# =================================

admin1 = Admin('root', 'root12345', 3)
admin2 = Admin('moderator', 'moderator123', 1)
admin3 = Admin('admin2', 'admin212345', 2)

# =================================
# ПРОВЕРКА КОЛИЧЕСТВА
# =================================

print('\n--- КОЛИЧЕСТВО ПОЛЬЗОВАТЕЛЕЙ ---')
print(User.users_count)

# =================================
# ВЫВОД ВСЕХ ПОЛЬЗОВАТЕЛЕЙ
# =================================

print('\n--- ВСЕ ПОЛЬЗОВАТЕЛИ ---')
User.show_all_users()

# =================================
# ПРОВЕРКА ПАРОЛЯ
# =================================

print('\n--- ПРОВЕРКА ПАРОЛЯ ---')
print(user1.check_password('alex12345'))
print(user1.check_password('wrongpassword'))

# =================================
# ИЗМЕНЕНИЕ ПАРОЛЯ
# =================================

print('\n--- ИЗМЕНЕНИЕ ПАРОЛЯ ---')
print(user1.change_password('alex12345', 'newpass123'))
print(user1.check_password('newpass123'))

# =================================
# ПРОВЕРКА УНИКАЛЬНОСТИ USERNAME
# =================================

print('\n--- ПРОВЕРКА USERNAME ---')
print(User.username_exists('Alex'))
print(User.username_exists('Unknown'))

# =================================
# ПРОВЕРКА ВАЛИДНОСТИ USERNAME
# =================================

print('\n--- ВАЛИДНОСТЬ USERNAME ---')
print(User.is_valid_username('Alexander'))
print(User.is_valid_username('Al'))
print(User.is_valid_username('Alex Smith'))

# =================================
# СОЗДАНИЕ ЧЕРЕЗ CLASSMETHOD
# =================================

print('\n--- FROM_STRING ---')
user6 = User.from_string('David,david12345')
print(user6.show_info())

# =================================
# УДАЛЕНИЕ ПОЛЬЗОВАТЕЛЕЙ
# =================================

print('\n--- УДАЛЕНИЕ ПОЛЬЗОВАТЕЛЕЙ ---')

# Администратор с уровнем 3
print(admin1.delete_user(user2))

# Попытка повторного удаления
print(admin1.delete_user(user2))

# Администратор с уровнем 1
print(admin2.delete_user(user3))

# Администратор с уровнем 2
print(admin3.delete_user(user4))

# =================================
# ПРОВЕРКА ПОВТОРЯЮЩЕГОСЯ USERNAME
# =================================

print('\n--- ПОВТОРЯЮЩИЙСЯ USERNAME ---')

try:
    duplicate = User('Alex', 'another123')
except ValueError as error:
    print(error)

# =================================
# ИТОГОВОЕ СОСТОЯНИЕ
# =================================

print('\n--- ИТОГОВЫЙ СПИСОК ---')
User.show_all_users()

print('\n--- ИТОГОВОЕ КОЛИЧЕСТВО ---')
print(User.users_count)
