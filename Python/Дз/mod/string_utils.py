#Создайте модуль string_utils.py, который
#содержит следующие функции:
#Преобразование строки в верхний регистр.
#UPPER()
#Подсчет количества символов в строке. len()
#Проверка, является ли строка палиндромом.
#word[::-1] == word



def reg(word):
    b = word.upper()
    print(b)
    
def pjd(word):
    a = len(word)
    print(a)


def pal(word):
    if word[::-1] == word:
        print("Palindrom")

