string = input("enter a input:")
is_number = lambda x: x.replace(".","",1).isdigit()
if is_number(string):
    print("value is number:",string)
    print("\nTrue")
else:
    print("value is not number:",string)
    print("\nFalse")

