from turtle import *
# Target Area
target_x = 50
target_y = 40
target_range = 20   # How close they need to be

# Function to Check Hit (returns a boolean)
def hit_target(x, y):
    return abs(x - target_x) < target_range and abs(y - target_y) < target_range

# write you

#Welcome Print Statements 
print("Tracy's Treasure Hunt! ")
print("Can you find the gold doubloon!?")
print("---")

xAttempt= int(input("Enter an  X coordinate that you would want the turtle to go \n>"))
yAttempt= int(input("Enter an  Y coordinate that you would want the turtle to go \n>"))

penup()
goto(xAttempt,yAttempt)


if hit_target(xAttempt,yAttempt):
    print ("You Hit!, Good Job")
    pendown()
    color("Green")
    begin_fill()
    circle(20)
    end_fill()
    hideturtle()


else:

    print("You Miss!, it was at",target_x,target_range)
    pendown()
    color("Red")
    begin_fill()
    circle(20)
    end_fill()


    penup()
    goto(target_x,target_y)
    pendown()
    color("green")
    begin_fill()
    circle(20)
    end_fill()
    hideturtle()


    



done()