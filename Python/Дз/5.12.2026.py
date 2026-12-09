#Задание 1
#Напишите функцию, которая отображает на экран
#форматированный текст, указанный ниже:
#“Don't compare yourself with anyone in this world…
#if you do so, you are insulting yourself.”
#Bill Gates
def bg():
    print(""""Don 't compare yourself with anyone in this world.
if you do so, you are insulting yourself."
                                     Bill Gates""")
bg()

#Задание 2
#Напишите функцию, которая принимает два числа
#в качестве параметра и отображает все четные числа
#между ними.

def nums(num1, num2):
    start=min(num1, num2)
    end=max(num1, num2)
    for i in range(start+1, end):
        if i%2==0:
            print(i, end=" ")
nums(5, 15)


#Задание 3
#Напишите функцию, которая отображает пустой или
#заполненный квадрат из некоторого символа. Функция
#принимает в качестве параметров: длину стороны квадрата, символ и переменную логического типа:
#■ если она равна True, квадрат заполненный;
#■ если False, квадрат пустой.
def kv(side, simvol, isis):
    for i in range(side):
        if isis or i==0 or i==side-1:
            print(simvol * side)
        else:
            print(simvol + " " * (side-2)+simvol)
kv(4, "*", True)
print()
kv(4, "&", False)


#Задание 4
#Напишитефункцию, которая возвращаетминимальное
#из пяти чисел. Числа передаются в качестве параметров.
def find(a, b, c, d, e):
    return min(a,b,c,d,e)

res=find(10,5,69,4,-69)
print(res)

#Задание 5
#Напишите функцию, которая возвращает произведение чисел в указанном диапазоне. Границы диапазона
#передаются в качестве параметров. Если границы диапанижняя граница), их нужно поменять местами.
def proiz(start, end):
    if start>end:
        start,end = end, start

    result = 1
    for i in range(start, end+1):
        result *=i
    return result
print(proiz(2,5))
print(proiz(5,2))



#Задание 6
#Напишите функцию, которая считает количество
#цифр в числе. Число передаётся в качестве параметра. Из
#функции нужно вернуть полученное количество цифр.
#Например, если передали 3456, количество цифр будет 4.
def col_chis(num):
    if num==0:
        return 1
    num=abs(num)
    col=0
    while num>0:
        num//=10
        col+=1
    return col
print(col_chis(3456))

#Задание 7
#Напишите функцию, которая проверяет является ли
#число палиндромом. Число передаётся в качестве параметра. Если число палиндром нужно вернуть из функции
#true, иначе false.
#«Палиндром» — это число, у которого первая часть
#цифр равна второй перевернутой части цифр. Например,
#123321—палиндром(первая часть 123, вторая 321, которая
#после переворота становится 123), 546645 — палиндром,
#а 421987 — не палиндром. 
def palind(num):
    if num<0:
        return False
    orig=num
    revers=0
    while num > 0:
        dig=num%10
        revers=revers*10+dig
        num //= 10
    return orig == revers
print(palind(123321))
print(palind(421987))
