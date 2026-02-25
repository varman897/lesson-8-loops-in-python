

base = float(input("Enter base: "))
exponent = int(input("Enter exponent (non-negative integer): "))

result = 1

for i in range(exponent):
    result = result * base

print("Result:", result)