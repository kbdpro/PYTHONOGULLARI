import random

print("1. Addition")
print("2. Subtraction")

opr = (int(input("Select The Operation: ")))

number1 = (int(input("Enter First Number: ")))
number2 = (int(input("Enter Second Number: ")))

if opr == 1:
    result = number1 + number2
else:
    result = number1 - number2

if random.randint(1,5) == 1:
    erased = random.randint(1, 5)
    result -= erased
    print(f"CHAOS EVENT {erased} of your result was erased from the universe .")

print("Result:", result)