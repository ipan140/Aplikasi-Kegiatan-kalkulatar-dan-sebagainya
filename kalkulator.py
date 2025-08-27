import tkinter as tk
import math

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Edition")
        self.expression = ""

        # Display (latar belakang gelap)
        self.text_input = tk.StringVar()
        self.display = tk.Entry(root, font=('Consolas', 20), textvariable=self.text_input,
                                bg="#222831", fg="white", insertbackground="white",
                                bd=10, relief="flat", justify='right')
        self.display.grid(row=0, column=0, columnspan=6, ipadx=8, ipady=15, sticky="nsew")

        # Button layout mirip OKCALC
        buttons = [
            ("1/x", 1, 0), ("e", 1, 1), ("(", 1, 2), (")", 1, 3), ("⌫", 1, 4), ("C", 1, 5),
            ("ⁿ√x", 2, 0), ("xʸ", 2, 1), ("7", 2, 2), ("8", 2, 3), ("9", 2, 4), ("÷", 2, 5),
            ("³√x", 3, 0), ("x³", 3, 1), ("4", 3, 2), ("5", 3, 3), ("6", 3, 4), ("×", 3, 5),
            ("√x", 4, 0), ("x²", 4, 1), ("1", 4, 2), ("2", 4, 3), ("3", 4, 4), ("-", 4, 5),
            ("log", 5, 0), ("10ˣ", 5, 1), ("0", 5, 2), ("±", 5, 3), (".", 5, 4), ("+", 5, 5),
            ("=", 6, 0, 6)  # tombol "=" lebar
        ]

        for item in buttons:
            if len(item) == 3:
                text, row, col = item
                colspan = 1
            else:
                text, row, col, colspan = item
            self.add_button(text, row, col, colspan)

        # Atur ukuran grid
        for i in range(7):
            self.root.rowconfigure(i, weight=1)
        for j in range(6):
            self.root.columnconfigure(j, weight=1)

    def add_button(self, text, row, col, colspan=1):
        btn = tk.Button(self.root, text=text, font=('Arial', 14), bg="white", fg="black",
                        relief="raised", bd=1,
                        command=lambda: self.on_click(text))
        btn.grid(row=row, column=col, columnspan=colspan, sticky="nsew", padx=1, pady=1)

    def on_click(self, key):
        if key == "C":
            self.expression = ""
        elif key == "⌫":
            self.expression = self.expression[:-1]
        elif key == "=":
            try:
                self.expression = str(eval(self.expression))
            except Exception:
                self.expression = "Error"
        elif key == "√x":
            try:
                self.expression = str(math.sqrt(float(self.expression)))
            except:
                self.expression = "Error"
        elif key == "³√x":
            try:
                self.expression = str(float(self.expression) ** (1/3))
            except:
                self.expression = "Error"
        elif key == "ⁿ√x":
            self.expression += "**(1/"
        elif key == "x²":
            self.expression += "**2"
        elif key == "x³":
            self.expression += "**3"
        elif key == "xʸ":
            self.expression += "**"
        elif key == "1/x":
            try:
                self.expression = str(1 / float(self.expression))
            except:
                self.expression = "Error"
        elif key == "log":
            try:
                self.expression = str(math.log10(float(self.expression)))
            except:
                self.expression = "Error"
        elif key == "10ˣ":
            try:
                self.expression = str(10 ** float(self.expression))
            except:
                self.expression = "Error"
        elif key == "e":
            self.expression += str(math.e)
        elif key == "±":
            try:
                if self.expression.startswith("-"):
                    self.expression = self.expression[1:]
                else:
                    self.expression = "-" + self.expression
            except:
                pass
        elif key == "÷":
            self.expression += "/"
        elif key == "×":
            self.expression += "*"
        else:
            self.expression += str(key)

        self.text_input.set(self.expression)


if __name__ == "__main__":
    root = tk.Tk()
    calc = Calculator(root)
    root.mainloop()
