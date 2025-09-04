a= [1, 2, 3, 4, 5, 6]

#增
print(a)
a+=[7,9]
print(a)
a.insert(5,10)
print(a[1:3],a[1:6:2],a[::-1])

print()
#删
a.pop(2)
del a[1:3]
a.remove(10)
print(a)
print()
#改
a[0]=100
a[3:5]=[200,300]
print(a,a[-1])

#func
for i in a:
    print(a.index(i))

print()

a.sort()
print(a)
a.reverse()
print(a)
print()

#二维
martix=[[1,2,3],[4,5,6],[7,8,9]]
print(martix)

for row in martix:
    for elem in row:
        print(elem,end=" ")

rows, cols = 3, 3
matrix = [[0 for _ in range(cols)] for _ in range(rows)]
print(matrix)