from turtle import Turtle
from field import X_BORDER, Y_BORDER

PADDLE_SIZE = 6

class Player(Turtle):
    def __init__(self, x):
        super().__init__()
        self.score = 0
        self.speed(0)
        self.segments = []
        self.spawn_player(x)
        self.top = self.segments[0]
        self.bottom = self.segments[-1]

    def spawn_player(self,x):
        if x == 1:
            for i in range(PADDLE_SIZE):
                segment = Turtle()
                segment.penup()
                segment.color("red")
                segment.shape("square")
                segment.goto(x=-X_BORDER/2+40, y=PADDLE_SIZE/2*20-i*20)
                self.segments.append(segment)
        elif x == 2:
            for i in range(PADDLE_SIZE):
                segment = Turtle()
                segment.penup()
                segment.color("blue")
                segment.shape("square")
                segment.goto(x=X_BORDER/2-40, y=PADDLE_SIZE/2*20-i*20)
                self.segments.append(segment)

    def move_up(self):
        if self.top.ycor() <= Y_BORDER/2-40:
            for i in range(len(self.segments)):
                self.segments[i].setheading(90)
                self.segments[i].forward(20)

    def move_down(self):
        if self.bottom.ycor() >= -Y_BORDER/2+40:
            for i in range(len(self.segments)):
                self.segments[i].setheading(270)
                self.segments[i].forward(20)
