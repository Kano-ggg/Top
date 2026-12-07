#Задание 1
def bg():
    print("""“Don't let the noise of others' opinions
drown out your own inner voice.”
                                     Steve Jobs""")
bg()


#Задание 2
def nums(num1, num2):
    start=min(num1, num2)
    end=max(num1, num2)
    for i in range(start + 1, end):
        if not i % 2 == 0:
            print(i, end=" ")
nums(7, 19)


#Задание 3
def kv(side, simvol, isis):
    if isis == True:
        print(simvol * side)
    else:
        for i in range(side):
            print(simvol)
kv(4, "*", True)
print()
kv(4, "&", False)



#Задание 4
def rr(a, b, c, d):
    return max(a, b, c, d)
print(rr(23, 4, 2, 5))


#Задание 5
def summ(n, k):
    sum = 0
    for i in range(n, k):
        sum = sum + i
    return sum
print(summ(2, 7))


#Задание 6
def prost(num):
    if num < 2:
        return False
    for i in range(2, num):
        if num % 2 == 0:
            return False
    return True
print(prost(7))
print(prost(10))


#Задание 7
def lucky(num):
    s = str(num)
    if len(s) != 6:
        return False
    sum1 = int(s[0]) + int(s[1]) + int(s[2]) 
    sum2 = int(s[3]) + int(s[4]) + int(s[5]) 
    return sum1 == sum2
print(lucky(123321))
