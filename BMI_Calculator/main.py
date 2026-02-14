import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import matplotlib.pyplot as plt
import styles
import database

class BmiApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced BMI Tracker")
        self.root.configure(bg=styles.COLORS["bg"])
        self.root.geometry("400x550")
        
        self.db_conn = database.init_db()
        self.create_widgets()

    def create_widgets(self):
        tk.Label(self.root, text="BMI CALCULATOR", font=styles.FONTS["header"], 
                 bg=styles.COLORS["bg"], fg=styles.COLORS["text"]).pack(pady=20)

        self.weight_entry = self.make_entry("Weight (kg)")
        self.height_entry = self.make_entry("Height (m)")

        tk.Button(self.root, text="CALCULATE & SAVE", font=styles.FONTS["label"],
                  bg=styles.COLORS["primary"], fg="white", cursor="hand2",
                  command=self.process_bmi).pack(pady=20, ipadx=20)

        tk.Button(self.root, text="VIEW TREND GRAPH", font=styles.FONTS["label"],
                  bg=styles.COLORS["secondary"], fg="white", cursor="hand2",
                  command=self.show_trend).pack(pady=5, ipadx=20)
        
        self.res_label = tk.Label(self.root, text="BMI: --", font=styles.FONTS["result"], bg=styles.COLORS["bg"])
        self.res_label.pack(pady=10)

    def make_entry(self, label_text):
        tk.Label(self.root, text=label_text, bg=styles.COLORS["bg"], font=styles.FONTS["label"]).pack()
        entry = tk.Entry(self.root, justify='center', font=styles.FONTS["label"])
        entry.pack(pady=5)
        return entry

    def process_bmi(self):
        try:
            w = float(self.weight_entry.get())
            h = float(self.height_entry.get())
            bmi = round(w / (h ** 2), 2)
            
            self.res_label.config(text=f"BMI: {bmi}", fg=styles.COLORS["primary"])
            
            database.save_entry(self.db_conn, datetime.now().strftime("%Y-%m-%d"), w, h, bmi)
        except Exception:
            messagebox.showerror("Error", "Enter valid numbers!")

    def show_trend(self):
        data = database.get_history(self.db_conn)
        if not data: return
        
        dates = [row[0] for row in data][::-1]
        bmis = [row[1] for row in data][::-1]

        plt.style.use('ggplot') # Makes the graph look modern
        plt.plot(dates, bmis, marker='o', color='#2196F3')
        plt.title("Your BMI Progress")
        plt.show()

if __name__ == "__main__":
    root = tk.Tk()
    app = BmiApp(root)
    root.mainloop()