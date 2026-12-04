
import turtle

# Named constants
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 600
TARGET_LLEFT_X = 100
TARGET_LLEFT_Y = 250
TARGET_WIDTH = 25
FORCE_FACTOR = 10
START_X = -200
START_Y = -200

# Set up the screen
turtle.setup(SCREEN_WIDTH, SCREEN_HEIGHT)

# Draw the target
turtle.hideturtle()
turtle.speed(0)
turtle.penup()
turtle.goto(TARGET_LLEFT_X, TARGET_LLEFT_Y)
turtle.pendown()

turtle.forward(TARGET_WIDTH)
turtle.left(90)
turtle.forward(TARGET_WIDTH)
turtle.left(90)
turtle.forward(TARGET_WIDTH)
turtle.left(90)
turtle.forward(TARGET_WIDTH)

# Move turtle to starting position
turtle.penup()
turtle.goto(START_X, START_Y)
turtle.setheading(0)
turtle.showturtle()
turtle.pendown()
turtle.speed(1)

# Input
angle = float(input("Enter the projectile angle: "))
force = float(input("Enter the launch force: "))

# Launch the turtle
distance = force * FORCE_FACTOR
turtle.setheading(angle)
turtle.forward(distance)

# Check whether the target was hit
if (turtle.xcor() >= TARGET_LLEFT_X and
    turtle.xcor() <= TARGET_LLEFT_X + TARGET_WIDTH and
    turtle.ycor() >= TARGET_LLEFT_Y and
    turtle.ycor() <= TARGET_LLEFT_Y + TARGET_WIDTH):

    print("Target hit!")

else:
    print("You missed the target!")

    # Provide hints based on the turtle position
    if turtle.xcor() > TARGET_LLEFT_X + TARGET_WIDTH:
        print("Try a greater angle.")

    if turtle.xcor() < TARGET_LLEFT_X:
        print("Try a lesser angle.")

    if turtle.ycor() > TARGET_LLEFT_Y + TARGET_WIDTH:
        print("Try lesser force.")

    if turtle.ycor() < TARGET_LLEFT_Y:
        print("Try more force.")

turtle.done()
