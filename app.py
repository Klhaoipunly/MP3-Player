import pygame
import tkinter as tk



window = tk.Tk()
window.geometry("300x300")
tk.Label(window, text="", bg="black").pack(fill="x")
tk.Label(window, text="Middle", bg="white").pack(fill="both", expand=True)
tk.Label(window, text="Bottom", bg="white").pack(fill="x")
window.mainloop()

