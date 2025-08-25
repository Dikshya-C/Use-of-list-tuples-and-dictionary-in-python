'''9. Create a set of random numbers. Add more numbers until the set has 10 unique
elements. Also, remove the smallest and largest element.'''
l=[]
import random
for i in range(10):
    l.append(random.randint(1,50))
print(l)
s=set(l)
print(s)
while len(s)<10:
    new_number=random.randint(1,50)
    s.add(new_number)
print(s)
s.remove(min(s))
s.remove(max(s))
print("New set:",s)






