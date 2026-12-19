# Compare ch with the uppercase, lowercase and digit ranges.
# Use if, elif and else to return its category.

def classify_character(ch):
    if(ch>='A' and ch<='Z'):
        return 'Uppercase'
    elif(ch>='a' and ch<='z'):
        return 'Lowercase'
    elif(ch>='0' and ch<='9'):
        return 'Digit'
    else:
        return 'Special'
ch=input("Enter the Character: ")
print(classify_character(ch))
