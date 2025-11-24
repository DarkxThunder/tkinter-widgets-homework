import tkinter as tk
from tkinter import Toplevel
from PIL import Image, ImageTk

def open_window():
    top = Toplevel(root)
    top.title("Top Level Window")
    top.geometry("300x200")
    tk.Label(top, text="This is a TopLevel window", font=("Arial", 12)).pack(pady=20)

root = tk.Tk()
root.title("Image and TopLevel Example")
root.geometry("400x400")

image = Image.open("img.jpeg")
image = image.resize((200, 200))
photo = ImageTk.PhotoImage(image)

label_img = tk.Label(root, image=photo)
label_img.pack(pady=10)

btn = tk.Button(root, text="Open TopLevel Window", command=open_window, bg="blue", fg="white")
btn.pack(pady=20)

root.mainloop()