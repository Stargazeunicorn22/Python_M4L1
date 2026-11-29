n = int(input("How many elements do you want in the tuple? "))
elements = []
for i in range(n):
    item = input(f"Enter element {i+1}: ")
    elements.append(item)

tup = tuple(elements)
print(type(tup))
print("Your tuple:", tup)
if tup == tup[::-1]:
    print("The tuple is a palindrome!")
else:
    print("The tuple isn't a palindrome!")