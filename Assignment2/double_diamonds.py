
import turtle

# Named constants
SIDE_LENGTH = 100
TURN_ANGLE = 90

# Set up the turtle
turtle.pensize(3)
turtle.color("blue")
turtle.speed(3)

# Draw the first diamond
turtle.setheading(135)
turtle.forward(SIDE_LENGTH)
turtle.left(TURN_ANGLE)
turtle.forward(SIDE_LENGTH)
turtle.left(TURN_ANGLE)
turtle.forward(SIDE_LENGTH)
turtle.left(TURN_ANGLE)
turtle.forward(SIDE_LENGTH)

# Draw the second diamond
turtle.setheading(45)
turtle.forward(SIDE_LENGTH)
turtle.right(TURN_ANGLE)
turtle.forward(SIDE_LENGTH)
turtle.right(TURN_ANGLE)
turtle.forward(SIDE_LENGTH)
turtle.right(TURN_ANGLE)
turtle.forward(SIDE_LENGTH)

# Finish the drawing
turtle.hideturtle()
turtle.done()
