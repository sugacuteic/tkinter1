from tkinter import *
screen = Tk()
screen.geometry("600x600")
screen.config(background= "white", relief = GROOVE, borderwidth = 10)
Label(screen, text = "Basics", fg = "black", bg = "orange").place(x = 300, y = 70)
Entry(screen, bg = "blue", fg = "white", width = 70, font = ("Arial 30 ")).place(x = 300, y = 100)
Button(screen, text = "Button", bg = "green", fg = "black", width = 6, height = 7, borderwidth = 3, relief = "sunken").place(x = 300, y = 300)
screen.mainloop()