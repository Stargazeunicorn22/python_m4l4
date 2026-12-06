mydict = {str(x): x**2 for x in [1, 2, 3, 4, 5]}
print(mydict)

def square(n):
    return n*n

numbers = (1, 2, 3, 4)
result = map(square, numbers)
print(list(result))

print("")

name = ['Manjeet', 'Nikhil', 'Shambhavi', 'Astha']
roll = [4, 1, 3, 2]
mapped = zip(name, roll)
print(list(mapped))