#1. Ввод и вывод (сложная задача)
#Задача: Напишите программу, которая принимает от пользователя не менее 6
#строк текста, а затем:
#● Подсчитывает общее количество символов (без пробелов).
#● Выводит строку с минимальным количеством символов.
#● Сохраняет все строки в обратном порядке с указанием длины каждой строки.

'''list1 = []
l = 0
minn = 10000000000000000
for i in range(6):
    a = input("Введите строку: ").replace(" ", "") 
    l = len(a)
    if l < minn:
        minn = l
    d = (a, l)
    list1.append(d)
print(list1)  
print(minn)'''
    
#2. Условия и циклы
#Задача: Напишите программу-калькулятор, которая:
#● Запрашивает у пользователя два числа и операцию (+, -, *, /).
#● Выполняет операцию и выводит результат.
#● Если деление на ноль — выводит сообщение об ошибке.
#● После каждого вычисления спрашивает: "Продолжить? (да/нет)".
#● Завершается при вводе "нет" или после 5 операций.
'''x = 0
while True:   #for i in range(5):
    if x == 5:  #убрать
        print("Nelsi")
        break
    a = int(input( "1 chislo: "))
    b = int(input( "2 chislo: "))
    c = input("deistvie: +, -, *, /: ")
    if c == ("+"):
        print(a + b)
    elif c == ("-"):
        print(a - b)
    elif c == ("*"):
        print (a * b)
    elif c == ("/"):
        if b == 0:
            print ("Error")
        else:
            print(a / b)
    s = input("Xotite progolgit?: ")
    if s == ("нет") or s == ("no"):
        break
    else:  #Тоже убрать
        x += 1'''
    
#3. Списки, кортежи и словари
#Задача: Создайте программу "Склад" с использованием словаря, где ключ —
#название товара, значение — кортеж (количество, цена). Программа должна
#уметь:
#● Добавлять товар (если уже есть — увеличивать количество).
#● Удалять товар.
#● Изменять цену товара.
#● Выводить общую стоимость всех товаров на складе.
#● Выводить товары, количество которых меньше заданного числа.

'''storage = {"iphon 19": (10, 100000),
           "makbook": (10, 120000),
           "PS5 pro": (0, 300000),}

while True:
    print("1. dob", "2. delete", "3. izmenit", "4. summa", "5. vce", sep="\n")
    action = input("vvedite nomer: ")
    
    if action == "1":
        name = input("name: ")
        count = int(input("kolvo: "))
        price = int(input("sol: "))
        
        storage[name] = (count, price)
        
    elif action == "5":
        for k, i in storage.items():
            print(k, i[0], i[1])
            
    elif action == "2":
        name = input("naz: ")
        storage.pop(name)
        
    elif action == "4":
        summa = 0
        for name, item in storage.items():
            summa += item[1]
        print(summa)
        
    elif action == "3":
        name = input("naz: ")
        price = int(input("sena: "))
        
        data = list(storage(name))
        data[1] = price
        
        storage[name] = (data[0], data[1])'''


#4. Функции
#Задача: Напишите функцию, которая принимает два списка строк и
#возвращает три списка (без использования множеств!):
#● Строки, которые есть в обоих списках (без дубликатов).
#● Строки, которые есть только в первом списке.
#● Строки, которые есть только во втором списке.

'''def compare(list1, list2):
    def duplicates(lst):
        result = []
        for item in lst:
            if item not in result:
                result.append(item)
        return result

    unique1 = duplicates(list1)
    unique2 = duplicates(list2)

    common = []
    only_first = []
    only_second = []

    for item in unique1:
        if item in unique2:
            common.append(item)
        else:
            only_first.append(item)

    for item in unique2:
        if item not in unique1:
            only_second.append(item)

    return common, only_first, only_second


list1 = ["apple", "banana", "cherry", "apple"]
list2 = ["banana", "date", "cherry", "elderberry"]

common, only_first, only_second = compare(list1, list2)

print(common)                
print(only_first)   
print(only_second)'''


#6. Создание игр
#Задача 1: Текстовый квест "Подземелье"
#● Игрок начинает с 80 здоровья и 0 золота.
#● На каждом шаге предлагается выбор из 2-3 действий (например:
#"Открыть сундук", "Атаковать монстра", "Отдохнуть").
#● Каждое действие случайно изменяет здоровье и золото.
#● Игра заканчивается, когда здоровье <= 0 (поражение) или золото >= 100
#(победа).
#● Выводится итог: победа/поражение, сколько шагов заняло.


import random

def play_dungeon():
    health = 80
    gold = 0
    steps = 0

    print("Подземелье")
    print(f"Здоровье: {health}, Золото: {gold}")
    print("Вы в тёмном подземелье. Что будете делать?")

    while health > 0 and gold < 100:
        steps += 1
        print(f"Ход {steps}")
        print(f"Текущее состояние: Здоровье = {health}, Золото = {gold}")
        print("Варианты действий:")
        print("1. Открыть сундук")
        print("2. Атаковать монстра")
        print("3. Отдохнуть")

        choice = input("Выберите действие (1/2/3): ").strip()

        if choice == "1":
            # Открыть сундук: может дать золото, но иногда наносит урон
            chance = random.random()
            if chance < 0.7:
                gain_gold = random.randint(5, 15)
                gold += gain_gold
                print(f"Получено {gain_gold} золота.")
            else:
                damage = random.randint(10, 25)
                health -= damage
                print(f"В сундуке была ловушка! Вы потеряли {damage} здоровья.")

        elif choice == "2":
            win_chance = random.random()
            if win_chance < 0.6:
                gain_gold = random.randint(10, 30)
                damage_taken = random.randint(5, 20)
                gold += gain_gold
                health -= damage_taken
                print(f"Победа над монстром! Получено {gain_gold} золота, но вы потеряли {damage_taken} здоровья.")
            else:
                damage_taken = random.randint(15, 35)
                health -= damage_taken
                print(f"Монстр оказался сильнее! Вы потеряли {damage_taken} здоровья и ничего не получили.")

        elif choice == "3":
            heal = random.randint(10, 25)
            health += heal
            print(f"Вы отдохнули и восстановили {heal} здоровья.")
        else:
            print("Неверный выбор. Попробуйте снова.")
            steps -= 1  
            continue

        print()  

   
    if gold >= 100:
        print("Победа!")
    else:
        print("Поражение")

    print(f"Игра закончилась за {steps} шагов.")


if __name__ == "__main__":
    play_dungeon()








