list1 = [1,2,3,6,8,9,12,24]
even_squares=[]
is_even = lambda x : x%2 ==0
for num in list1:
    if is_even(num):
        square = num ** 2
        even_squares.append(square)
        print(f"number:{num} , square:{square}")
print("\neven squares:",even_squares)