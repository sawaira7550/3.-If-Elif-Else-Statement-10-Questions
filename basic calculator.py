def calculator(a, b, operator):
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b == 0:
            return "Error: Division by zero"
        return a / b
    else:
        return "Invalid operator"
a=eval(input("Num1= "))
b=eval(input("Num2= "))
operator=input("Press +,/,*,- ")
print(calculator(a,b,operator))
