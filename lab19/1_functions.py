import math
import turtle

turtle.setup(900, 700)
turtle.tracer(0)
t = turtle.Turtle()
t.hideturtle()


def axes(ox, oy, name):
    """Осі координат і підпис графіка."""
    t.color("black")
    t.penup()
    t.goto(ox - 140, oy)
    t.pendown()
    t.goto(ox + 140, oy)
    t.penup()
    t.goto(ox, oy - 140)
    t.pendown()
    t.goto(ox, oy + 140)
    t.penup()
    t.goto(ox - 130, oy + 145)
    t.write(name)


def draw(points, ox, oy, color="blue"):
    """Малює лінію по точках (точки поза рамкою пропускаємо)."""
    t.penup()
    t.color(color)
    for x, y in points:
        if abs(x) > 140 or abs(y) > 140:
            t.penup()
            continue
        t.goto(ox + x, oy + y)
        t.pendown()


# Кожна точка: (x, y) у пікселях = значення, помножені на масштаб
xs = [i / 100 for i in range(-300, 301)]
axes(-300, 150, "y = x²")
draw([(x * 40, x * x * 13) for x in xs], -300, 150)

xs = [i / 100 for i in range(-628, 629)]
axes(300, 150, "y = sin x (синій), cos x (червоний)")
draw([(x * 20, math.sin(x) * 100) for x in xs], 300, 150)
draw([(x * 20, math.cos(x) * 100) for x in xs], 300, 150, "red")

xs = [i / 100 for i in range(-200, 301)]
axes(-300, -150, "y = e^x")
draw([(x * 40, math.exp(x) * 6) for x in xs], -300, -150)

xs = [i / 100 for i in range(-314, 315)]
axes(300, -150, "Варіант 9: y = tg²(3x)")
draw([(x * 40, math.tan(3 * x) ** 2 * 5) for x in xs], 300, -150, "red")

turtle.update()
turtle.done()
