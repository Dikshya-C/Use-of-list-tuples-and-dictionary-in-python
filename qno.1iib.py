'''1. Write a program to input n numbers and store them in a list. Then perform the following
operations:ii) without using built-in functions: b. Sort the list in ascending order '''

numbers=[]
n=int(input("How many numbers?"))
for i in range(n):
    num=int(input("Enter the number:"))
    numbers.append(num)
print(numbers)
a=len(numbers)
for i in range(0,a-1):
    for j in range(0,n-i-1):
        if numbers[j]>numbers[j+1]:
            numbers[j],numbers[j+1]=numbers[j+1],numbers[j]
print("Ascending order:",numbers)

        
      
      
    
      
      







