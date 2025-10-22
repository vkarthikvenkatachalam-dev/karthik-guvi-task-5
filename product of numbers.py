from functools import reduce
list1 = [1,25,125,225,325,555]
prod = reduce(lambda x,y:x*y,list1)
print("product of all numbers:",prod)