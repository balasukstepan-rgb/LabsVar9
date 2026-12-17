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


ts = [i * 2 * math.pi / 1000 for i in range(1001)]          # t від 0 до 2π
ts3 = [i * 6 * math.pi / 1000 for i in range(1001)]         # t від 0 до 6π
ps = [-1.5 + 3 * i / 1000 for i in range(1001)]             # φ від -1.5 до 1.5

axes(-300, 150, "Кардіоїда")
draw([(40 * (2 * math.cos(t_) - math.cos(2 * t_)),
       40 * (2 * math.sin(t_) - math.sin(2 * t_))) for t_ in ts], -300, 150, "red")

axes(300, 150, "Епіциклоїда")
draw([(18 * (6 * math.cos(t_) - math.cos(6 * t_)),
       18 * (6 * math.sin(t_) - math.sin(6 * t_))) for t_ in ts], 300, 150, "purple")

axes(-300, -150, "Епітрохоїда")
draw([(10 * (8 * math.cos(t_) - 5 * math.cos(8 / 3 * t_)),
       10 * (8 * math.sin(t_) - 5 * math.sin(8 / 3 * t_))) for t_ in ts3], -300, -150, "green")

# Конхоїда Нікомеда: x = a ± b·cos φ, y = a·tg φ ± b·sin φ (a = 2, b = 3)
axes(300, -150, "Конхоїда Нікомеда")
draw([(20 * (2 + 3 * math.cos(p)), 20 * (2 * math.tan(p) + 3 * math.sin(p))) for p in ps], 300, -150)
draw([(20 * (2 - 3 * math.cos(p)), 20 * (2 * math.tan(p) - 3 * math.sin(p))) for p in ps], 300, -150, "orange")

turtle.update()
turtle.done()
