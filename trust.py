num = int(input("Enter a number: "))

odd_under = [x for x in range(num) if x % 2 != 0]
odd_inclusive = [x for x in range(num + 1) if x % 2 != 0]

print("Odd numbers under input:", odd_under)
print("Odd numbers up to input:", odd_inclusive)

fruits = ["apple", "banana", "cherry", "mango"]
capitalized_fruits = [fruit.capitalize() for fruit in fruits]

print("Updated fruits:", capitalized_fruits)
