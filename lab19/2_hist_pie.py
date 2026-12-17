import turtle

# ===== ДАНІ  =====
girls, boys = 4, 3                                  # дівчата / хлопці
years = [2001, 2008, 2007]                           # роки народження
years_count = [2, 2, 3]                             # скільки студентів народилось у кожному
rivne, ukraine = 1200, 25000                         # вилікувані: Рівне / вся Україна
# ===================================================

turtle.setup(1000, 700)
turtle.tracer(0)
t = turtle.Turtle()
t.hideturtle()
COLORS = ["hotpink", "steelblue", "seagreen"]


def bars(x0, y0, names, values):
    """Гістограма: стовпчики з початком у точці (x0, y0)."""
    for i, v in enumerate(values):
        h = v / max(values) * 150
        x = x0 + i * 60
        t.penup()
        t.goto(x, y0)
        t.setheading(0)
        t.color(COLORS[i])
        t.begin_fill()
        for side in (40, h, 40, h):
            t.forward(side)
            t.left(90)
        t.end_fill()
        t.color("black")
        t.goto(x, y0 - 15)
        t.write(names[i])
        t.goto(x, y0 + h + 3)
        t.write(v)


def pie(cx, cy, names, values):
    """Кругова діаграма з відсотками."""
    total = sum(values)
    angle = 0
    for i, v in enumerate(values):
        part = v / total * 360
        t.penup()
        t.goto(cx, cy)
        t.setheading(angle)
        t.color(COLORS[i])
        t.pendown()
        t.begin_fill()
        t.forward(70)
        t.left(90)
        t.circle(70, part)
        t.goto(cx, cy)
        t.end_fill()
        t.penup()
        t.color("black")
        t.goto(cx - 50, cy - 85 - i * 15)
        t.write(f"{names[i]}: {v / total * 100:.1f}%")
        angle += part


def show(cx, title, names, values):
    t.penup()
    t.goto(cx - 60, 270)
    t.write(title)
    bars(cx - 70, 80, names, values)
    pie(cx, -90, names, values)


show(-330, "Дівчата та хлопці", ["Дівчата", "Хлопці"], [girls, boys])
show(0, "Рік народження", [str(y) for y in years], years_count)
show(330, "COVID-19 (28.04)", ["Рівне", "Решта України"], [rivne, ukraine - rivne])

turtle.update()
turtle.done()
