x = [1, 2, 3, 4]
y = ['a', 'b', 'c', 'd']

z = (list(zip(x, y)), list(zip(x, y[::-1])), dict(zip(x, y)))

print(x, y)
print(z[0])
print(z[1])
print(z[2])
