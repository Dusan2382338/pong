from field import Field, X_BORDER, Y_BORDER, LEFT_WALL, RIGHT_WALL
from ball import Ball
from turtle import Screen
from player import Player
from score import Score
import time

screen=Screen()
screen.tracer(0)
screen.bgcolor("black")
screen.setup(height=Y_BORDER, width=X_BORDER)
border=Field()
border.draw_border()
player1 = Player(1)
player1.color("red")
player2 = Player(2)
ball = Ball()
score1 = Score()
score2 = Score()

screen.onkeypress(key="w",fun=player1.move_up)
screen.onkeypress(key="s",fun=player1.move_down)
screen.onkeypress(key="Up",fun=player2.move_up)
screen.onkeypress(key="Down",fun=player2.move_down)
screen.listen()

# player2_movement_counter = 2
while True:
    screen.update()
    time.sleep(0.01)
    ball.go()
    ball.collision_check()

    # if player2_movement_counter % 2 == 0:
    #     player2.move_up()
    #     if player2.top.ycor() == Y_BORDER/2-40:
    #         player2_movement_counter += 1
    # elif player2_movement_counter % 2 == 1:
    #     player2.move_down()
    #     if player2.bottom.ycor() == -Y_BORDER/2+40:
    #         player2_movement_counter -= 1

    for i in range (0, len(player2.segments)):
        if ball.distance(player2.segments[i]) < 10:
            ball.goto(y=round(ball.ycor()), x = round(ball.xcor())-5)
            print("Ping\n")
            ball.new_x *= -1
    for i in range (0, len(player1.segments)):
        if ball.distance(player1.segments[i]) < 10:
            ball.goto(y=round(ball.ycor()), x = round(ball.xcor())+5)
            print("Pong\n")
            ball.new_x *= -1

    if ball.xcor() > RIGHT_WALL+40:
        player1.score += 1
        ball.restart()

    if ball.xcor() < LEFT_WALL-40:
        player2.score += 1
        ball.restart()
    score1.write_score_p1(player1.score)
    score2.write_score_p2(player2.score)
