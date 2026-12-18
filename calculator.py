def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiplication(a,b):
    return a*b

def division(a,b):
    if(b==0):
        return "Cannot divide by zero"
    return a/b

print ("simple calculator")

print("choose operation to perform:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter choice: "))

a=float(input("Enter a: "))
b=float(input("Enter b: "))

if choice == 1:
    print("Result:", add(a,b))
elif choice == 2:
    print("Result:", subtract(a,b))
elif choice == 3:
    print("Result:", multiplication(a,b))
elif choice == 4:
    print("Result:", division(a,b))
else:
    print("Invalid input")
