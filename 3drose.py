import turtle
import colorsys

screen = turtle.Screen()
screen.bgcolor("black")

t = turtle.Turtle()
t.speed(0)
t.width(2)

h = 0

for i in range(600):
    c = colorsys.hsv_to_rgb(h, 1, 1)
    h += 0.003

    t.pencolor(c)
    t.forward(i * 0.4)
    t.left(59)
    t.circle(i * 0.1, 60)

t.hideturtle()
turtle.done()