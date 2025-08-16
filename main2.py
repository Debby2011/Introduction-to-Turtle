import turtle
screen=turtle.Screen()
screen.bgcolor("purple")
start=turtle.Turtle()
start.color("black")
start.speed(2)
start.begin_fill()
for _ in range(5):
    start.forward(100)
    start.right(144)
start.end_fill()    
turtle.done()    
