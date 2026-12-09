# CMP 131 — Turtle Graphics Project 3
# Team name: CLUB
# Group members: Ayden Suarez
# Date:12/8
# House name and theme: THE CLUB HOUSE
#
# FILL IN THE BLANKS
# Replace EVERY ____ with a value, variable, or function name.
# For colors, replace ____ with a color name IN QUOTES.
# Example of a quoted color: "purple"
# This starter is intentionally incomplete. Fill the blanks before running.
# Keep the indentation. Read the assignment for sizes, angles, and positions.



# CMP 131 — Turtle Graphics Project 3
# Team name: Ruby's House Crew
# Group members: Add your names
# Date: December 8, 2026
# House name and theme: Ruby's Cozy Cottage - Red Theme

import turtle


# Draw a filled square for the house walls.
def draw_house(size, color):
    turtle.color(red)
    turtle.begin_fill()

    for side in range(4):
        turtle.forward(size)
        turtle.left(90)

    turtle.end_fill()
    turtle.penup()
    turtle.backward(size)
    turtle.right(90)
    turtle.forward(size)
    turtle.left(90)
    turtle.pendown()


# Draw a filled triangle for the roof.
def draw_roof(size, color):
    turtle.color(black)
    turtle.begin_fill()

    for side in range(3):
        turtle.forward(size)
        turtle.left(120)

    turtle.end_fill()
    turtle.penup()
    turtle.backward(size)
    turtle.right(120)
    turtle.forward(size)
    turtle.left(120)
    turtle.pendown()


# STAGE 1 — Choose the team's colors.
wall_color = "red"
roof_color = "darkred"
turtle.bgcolor("lightblue")
turtle.speed(3)

# STAGE 2 — Draw the house walls.
turtle.penup()
turtle.goto(-100, -100)
turtle.setheading(0)
turtle.pendown()
draw_house(150, wall_color)

# STAGE 3 — Draw the roof.
turtle.penup()
turtle.goto(-100, 50)
turtle.setheading(0)
turtle.pendown()
draw_roof(150, roof_color)

# STAGE 4 — Add a yellow sun.
turtle.penup()
turtle.goto(150, 130)
turtle.pendown()
turtle.color("yellow")
turtle.begin_fill()
turtle.circle(30)
turtle.end_fill()

# Write the house name.
turtle.penup()
turtle.goto(-90, -130)
turtle.color("black")
turtle.write("Ruby's Cozy Cottage", font=("Arial", 14, "bold"))

# Finish the drawing.
turtle.hideturtle()
turtle.done()
