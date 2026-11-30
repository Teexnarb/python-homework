import math


#==================1==================
a = 3
b = 4
hypotenuse = math.sqrt(a ** 2 + b ** 2)
print("Задача 1. Гипотенуза:", hypotenuse)

#==================2==================
def check_conditions(x,y,z):
    return x == y or x > z or y <= z
print("Задача 2:", check_conditions(1,2,2))

#==================3==================
def sum_even_numbers(numbers):
    total = 0
    for num in numbers:
        if num % 2 == 0:
            total += num
    return total
print("Задача 3:", sum_even_numbers([1, 2, 3, 4, 5, 6]))

#==================4==================
def fibonacci(n):
    if n <= 0:
        return []
    result = []
    a, b = 0, 1
    count = 0
    while count < n:
        result.append(a)
        a, b = b, a + b
        count += 1
    return result
print("Задача 4:", fibonacci(10))

#==================5==================
def double_values(data):
    result = {}
    for key, value in data.items():
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            result[key] = value * 2
        else:
            result[key] = value
    return result
print("Задача 5:", double_values({"a": 1, "b": "text", "c": 2.5, "d": True}))

#==================6==================
def count_strings(strings):
    result = {}
    for s in strings:
        key = s.lower()
        result[key] = result.get(key, 0) + 1
    return result
print("Задача 6:", count_strings(["Python", "python", "Java", "JAVA", "C++"]))

#==================7==================
class UserDatabase:
    def __init__(self):
        self.__users = {}

    def add_user(self, username, password):
        if username in self.__users:
            print("Пользователь уже существует")
        else:
            self.__users[username] = password

    def __validate_user(self, username, password):
        return username in self.__users and self.__users[username] == password

    def authenticate(self, username, password):
        if self.__validate_user(username, password):
            print("Аутентификация успешна")
        else:
            print("Ошибка аутентификации")


print("Задача 7:")
db = UserDatabase()
db.add_user("alice", "1234")
db.add_user("alice", "5678")   # Пользователь уже существует
db.authenticate("alice", "1234")  # Аутентификация успешна
db.authenticate("alice", "wrong") # Ошибка аутентификации

#==================8==================
class Person:
    def __init__(self, name, person_id):
        self._name = name
        self._id = person_id

    def get_details(self):
        return f"Имя: {self._name}, ID: {self._id}"


class Student(Person):
    def __init__(self, name, person_id, course):
        super().__init__(name, person_id)
        self._course = course

    def get_details(self):
        return f"Студент: {self._name}, ID: {self._id}, Курс: {self._course}"


class Instructor(Person):
    def __init__(self, name, person_id, department):
        super().__init__(name, person_id)
        self._department = department

    def get_details(self):
        return f"Преподаватель: {self._name}, ID: {self._id}, Кафедра: {self._department}"


print("Задача 8:")
p = Person("Иван", 1)
s = Student("Мария", 2, "Информатика")
i = Instructor("Пётр", 3, "Математика")
print(p.get_details())
print(s.get_details())
print(i.get_details())

#==================9==================
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def get_area(self):
        return 3.14159 * self.radius ** 2


class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def get_area(self):
        return self.width * self.height


print("Задача 9:")
c = Circle(5)
r = Rectangle(4, 6)
print("Площадь круга:", c.get_area())
print("Площадь прямоугольника:", r.get_area())