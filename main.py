from tkinter import *

window = Tk()
window.title("BMI Calculator")
#window.minsize(width=350,height=300)
window.config(padx=25,pady=25)

weight_label = Label(text="Enter Your Weight (KG)")
weight_label.pack()

weight_entry = Entry(width=10)
weight_entry.focus()
weight_entry.pack()

height_label = Label(text="Enter Your Height (CM)")
height_label.pack()

height_entry = Entry(width=10)
height_entry.pack()

result_label = Label()
result_label.pack()
def button_selected():
    weight = weight_entry.get()
    height = height_entry.get()
    if not weight_entry.index("end") == 0:
        if not height_entry.index("end") == 0:
            if weight.isnumeric():
                if height.isnumeric():
                    Bmi_result = float(weight) / (float(height) / 100)  ** 2
                    if Bmi_result < 18.5:
                        result_label.config(text=f"Your BMI: {round(Bmi_result,2)} Underweight")
                    elif 18.5 < Bmi_result < 24.9:
                        result_label.config(text=f"Your BMI: {round(Bmi_result,2)} Normal")
                    elif 25 < Bmi_result < 29.9:
                        result_label.config(text=f"Your BMI: {round(Bmi_result,2)} Overheight")
                    elif Bmi_result >= 30:
                        result_label.config(text=f"Your BMI: {round(Bmi_result,2)} Obese")
                else:
                    result_label.config(text="Enter a valid number!")
            else:
                result_label.config(text="Enter a valid number!")
        else:
            result_label.config(text="Enter both weight and height!")
    else:
        result_label.config(text="Enter both weight and height!")

Calculator_button = Button(text="Calculator",command=button_selected)
Calculator_button.pack()

window.mainloop()