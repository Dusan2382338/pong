from turtle import Turtle, Screen

X_BORDER = 900
Y_BORDER = 600
RIGHT_WALL = X_BORDER / 2 - 40
LEFT_WALL = -X_BORDER / 2 + 40
TOP_WALL = Y_BORDER / 2 - 40
BOT_WALL = -Y_BORDER / 2 + 40

class GameField(Turtle):
    def __init__(self):
        super().__init__()
        self.screen = Screen()
        self.screen.tracer(0)
        self.screen.bgcolor("black")
        self.screen.screensize(canvheight=Y_BORDER, canvwidth=X_BORDER)

class Field(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.shape("square")

    def draw_border(self, height=Y_BORDER / 2 - 20, width=X_BORDER / 2 - 20):
        self.hideturtle()
        self.penup()
        self.goto(x=width, y=height)
        self.pencolor("white")
        self.pendown()
        self.goto(x=width, y=-height)
        self.goto(x=-width, y=-height)
        self.goto(x=-width, y=height)
        self.goto(x=width, y=height)
        self.goto(x=0, y=height)
        for distance in range(80):
            self.setheading(270)
            if distance % 2 == 0:
                self.pendown()
            else:
                self.penup()
            self.forward(height / 40)
