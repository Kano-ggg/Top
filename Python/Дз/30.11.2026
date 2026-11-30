#1.Создайте функцию, которая принимает
#список и возвращает индекс минимального
#элемента
def minii(item):
    if not item:
        return None
    mini = 0
    for i in range(1, len(item)):
        if item [i] < item [mini]:
            mini = i
    return mini
print(minii([435, 34, 4, 76, 7]))

#2.Реализуйте функцию, которая принимает
#строку с числами, разделёнными
#пробелами, и возвращает строку с числами,
#отсортированными в порядке возрастания.

def sonum(inpstr):
    num = [int(i) for i in inpstr.split()]
    num.sort()
    resstr = ' '.join(map(str, num))
    return resstr
inpstr = '2 8 34 9 324 0'
print(sonum(inpstr))
