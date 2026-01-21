import time
from turtle import Turtle, Screen
from paddle import Paddle
from ball import Ball
from scoreboard import ScoreBoard


screen = Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.title("Pong Game")
screen.tracer(0)

r_paddle = Paddle((370, 0))
l_paddle = Paddle((-370, 0))

ball = Ball()
score = ScoreBoard()

screen.listen()
screen.onkey(r_paddle.go_up, "Up")
screen.onkey(r_paddle.go_down, "Down")
screen.onkey(l_paddle.go_up, "w")
screen.onkey(l_paddle.go_down, "s")

is_game_on = True
sleeptime = 0.1

while is_game_on:
    time.sleep(sleeptime)
    screen.update()
    ball.move()

    #detecting the collision on the wall
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    #deteting the collision in the right paddle
    if ball.distance(r_paddle) < 50 and ball.xcor() > 340:
        ball.bounce_x()
        score.r_score_increase()
        sleeptime -= 0.006
        time.sleep(sleeptime)

    #deteting the collision in the right paddle
    if ball.distance(l_paddle) < 50 and ball.xcor() < -340:
        ball.bounce_x()
        score.l_score_increase()
        sleeptime -= 0.006
        time.sleep(sleeptime)

    #detecting R paddle miss
    if ball.xcor() > 380:
        ball.reset_position()
        sleeptime = 0.1

    #detecting L paddle miss
    if ball.xcor() < -380:
        ball.reset_position()
        sleeptime = 0.1

screen.exitonclick()
