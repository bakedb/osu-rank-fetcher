import tkinter as tk
from tkinter import ttk
from ttkthemes import ThemedTk
import main

rank = int(main.return_rank())
goal = 99999
start = 300000

# Make floor of calculations the goal
rank = rank - goal
start = start - goal

def progress():
    percentage = (rank / start)
    percentage *= 100
    percentage = (100 - percentage)
    print(percentage)
    progressbar['value'] = percentage

root = ThemedTk()
root.set_theme("keramik")
ttk.Label(root, text=f"Rank: #{rank + goal}").grid(column=1, row=0)
ttk.Label(root, text=f"Goal: #{goal}").grid(column=1, row=1)
progressbar = ttk.Progressbar(root, mode='determinate', length=100)
ttk.Label(root, text=f"{start + goal}").grid(column=0, row=2)
progressbar.grid(column=1, row=2)
ttk.Label(root, text=f"{goal}").grid(column=2, row=2)

progress()
tk.mainloop()