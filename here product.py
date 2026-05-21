import tkinter as tk

def multiply():
    num1 = float(entry1.get())
    num2 = float(entry2.get())
    result = num1 * num2
    label_result.config(text=result)

root = tk.Tk()


entry1 = tk.Entry(root)
entry1.pack()

entry2 = tk.Entry(root)
entry2.pack()

btn = tk.Button(root, text="Multiply", command=multiply)
btn.pack()

label_result = tk.Label(root, text="Result")
label_result.pack()

root.mainloop()
