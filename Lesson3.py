weather = (1, 0, 0, 0, 1, 1, 0)

sunny = 0
rainy = 0

for day in weather:
    if day == 1:
        rainy += 1
    else:
        sunny +=1

if rainy>sunny:
    print("Good Weahter? No it's likely to be Rainy.")
elif sunny>rainy:
    print("Good Weahter? Yes! it's likely to be Sunny.")
else:
    print("Good Weahter? Maybe... it's likely to be Rainy and Sunny (a tie).")