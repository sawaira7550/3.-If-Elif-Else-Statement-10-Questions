# Match day with the weekday number from 1 to 7.
# Use if, elif and else to return the full weekday name.

def find_day_of_week(day):
    # Write your code here
    if(day==1):
        return 'Monday'
    elif(day==2):
        return'Tuesday'
    elif(day==3):
        return'Wednesday'
    elif(day==4):
        return 'Thursday'
    elif (day==5):
        return 'Friday'
    elif(day==6):
        return 'Saturday'
    elif(day==7):
        return 'Sunday'
    else:
        return 'Invalid. Enter number between 1-7'

day=int(input("Enter the number: "))
print(find_day_of_week(day))
