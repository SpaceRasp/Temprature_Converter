from tkinter import*
import tkinter.font as font
window = Tk()
window.geometry("600x700")
window.title("Temprature Converter")

def convert():
    celcius_value = celcius_box.get()
    if (celcius_value.replace(".", "", 1).isdigit()):   
        error_msg.grid_forget()
        temp_farenheit = (float(celcius_value) * 9 / 5) + 32
        output_text.config(text="Temperature in Farenheit: " + str(temp_farenheit))
    else:
        error_msg.grid(row=1, column=1)


description = Label(text="Celcius -> Farenheit", font=font.Font(size=30),fg="Dark Gray")
description.pack()


frame=Frame(window)
frame.pack(pady=20)

message = Label(frame,text="Enter Temprature in celcius", font=font.Font(size=10))
message.grid(row=0, column=0)

celcius_box = Entry(frame)
celcius_box.grid(row=0, column=1)

error_msg = Label(frame, text="please enter vald input" ,fg="red")


output_text = Label(frame,font=font.Font(size=10))
output_text.grid(row=2, column=0)

submit_button = Button(frame, text="Convert", fg="White", bg="green", width=30, command=convert)
submit_button.grid(row=3, column=0, columnspan=2)

window.mainloop()