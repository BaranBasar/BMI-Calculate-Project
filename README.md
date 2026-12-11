# ⚖️ BMI Calculator (Python Tkinter)

A clean and user-friendly Body Mass Index (BMI) Calculator desktop application built with Python's built-in `tkinter` library and `Pillow`
for custom background styling. Developed as a hands-on GUI project during the 100 Days of Python bootcamp.

## ✨ Features

* **Instant BMI Calculation:** Automatically computes your Body Mass Index from user-provided weight (`kg`) and height (`cm`).
* **Health Category Pop-ups:** Displays a clear classification (`Underweight`, `Normal`, `Overweight`, or `Obesity Class 1–3`) using `messagebox` alerts.
* **Custom Background Support:** Uses `Pillow` (`PIL`) to resize and render a custom background image (`images.png`) seamlessly inside the window.
* **Input Validation:** Catches empty or non-numeric entries gracefully with an error pop-up instead of crashing.
* **Fixed Window Layout:** Locked window dimensions (`400x400`) to keep the background image and input fields properly aligned.

## 🛠️ Built With

* **Python 3**
* `tkinter` (GUI widgets, layout management, and `messagebox` dialogs)
* `Pillow` (`PIL` image processing and resizing for the background)

## 🚀 How to Run

1. Clone this repository:
   ```bash
   git clone https://github.com/BaranBasar/BMI-Calculate-Project
   ```

2. Install the required dependency (`Pillow`):
   ```bash
   pip install pillow
   ```

3. Navigate to the project folder and run `main.py`:
   ```bash
   python main.py
   ```

4. Enter your age, weight (kg), and height (cm) into the input fields and click **Calculate BMI** to view your result.

## 📝 Acknowledgments & Development Notes

* Inspired by the BMI Calculator GUI project in Atıl Samancıoğlu's Python Bootcamp.
* Background image scaling (`ImageTk`) and Tkinter widget placement concepts were researched via Python documentation and community Q&A resources
* (StackOverflow), then expanded with input validation and detailed BMI category classifications.
