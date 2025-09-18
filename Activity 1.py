a= int(input())
b= int(input())
c= int(input())
d= int(input())
e= int(input())


numbers = [a,b,c,d,e]

print(numbers)

if a>b and a>c and a>d and a>e:
    print(a," Is the highest")
elif b>a and b>c and b>d and b>e:
    print(b," Is the highest")
elif c>b and c>a and c>d and c>e:
    print(c," Is the highest")
elif d>c and d>a and d>b and d>e:
    print(d," Is the highest")
else:
    print(e," Is the highest")