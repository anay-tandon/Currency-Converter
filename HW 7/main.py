from tkinter import *

def converter():

    kg = float(Entry1.get())
    gram = kg * 1000
    pound = kg * 2.20462
    ounces = kg * 35.274

    gram_label = Label(screen, text = f" {gram} ").place(x = 60, y = 100)
    pound_label = Label(screen, text = f" {pound} ").place(x = 220, y = 100)
    ounces_label = Label(screen, text = f" {ounces} ").place(x = 350, y = 100)

screen = Tk()
screen.title("Mass Converter")
screen.geometry("400x400")
screen.configure(bg = "light blue")

enter = Label(screen, text = "Enter the weight in Kg").place(x = 20, y = 20)
Entry1 = Entry(screen, width = 15)
Entry1.place(x = 200, y = 20)
Button1 = Button(screen, text = "Converter", command = converter).place(x = 340, y = 20)

gram = Label(screen, text = "  Gram  ").place(x = 60, y = 60)
pound = Label(screen, text = "  Pound  ").place(x = 220, y = 60)
ounces = Label(screen, text = "  Ounces  ").place(x = 340, y = 60)

screen.mainloop()