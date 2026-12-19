# Compare temperature with 15 and 30.
# Use if, elif and else to return the correct category.

def classify_temperature(temperature):

    if (temperature<15):
        return 'Cold'
    elif(temperature>=15 and temperature<=30):
        return 'Warm'
    elif(temperature>30):
        return 'Hot' 
    else:
        return 'Try Again'
    
temperature= int(input("Enter the Temperature: "))
print(classify_temperature(temperature))
