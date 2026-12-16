#1
def unik(num):
    return set(num)
list = [1, 1, 3, 56, 4, 456, 56]
uniq = unik(list)
print(uniq)

#2
def ob(set1, set2):
    return set1.intersection(set2)
set1 = {1, 34, 3, 2}
set2 = {1, 345, 23, 2}
print(ob(set1, set2))

#3
def onion(set, sot):
    return set.union(sot)
set = {1, 3, 4}
sot = {2, 5, 6}
print(onion(set, sot))

#4
def dif(s, ss):
    return s.difference(ss)
s = {23, 33, 1, 4}
ss = {23, 4, 26, 2}
print(dif(s, ss))







