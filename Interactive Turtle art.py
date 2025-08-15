import turtle as t
import random

t.title("INTERACTIVE TURTLE ART")
t.bgcolor("black")
t.speed(0)
t.pensize(2)
t.hideturtle()
colors= ["red", "orange", "yellow", "green", "blue", "purple", "white", "cyan", "pink"]
# sq
def square(size):
    for _ in range(4):
        t.forward(size)
        t.right(90)
#colorful spiral
def spiral():
    t.clear()
    t.penup()
    t.goto(0,0)
    t.pendown()
    for i in range(50):
        t.pencolor(random.choice(colors))
        square(i*5)
        t.right(15)
#circle at mouse click
def circle(x,y):
    t.penup()
    t.goto(x, y - 50)  
    t.pendown()
    t.pencolor(random.choice(colors))
    t.circle(50)

# Change pen color randomly
def change_color():
    t.pencolor(random.choice(colors))

# Move turtle with arrow keys
def move_up():
    t.setheading(90)
    t.forward(20)

def move_down():
    t.setheading(270)
    t.forward(20)

def move_left():
    t.setheading(180)
    t.forward(20)

def move_right():
    t.setheading(0)
    t.forward(20)

# Lift or place pen
def pen_up():
    t.penup()

def pen_down():
    t.pendown()

# Clear screen
def clear_screen():
    t.clear()

# Exit program
def exit_program():
    t.bye()

t.getscreen().listen()
t.getscreen().onkeypress(move_up, "Up")
t.getscreen().onkeypress(move_down, "Down")
t.getscreen().onkeypress(move_left, "Left")
t.getscreen().onkeypress(move_right, "Right")
t.getscreen().onkeypress(change_color, "c")
t.getscreen().onkeypress(pen_up, "u")
t.getscreen().onkeypress(pen_down, "d")
t.getscreen().onkeypress(clear_screen, "x")
t.getscreen().onkeypress(exit_program, "q")
t.getscreen().onkeypress(spiral, "s")

# Mouse click draws circle
t.getscreen().onclick(circle)

spiral()  # Draw initial pattern
t.done()


