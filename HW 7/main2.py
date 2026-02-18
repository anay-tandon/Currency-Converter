from tkinter import *
from tkinter.font import Font

def converter():

    money = float(entry1.get())
    rupee = money * 90

    rupee_label = Label(screen, font = Font(family = "Arial", size = 12), text = "Result in INR:    " + str(rupee))
    rupee_label.pack(pady = 20)

screen = Tk()
screen.title("Mass Converter")
screen.geometry("400x400")
screen.configure(bg = "red")

label1 = Label(screen, text = "Enter USD ($): ")
label1.pack(pady = 20)

entry1 = Entry(screen, width = 20)
entry1.pack(pady = 10)

button = Button(screen, bg = "green", text = "Convert to INR", command = converter)
button.pack(pady = 10)

screen.mainloop()