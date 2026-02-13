from turtle import Turtle
from field import TOP_WALL, BOT_WALL, LEFT_WALL, RIGHT_WALL

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.color("yellow")
        self.speed(0)
        self.shape("circle")
        self.penup()
        self.new_x = -5
        self.new_y = -5

    def go(self):
        self.goto(x=self.xcor()+self.new_x, y=self.ycor()+self.new_y)

    def collision_check(self):
        if self.ycor() > TOP_WALL or self.ycor() < BOT_WALL:
            self.new_y *= -1

    def restart(self):
        self.goto(0,0)
        self.new_x = -5
        self.new_y = -5
