from tkinter import *
from tkinter import messagebox
window = Tk()
window.title("Event Handler")
window.geometry("100x100")
title = "message clicked"
def handle_keypress(event):
    """print the character assosiated to the key pressed"""
    print(event.char)

window.bind("<key>", handle_keypress)

def handle_click(event):
    messagebox.showinfo(title, "Key Pressed")

button = Button(window, text="Click Me")
button.pack()
button.bind("<Button-1>", handle_click)
window.mainloop()