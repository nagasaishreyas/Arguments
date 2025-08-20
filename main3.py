def add(p, q):
    return p+q

def subtract(p, q):
    return p-q

def multiply(p, q):
    return p*q

def divide(p, q):
    return p/q


print("Please select a operation: ")
print("a, add")
print("b, subtract")
print("c, multiply")
print("d, divide")

choice = input("Please enter your choice (a/b/c/d)")

num1 =int("Please enter your first number: ")
num2 = int("Please enter your second number: ")


if choice == 'a':
    print(num1, "+", num2, "=", add(num1, num2))
elif choice == 'b':
    print(num1, "-", num2, "=", subtract(num1, num2))
elif choice == 'c':
    print(num1, "*", num2, "=", multiply(num1, num2))
elif choice == 'd':
    print(num1, "/", num2, "=", divide(num1, num2))
else:
    print("ERROR invalid input")