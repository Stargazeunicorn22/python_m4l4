a = [1, 2, 3, 4]
b = [5, 6, 7, 8]
c = [2, 3, 4, 5]
d = list(map(lambda x, y: x+y, a, b))
square = list(map(lambda x: x** 2, c))
print("Add of two lists: ", d)
print("Square of numbers:", square)