'''6. Write a program to create a tuple of n numbers, then find:a. The average of the numbers
b. The median.c.The mode'''
list=[]
n=int(input("Enter how many number?"))
for i in range(n):
    num=int(input("Enter the number:"))
    list.append(num)
    tup=tuple(list)
print(tup)
Avg_num=sum(tup)/len(tup)
print("Average:",Avg_num)
for i in list:
    list.sort()
print(list)
if i%2==1:
    print("median=",list[n//2])
else:
    middle1 = list[n // 2 - 1]
    middle2 = list[n // 2]
    print("median =", (middle1 + middle2) / 2)

    























































