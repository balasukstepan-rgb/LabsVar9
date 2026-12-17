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


def polar(f, a, b, k):
    """Точки кривої r = f(φ), φ від a до b, k - масштаб."""
    ps = [a + (b - a) * i / 1000 for i in range(1001)]
    return [(f(p) * k * math.cos(p), f(p) * k * math.sin(p)) for p in ps]


# Варіант 9 (r = 8·cos 3φ) містить тригонометрію, тому беремо прості функції
axes(-300, 0, "r = 7φ")
draw(polar(lambda p: 7 * p, 0, 4 * math.pi, 1.5), -300, 0)

axes(0, 0, "r = 12/φ")
draw(polar(lambda p: 12 / p, 0.5, 6 * math.pi, 5), 0, 0, "red")

axes(300, 0, "r = 7")
draw(polar(lambda p: 7, 0, 2 * math.pi, 18), 300, 0, "green")

turtle.update()
turtle.done()
