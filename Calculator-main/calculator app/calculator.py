import tkinter as tk

# ------------------ UI COLORS ------------------
COLOR_LIGHT_GRAY = "#D4D4D2"
COLOR_BLACK = "#1C1C1C"
COLOR_DARK_GRAY = "#505050"
COLOR_ORANGE = "#FF9500"
COLOR_WHITE = "white"

# ------------------ BUTTON LAYOUT ------------------
button_values = [
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "="]
]

# ------------------ APP STATE ------------------
expression = ""

# ------------------ FUNCTIONS ------------------
def update_display(value):
    label.config(text=value)


def clear_all():
    global expression
    expression = ""
    update_display("0")


def button_click(value):
    global expression

    if value == "AC":
        clear_all()

    elif value == "=":
        try:
            result = str(eval(expression.replace("×", "*").replace("÷", "/")))
            expression = result
            update_display(result)
        except:
            update_display("Error")
            expression = ""

    elif value == "+/-":
        if expression:
            if expression.startswith("-"):
                expression = expression[1:]
            else:
                expression = "-" + expression
            update_display(expression)

    elif value == "%":
        try:
            expression = str(float(expression) / 100)
            update_display(expression)
        except:
            update_display("Error")
            expression = ""

    else:
        if expression == "0":
            expression = value
        else:
            expression += value
        update_display(expression)


# ------------------ WINDOW SETUP ------------------
window = tk.Tk()
window.title("Calculator")
window.resizable(False, False)

frame = tk.Frame(window, bg=COLOR_BLACK)
frame.pack()

label = tk.Label(
    frame,
    text="0",
    font=("Arial", 45),
    bg=COLOR_BLACK,
    fg=COLOR_WHITE,
    anchor="e",
    width=10
)
label.grid(row=0, column=0, columnspan=4, sticky="nsew")


# ------------------ BUTTON CREATION ------------------
for r, row in enumerate(button_values):
    for c, val in enumerate(row):

        # special "0" button spans 2 columns
        if val == "0":
            btn = tk.Button(
                frame,
                text=val,
                font=("Arial", 20),
                bg=COLOR_DARK_GRAY,
                fg=COLOR_WHITE,
                command=lambda v=val: button_click(v)
            )
            btn.grid(row=r+1, column=c, columnspan=2, sticky="nsew")
            continue

        # colors
        if val in ["AC", "+/-", "%"]:
            bg, fg = COLOR_LIGHT_GRAY, COLOR_BLACK
        elif val in ["÷", "×", "-", "+", "="]:
            bg, fg = COLOR_ORANGE, COLOR_WHITE
        else:
            bg, fg = COLOR_DARK_GRAY, COLOR_WHITE

        btn = tk.Button(
            frame,
            text=val,
            font=("Arial", 20),
            bg=bg,
            fg=fg,
            command=lambda v=val: button_click(v)
        )

        btn.grid(row=r+1, column=c, sticky="nsew")


# ------------------ GRID CONFIG ------------------
for i in range(6):
    frame.rowconfigure(i, weight=1)

for i in range(4):
    frame.columnconfigure(i, weight=1)


# ------------------ CENTER WINDOW ------------------
window.update()
w = window.winfo_width()
h = window.winfo_height()
sw = window.winfo_screenwidth()
sh = window.winfo_screenheight()

x = (sw // 2) - (w // 2)
y = (sh // 2) - (h // 2)

window.geometry(f"{w}x{h}+{x}+{y}")


# ------------------ RUN ------------------
window.mainloop()