def f(x):
    return -(x-5)**2 + 25

x = 0

while True:
    if f(x+1) > f(x):
        x += 1
    elif f(x-1) > f(x):
        x -= 1
    else:
        break

print("Best X:", x)
print("Maximum Value:", f(x))
