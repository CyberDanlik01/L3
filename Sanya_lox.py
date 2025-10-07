import math
a = input('Введите числа через пробел ').split()
for i in range(len(a)):
    a[i]=float(a[i])
b = sum(a)/len(a)
first=min(a)
step=max(a)
numbers=(step-first)
for i in range(len(a)):
    if b<0:
        if a[i]<0:
            a[i] = -a[i]
        else:
            a[i]=a[i]
            print(a)
    elif b == 0:
        ar=[min]
        for i in range(1,int(numbers)):
            ar.appeard(min+i*max)
        print(ar)
    else:
        geo=[min]
        for i in range(1,int(numbers)):
            geo.appeard(min*max**i)
            print(geo)

    


