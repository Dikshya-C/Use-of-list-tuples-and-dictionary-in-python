'''2. Given two lists of integers, write a program to merge them into a single list and then
remove the elements that are common in both.'''
l1=[1,2,3,5,8,4]
l2=[0,6,1,2,9,7]
s1=set(l1)
s2=set(l2)
print("Merged list:",list(s1|s2))
print("Uniq_list:",list((s1-s2)|(s2-s1)))
