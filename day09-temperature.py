
# Celsius to Fahrenheit
def c_to_f(c):
    return c * 9 / 5 + 32

# Fahrenheit to Celsius
def f_to_c(f):
    return (f - 32) * 5 / 9

# Check whether temperature is hot
def is_hot(c):
    return c > 30

# Test conversion functions
print("100°C =", c_to_f(100), "°F")
print("50°F =", f_to_c(50), "°C")

# Get temperature from user
temp = float(input("Temperature in C: "))

# Convert Celsius to Fahrenheit
print(f"That is {c_to_f(temp)} °F")

# Check temperature
if is_hot(temp):
    print("It is hot today!")
else:
    print("It is not hot today.")
