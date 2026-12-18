def classify_number(n):
    if(n==0):
        return "Zero"
    elif(n<0):
        return "Negative"
    else:
        return "Positive"
n=int(input("Enter the Number: "))
print(classify_number(n))
