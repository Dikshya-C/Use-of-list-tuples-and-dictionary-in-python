'''1. Write a program to input n numbers and store them in a list. Then perform the following
operations:ii) without using built-in functions: c. Remove duplicate elements'''
numbers=[]
n=int(input("How many numbers?"))
for i in range(n):
    num=int(input("Enter the number:"))
    numbers.append(num)
print(numbers)
uniq_el=[]
for i in numbers:
    if i not in uniq_el:
        uniq_el.append(i)
print(uniq_el)
