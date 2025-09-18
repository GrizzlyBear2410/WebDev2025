def highest():
    n= int(input())
    counter= 0

    number = int(input())
    highest = number
    counter += 1

    while counter < n:
        number = int(input())
        if number > highest:
            highest = number
        counter += 1
    print(highest)


def lowest():
    n= int(input())
    counter= 0

    number = int(input())
    lowest = number
    counter += 1

    while counter < n:
        number = int(input())
        if number < lowest:
            lowest = number
        counter += 1
    print(lowest)

def average():
    n= int(input())
    sum= 0
    counter= 0
    while counter < n:
        number= int(input())
        sum= number+sum
        counter += 1
    average=sum/n
    print(average)

highest()
lowest()
average()
