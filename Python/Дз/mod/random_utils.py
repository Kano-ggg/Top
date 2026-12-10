#Создайте модуль random_utils.py, в котором
#реализуйте функции:
#Генерация случайного целого числа в
#заданном диапазоне.
#Генерация случайного списка из заданного
#количества элементов.
#Перемешивание элементов списка.
#Используйте этот модуль в другой программе
#для тестирования.
import random

def randn(num1, num):
    return random.randint(num1, num)

def randl(count, val = 100):
    return [random.randint(0, val) for _ in range(count)]

def peres(lst):
    return random.sample(lst, len(lst))

