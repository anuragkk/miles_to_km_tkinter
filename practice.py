from tkinter import *

# window = Tk()
# window.title("GUI")
# window.minsize(500, 300)
#
# my_label = Label(text="I am a Label", font=("Arial", 24, "italic"))
# my_label.pack()
#
#
# my_entry.pack()
#
#
# def button_click():
#     my_label.config(text=my_entry.get())
#
#
# my_button = Button(text="click me", command=button_click)
# my_button.pack()
#
# window.mainloop()
FONT = ("Arial", 24, "italic")
my_entry = Entry(width=10)
my_entry.grid(row=0, column=1)



def miles_to_km():
    miles = my_entry.get()
    km = float(miles) * 1.609
    km_result_label.config(text=km)


window = Tk()
window.title("Miles to Km Convertor")
window.minsize(height=200, width=400)
is_equal_to_label = Label(text="is equal to", font=FONT)
is_equal_to_label.grid(row=1, column=0)
miles_label = Label(text="MILES", font=FONT)
miles_label.grid(row=0, column=2)

km_label = Label(text="Km", font=FONT)
km_label.grid(row=1,column=3)

km_result_label = Label(text=0,font=FONT)
km_result_label.grid(row=2, column=1)

calculate_button = Button(text="Calculate", padx=10, pady=10, command=miles_to_km)
calculate_button.grid(row=3, column=1)

window.mainloop()
