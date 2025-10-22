mem = ["Karthik","32","Sangeeta","30","Venkat","72","Radha","56","Adithya","16","mansi","14"]
set = list(map(lambda x:(mem[x],int (mem[x+1])),range(0,len(mem),2)))
adults = list(filter(lambda x:x[1] >= 18, set))
teens = list(filter(lambda x:x[1] < 18,set))
print("adult members:")
for name,age in adults:
    print(f"Name:{name}, age:{age}")
print("\nteen members:")
for name,age in teens:
    print(f"Name:{name},age:{age}")




