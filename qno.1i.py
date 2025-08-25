'''1. Write a program to input n numbers and store them in a list. Then perform the
 following operations: i) Using built in functions a. Find the maximum and minimum number
b. Sort the list in ascending order c. Remove duplicate elements'''
numbers=[]
n=int(input("How many numbers?"))
for i in range(n):
    num=int(input("Enter an integer:"))
    numbers.append(num)
print(numbers)
print("Maximum numbers:",max(numbers))
print("Minimum mnumbers:",min(numbers))
numbers.sort()
print("Ascending order list:",numbers)
print("New list:",set(numbers))




