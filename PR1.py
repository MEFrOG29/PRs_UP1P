import random

#Task1

'''a = int(input("Введите a: "))
b = int(input("Введите b: "))
print(f"a + b = {a + b}")
print(f"a - b = {a - b}")
print(f"a * b = {a * b}")
print(f"a / b = {a / b}")
print(f"a // b = {a // b}")
print(f"a % b = {a % b}")
print(f"a ** b = {a ** b}")

if(a > b):
    print(f"max: {a}")
    print(f"min: {b}")
else:
    print(f"max: {b}")
    print(f"min: {a}")'''

#Task2
'''a = int(input("Введите a: "))
b = int(input("Введите b: "))
print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b}")
print(f"{a} // {b} = {a // b}")
print(f"{a} % {b} = {a % b}")
print(f"{a} ** {b} = {a ** b}")'''

#Task3
'''a = int(input("Введите a: "))
b = int(input("Введите b: "))

print(round((random.uniform(a, b)), 2))'''

#Task4
'''a = int(input("Введите a: "))
print(a)
print(bin(a))
print(oct(a))
print(hex(a))

print("{:d}".format(a))
print("{:b}".format(a))
print("{:o}".format(a))
print("{:x}".format(a))'''

#Task5
'''a = float(input("Введите a: "))
N = int(input("Введите до скольки знаков округляем: "))
print(round(a,N))
print("{:.3f}".format(a))'''

#Task6
'''year = int(input("Введите год: "))
isLeapYear = False

if(year % 4 == 0 and year % 100 != 0):
    isLeapYear = True
elif(year % 400 == 0):
    isLeapYear = True
else:
    isLeapYear = False

print(isLeapYear)'''

#Task7
'''a = int(input("Введите a: "))
b = int(input("Введите b: "))
a,b = b,a

print(a)
print(b)'''

#Task8
'''sec = int(input("введите кол-во секунд с начала суток: "))
secInDay = 86_400
secInHour = 3600
secInMinute = 60

if(sec > secInDay):
    sec -= secInDay
hours = sec // secInHour
minutes = (sec-secInHour*hours) // secInMinute
sec = (sec-secInHour*hours) % secInMinute

print(f"{hours:02}:{minutes:02}:{sec:02}")'''