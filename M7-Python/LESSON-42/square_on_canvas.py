import turtle

# creating canvas
turtle.Screen().bgcolor("Yellow")

sc = turtle.Screen()
sc.setup(500, 600)

turtle.title("Welcome to Turtle Window")

# turtle object creation
board = turtle.Turtle()

# creating a square
for i in range(2):
	board.forward(100)
	board.left(120)

turtle.done()


