import tkinter as tk

def click(button_text):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(button_text))

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# window
window = tk.Tk()
window.title("Calculator App")
window.geometry("300x400")

# display
entry = tk.Entry(window, width=20, font=("Arial", 20))
entry.pack(pady=20)

# buttons
buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", "C", "=", "+"
]

frame = tk.Frame(window)
frame.pack()

row = 0
col = 0

for btn in buttons:
    def cmd(x=btn):
        if x == "C":
            clear()
        elif x == "=":
            calculate()
        else:
            click(x)

    b = tk.Button(frame, text=btn, width=5, height=2, command=cmd)
    b.grid(row=row, column=col)

    col += 1
    if col > 3:
        col = 0
        row += 1

window.mainloop()