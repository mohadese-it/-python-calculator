

import tkinter as tk

# Create the main window
window = tk.Tk()
window.title("Python Calculator")
window.geometry("350x500")
window.configure(bg="#1E1E2E")
window.resizable(False, False)

# Display
display = tk.Entry(
    window,
    font=("Arial", 28),
    bg="#313244",
    fg="white",
    insertbackground="white",
    justify="right",
    bd=0
)
display.pack(padx=15, pady=25, ipady=20, fill="x")

# Button functions
def add_to_display(value):
    display.insert(tk.END, value)

def clear_display():
    display.delete(0, tk.END)

def delete_last():
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current[:-1])

def calculate():
    try:
        expression = display.get()

        result = eval(expression)

        display.delete(0, tk.END)
        display.insert(0, str(result))

    except ZeroDivisionError:
        display.delete(0, tk.END)
        display.insert(0, "Cannot divide by zero")

    except Exception:
        display.delete(0, tk.END)
        display.insert(0, "Error")

# Buttons layout
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["C", "0", "DEL", "+"],
    ["="]
]

# Button colors
number_color = "#45475A"
operator_color = "#89B4FA"
special_color = "#F38BA8"
equal_color = "#A6E3A1"

# Create buttons
button_frame = tk.Frame(window, bg="#1E1E2E")
button_frame.pack(expand=True, fill="both", padx=10, pady=10)

for row_index, row in enumerate(buttons):
    for col_index, value in enumerate(row):

        color = number_color

        if value in ["+", "-", "*", "/"]:
            color = operator_color
        elif value in ["C", "DEL"]:
            color = special_color
        elif value == "=":
            color = equal_color

        if value == "C":
            command = clear_display
        elif value == "DEL":
            command = delete_last
        elif value == "=":
            command = calculate
        else:
            command = lambda v=value: add_to_display(v)

        button = tk.Button(
            button_frame,
            text=value,
            font=("Arial", 18, "bold"),
            bg=color,
            fg="#1E1E2E",
            activebackground="#CDD6F4",
            bd=0,
            command=command
        )

        if value == "=":
            button.grid(
                row=row_index,
                column=0,
                columnspan=4,
                sticky="nsew",
                padx=5,
                pady=5
            )
        else:
            button.grid(
                row=row_index,
                column=col_index,
                sticky="nsew",
                padx=5,
                pady=5
            )

# Configure button sizes
for i in range(5):
    button_frame.rowconfigure(i, weight=1)

for i in range(4):
    button_frame.columnconfigure(i, weight=1)

# Run application
window.mainloop()
