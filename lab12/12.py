# Нарисуйте будь-яку кольорову картинку (будинок, комп'ютер, смайлик тощо).
 # Скористайтеся наприклад ресурсами:
# https://docs.python.org/3.3/library/turtle.html?highlight=turtle

import turtle

t = turtle.Turtle()
t.speed(0)
screen = turtle.Screen()
screen.bgcolor("lightblue")


def rect(x, y, w, h, color):
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()
    t.color("black", color)
    t.begin_fill()
    for _ in range(2):
        t.forward(w)
        t.left(90)
        t.forward(h)
        t.left(90)
    t.end_fill()


def triangle(x, y, size, color):
  
    t.penup()
    t.goto(x, y)
    t.setheading(0)
    t.pendown()
    t.color("black", color)
    t.begin_fill()
    for _ in range(3):
        t.forward(size)
        t.left(120)
    t.end_fill()


# Земля
rect(-400, -250, 800, 150, "green")

# Стіни будинку
rect(-100, -100, 200, 150, "khaki")

# Дах
triangle(-120, 50, 240, "red")

# Двері
rect(-25, -100, 50, 80, "brown")

# Вікна
rect(-80, -30, 45, 45, "lightblue")
rect(35, -30, 45, 45, "lightblue")

t.hideturtle()
turtle.done()
