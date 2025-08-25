'''5. Write a Python function that accepts a list and returns a new list containing only the
elements at even indexes and those that are prime numbers.'''
import math
list=[]
n=int(input("How many numbers?"))
for i in range(n):
    num=int(input('Enter the numbers:'))
    list.append(num)
print(list)
print(list[0:n:2])
for i in list:
    if i<= 1:
        list.remove(i)
    if i%2==0:
        list.remove(i)
    for a in range(3, int(math.sqrt(num)) + 1, 2):
        if i%a==0:
             list.remove(i)
print(list)
            
    
      
          


      
      











      











if num <= 1:
        return False  # Numbers less than or equal to 1 are not prime
    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0:
            return False  # Found a divisor, so it's not prime
    return True  # No divisors found, so it's prime





