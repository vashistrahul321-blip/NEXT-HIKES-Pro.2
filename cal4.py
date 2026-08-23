import tkinter as tk
import math

def calculate():
    try:
        expression = entry.get()

        # Scientific functions
        expression = expression.replace("^", "**")
        expression = expression.replace("sqrt", "math.sqrt")
        expression = expression.replace("sin", "math.sin")
        expression = expression.replace("cos", "math.cos")
        expression = expression.replace("tan", "math.tan")
        expression = expression.replace("log", "math.log10")

        result = eval(expression)
        entry.delete(0, tk.END)
        entry.insert(0, str(result))

    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")


# Console
print("Scientific Calculator")
print("Example: 2+3, sqrt(25), sin(0), log(100)")


# GUI
root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("400x500")

entry = tk.Entry(root, font=("Arial", 22), justify="right")
entry.pack(fill="x", padx=10, pady=10)

buttons = [
    "7", "8", "9", "/", 
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "(", ")",
    "sqrt(", "sin(", "cos(", "tan(",
    "log(", "^", "C", "="
]

def button_click(value):
    if value == "C":
        entry.delete(0, tk.END)
    elif value == "=":
        calculate()
    else:
        entry.insert(tk.END, value)

frame = tk.Frame(root)
frame.pack()

for i, button in enumerate(buttons):
    tk.Button(
        frame,
        text=button,
        width=7,
        height=2,
        font=("Arial", 12),
        command=lambda x=button: button_click(x)
    ).grid(row=i // 4, column=i % 4, padx=3, pady=3)

root.mainloop()