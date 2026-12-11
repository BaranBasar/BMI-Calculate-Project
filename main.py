import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

class BMI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("BMI Calculator")
        self.root.geometry("500x500")
        self.root.resizable(False, False)

        bg_image = Image.open("images.png")
        bg_image = bg_image.resize((500, 500))
        self.bg_photo = ImageTk.PhotoImage(bg_image)

        self.bg_label = tk.Label(self.root, image=self.bg_photo)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.label_age = tk.Label(self.root, text="Age", bg="white")
        self.label_age.pack(pady=5)
        self.entry_age = tk.Entry(self.root)
        self.entry_age.pack()

        self.label_weight = tk.Label(self.root, text="Weight (kg)", bg="white")
        self.label_weight.pack(pady=5)
        self.entry_weight = tk.Entry(self.root)
        self.entry_weight.pack()

        self.label_height = tk.Label(self.root, text="Height (cm)", bg="white")
        self.label_height.pack(pady=5)
        self.entry_height = tk.Entry(self.root)
        self.entry_height.pack()

        self.calc_button = tk.Button(self.root, text="Calculate BMI", command=self.calculate_bmi)
        self.calc_button.pack(pady=15)

        self.label_bmi = tk.Label(self.root, text="BMI: -", bg="white")
        self.label_bmi.pack()

    def calculate_bmi(self):
        try:
            height = float(self.entry_height.get())
            weight = float(self.entry_weight.get())

            height_in_meters = height / 100
            bmi = weight / (height_in_meters ** 2)
            self.label_bmi.config(text=f"BMI: {bmi:.2f}")

            if bmi < 18.5:
                messagebox.showinfo("BMI Category", "You are underweight")
            elif 18.5 <= bmi < 25:
                messagebox.showinfo("BMI Category", "You are normal")
            elif 25 <= bmi < 30:
                messagebox.showinfo("BMI Category", "You are overweight")
            elif 30 <= bmi < 35:
                messagebox.showinfo("BMI Category", "You are obese class 1")
            elif 35 <= bmi < 40:
                messagebox.showinfo("BMI Category", "You are obese class 2")
            else:
                messagebox.showinfo("BMI Category", "You are obese class 3")
        except ValueError:
            messagebox.showerror("Error", "Lütfen geçerli sayısal değerler girin!")

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = BMI()
    app.run()