 #Розробіть графічний інтерфейс простого калькулятора. Запрограмуйте відповідні кнопки
 
 
import tkinter as tk

window = tk.Tk()
window.title("Калькулятор")

entry = tk.Entry(window, width=20, font=("Arial", 16), justify="right")
entry.grid(row=0, column=0, columnspan=4)


def press(symbol):
    entry.insert(tk.END, symbol)


def clear():
    entry.delete(0, tk.END)


def equals():
    try:
        result = eval(entry.get())
    except Exception:
        result = "Помилка"
    clear()
    entry.insert(0, str(result))


buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "+",
]

for i, b in enumerate(buttons):
    tk.Button(window, text=b, width=5, height=2,
              command=lambda s=b: press(s)).grid(row=1 + i // 4, column=i % 4)

tk.Button(window, text="=", width=5, height=2, command=equals).grid(row=4, column=3)
tk.Button(window, text="C", width=23, command=clear).grid(row=5, column=0, columnspan=4)

window.mainloop()
