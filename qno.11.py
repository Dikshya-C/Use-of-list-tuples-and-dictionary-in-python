'''11. Given a list of numbers with duplicates, use a set to remove the duplicates. Then,
convert it back to a sorted list and display the result.'''
l=[1,2,2,5,4,1,5,3,7,0]
s=set(l)
d=list(s)
d.sort()
print("sorted list:",d)


