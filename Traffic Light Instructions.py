# Compare color with red, yellow and green.
# Use if, elif and else to return the matching instruction.

def traffic_light_instructions(color):
    if color == "red":
        return "Stop"
    elif color == "yellow":
        return "Wait"
    elif color == "green":
        return "Go"
    else:
        return "Invalid"
    
color=input('Color= ')
print(traffic_light_instructions(color)) 
