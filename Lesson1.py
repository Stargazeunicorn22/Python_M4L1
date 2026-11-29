a = ("Python", 42, 3.14, True)
print("1. Tuple with different Data types: ", a)

b = (10, 20, 30, 20, 40, 20)
print("2. Tuple of integers: ", b)

c = b + (9,)
print("3. New tuple after adding 9: ", c)

d = count_20 = c.count(20)
print("4., Occurences of 20 in the tuple: ", d)

e = c[1:5]
print("5. Sliced tuple [1:5]: ", e)