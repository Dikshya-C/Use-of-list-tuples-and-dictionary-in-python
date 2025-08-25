'''1. Write a program to input n numbers and store them in a list. Then perform the following
operations:ii) without using built-in functions: a. Find the maximum and minimum number'''
numbers=[]
n=int(input("Enter how many numbers?"))
for i in range(n):
    num=int(input("Enter the numbers:"))
    numbers.append(num)
print(numbers)
min=numbers[0]
for a in numbers:
    if a<min:
        min=a
print(f"Minimum number:",{min})
max=numbers[0]
for a in numbers:
    if a>max:
        max=a
print(f"Maximum number:",{max})

      














