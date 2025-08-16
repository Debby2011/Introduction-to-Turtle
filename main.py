import turtle
turtle.Screen().bgcolor("red")

sc=turtle.Screen()
sc.setup(400,300)
turtle.title("Welcome to Turtle")

board=turtle.Turtle()

for i in range(5):
    board.forward(100)
    board.left(72)
    i+=1
turtle.done()    