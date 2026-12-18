# Compare age with the group boundaries in order.
# Use if, elif and else to return the group name.

def classify_age_group(age):
    if(age==0 or age<=12):
        return "Child"
    elif(age==13 or age<=17):
        return "Teenager"

    elif(age==18 or age<=59):
        return "Adult"
    else:
        return "Senior"
age=int(input("Enter the age: "))
print(classify_age_group(age))
    
