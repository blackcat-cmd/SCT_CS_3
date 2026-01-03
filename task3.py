import re
import math
from tkinter import *

class PasswordStrengthChecker:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Password Strength Checker")
        self.root.geometry("450x300")

        self.password = StringVar()
        self.result = StringVar()

        self.build_ui()

    def build_ui(self):
        Label(self.root, text="Password Strength Analyzer",
              font=("Arial", 14, "bold")).pack(pady=10)

        Entry(self.root, textvariable=self.password, show="*", width=30).pack(pady=5)
        Button(self.root, text="Analyze", command=self.analyze).pack(pady=10)

        Label(self.root, textvariable=self.result,
              font=("Arial", 12, "bold")).pack(pady=10)

    def calculate_entropy(self, pwd):
        pool = 0
        if re.search("[a-z]", pwd): pool += 26
        if re.search("[A-Z]", pwd): pool += 26
        if re.search("[0-9]", pwd): pool += 10
        if re.search("[^a-zA-Z0-9]", pwd): pool += 32

        return round(len(pwd) * math.log2(pool), 2) if pool else 0

    def analyze(self):
        pwd = self.password.get()
        score = 0

        if len(pwd) >= 8: score += 1
        if re.search("[A-Z]", pwd): score += 1
        if re.search("[a-z]", pwd): score += 1
        if re.search("[0-9]", pwd): score += 1
        if re.search("[^a-zA-Z0-9]", pwd): score += 1

        entropy = self.calculate_entropy(pwd)

        levels = {
            0: "Very Weak",
            1: "Weak",
            2: "Medium",
            3: "Strong",
            4: "Very Strong",
            5: "Excellent"
        }

        self.result.set(f"Strength: {levels[score]}\nEntropy: {entropy} bits")

root = Tk()
PasswordStrengthChecker(root)
root.mainloop()
