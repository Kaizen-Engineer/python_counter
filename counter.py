import tkinter as tk


root = tk.Tk()
root.title("Counter")
root.geometry("300x200")

counter_var=tk.IntVar(value=0)
label=tk.Label(root, textvariable=counter_var, font=("Arial", 50))
label.pack()

def increase_count(event):
    current_value=counter_var.get()
    counter_var.set(current_value+1)

root.bind("<space>", increase_count)

root.focus_set()
root.mainloop()