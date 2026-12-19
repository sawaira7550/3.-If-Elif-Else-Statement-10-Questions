# Check the grade boundaries from highest to lowest.
# Use if, elif and else to return A, B, C, D or F.

def calculate_student_grade(marks):
    if(marks<=100 and marks>=90):
        return "A"
    elif(marks>=75 and marks<=89):
        return "B"
    elif(marks>=60 and marks<=74):
        return "C"
    elif( marks>=35 and marks<=59): 
        return "D"
    elif (marks>=0 and marks<=34):
        return 'F'
    else:
        return "Enter marks in range of 1- 100"

marks=int(input("Enter the Marks:"))
print(calculate_student_grade(marks))
