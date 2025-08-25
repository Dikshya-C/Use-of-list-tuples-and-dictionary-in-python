'''8. Write a program to input two sets of student roll numbers: one who play cricket and
another who play football. Find:
a. Students who play both sports b. Students who play only one sportc. Students who 
 play neither (given a master list of all students)'''
T=[]
a=[]
b=[]
n=int(input("How many students are there in class:"))
for i in range(n):
    num=int(input("Enter the roll no.of all students:"))
    T.append(num)
s=set(T)
n=int(input("Enter the number of students who play cricket:"))
for i in range(n):
    num1=int(input("Enter the rollno. of the student who play cricket:"))
    a.append(num1)
s1=set(a)
print(s1)
n=int(input("Enter the number of student who play football:"))
for i in range(n):
    num2=int(input("Enter the number of student who play football:"))
    b.append(num2)
s2=set(b)
print(s2)
both=s1.intersection(s2)
print("Student who play both sport:",both)
onlyc=s1.symmetric_difference(s2)
print("Student who play only cricket",onlyc)
onlyf=s2.symmetric_difference(s1)
print("Student who only play football",onlyf)
neither=s-(s1|s2)
print("Student who play neither of sports:",neither)



    
    

