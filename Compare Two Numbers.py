# Compare the first number with the second number.
# Use if, elif, and else to return Greater, Smaller, or Equal.

def compare_two_numbers(a, b):
    if(a==b):
        return "Equal"
    elif(a<b):
        return "Smaller"
    else:
        return "Greater"
a=int(input("Enter the First Number: "))
b=int(input("Enter the Second Number: "))
print(compare_two_numbers(a,b))
