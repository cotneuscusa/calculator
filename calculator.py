import tkinter

button_values = [
    ["AC", "+/-", "%", "⌫"], 
    ["7", "8", "9", "÷"], 
    ["4", "5", "6", "×"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"],
    ["x²", "1/x", "|x|", "√"]
]

right_symbols = ["÷", "×", "-", "+", "^"]
top_symbols = ["AC", "+/-", "%"]
function_symbols = ["⌫", "x²", "1/x", "|x|", "√"]

row_count = len(button_values)
column_count = len(button_values[0])

color_light_gray = "#D4D4D2"
color_black = "#1C1C1C"
color_dark_gray = "#505050"
color_orange = "#FF9500"
color_white = "white"
color_function = "#2E8B57"
color_blue = "#007AFF"

window = tkinter.Tk()
window.title("Calculator")
window.resizable(False, False)

frame = tkinter.Frame(window)
label = tkinter.Label(frame, text="0", font=("Arial", 45),
                    background=color_black, foreground=color_white,
                    anchor="e", width=column_count)

label.grid(row=0, column=0, columnspan=column_count, sticky="we")

for row in range(row_count):
    for column in range(len(button_values[row])):
        value = button_values[row][column]

        button = tkinter.Button(
            frame,
            text=value,
            font=("Arial", 26),
            width=4,
            height=2,
            command=lambda value=value: button_clicked(value)
        )

        if value == "=":
            button.config(foreground=color_white, background=color_blue)
        elif value in function_symbols:
            button.config(foreground=color_white, background=color_function)
        elif value in right_symbols:
            button.config(foreground=color_white, background=color_orange)
        elif value in top_symbols:
            button.config(foreground=color_black, background=color_light_gray)
        else:
            button.config(foreground=color_white, background=color_dark_gray)

        button.grid(row=row+1, column=column, padx=0, pady=0)

frame.pack()

A = "0"
operator = None
B = None

def clear_all():
    global A, B, operator
    A = "0"
    operator = None
    B = None

def remove_zero_decimal(num):
    if num % 1 == 0:
        num = int(num)
    return str(num)

def button_clicked(value):
    global right_symbols, top_symbols, label, A, B, operator

    if value == "=":
        if A is not None and operator is not None:
            B = label["text"]
            numA = float(A)
            numB = float(B)

            if operator == "+":
                label["text"] = remove_zero_decimal(numA + numB)
            elif operator == "-":
                label["text"] = remove_zero_decimal(numA - numB)
            elif operator == "×":
                label["text"] = remove_zero_decimal(numA * numB)
            elif operator == "÷":
                if numB != 0:
                    label["text"] = remove_zero_decimal(numA / numB)
                else:
                    label["text"] = "Error"
            elif operator == "^":
                label["text"] = remove_zero_decimal(numA ** numB)

            clear_all()
        return

    if value in right_symbols:
        if operator is None:
            A = label["text"]
            label["text"] = "0"
            B = "0"
        operator = value

    elif value in top_symbols:
        if value == "AC":
            clear_all()
            label["text"] = "0"
        elif value == "+/-":
            result = float(label["text"]) * -1
            label["text"] = remove_zero_decimal(result)
        elif value == "%":
            result = float(label["text"]) / 100
            label["text"] = remove_zero_decimal(result)

    elif value == "√":
        try:
            num = float(label["text"])
            if num < 0:
                label["text"] = "Error"
            else:
                result = num ** 0.5
                label["text"] = remove_zero_decimal(result)
        except:
            label["text"] = "Error"

    elif value == "⌫":
        current = label["text"]
        if len(current) > 1:
            label["text"] = current[:-1]
        else:
            label["text"] = "0"

    elif value == "x²":
        num = float(label["text"])
        label["text"] = remove_zero_decimal(num ** 2)

    elif value == "1/x":
        num = float(label["text"])
        if num != 0:
            label["text"] = remove_zero_decimal(1 / num)
        else:
            label["text"] = "Error"

    elif value == "|x|":
        num = float(label["text"])
        label["text"] = remove_zero_decimal(abs(num))

    else:
        if value == ".":
            if value not in label["text"]:
                label["text"] += value
        elif value in "0123456789":
            if label["text"] == "0":
                label["text"] = value
            else:
                label["text"] += value

window.mainloop()