import turtle
t= turtle.Turtle()
t.speed(0)
t.width(2)

#flower
for i in range(36):
    t.color("red")
    t.circle(100,60)
    t.left(120)
    t.circle(100,60)
    t.left(170)

    #stem
    t.penup()
    t.goto(0,-100)
    t.setheading(-90)
    t.pendown()
    t.color("green")
    t.forward(200)

    turtle.done()