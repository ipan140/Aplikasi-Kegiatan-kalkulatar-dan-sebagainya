import tkinter as tk
from tkinter import messagebox
import time

class StopwatchTimer:
    def __init__(self, root):
        self.root = root
        self.root.title("Stopwatch & Timer")

        # Tampilan waktu (lebih besar dan tebal)
        self.time_var = tk.StringVar(value="00:00:00.00")
        self.label = tk.Label(root, textvariable=self.time_var, font=("Arial", 60, "bold"))
        self.label.pack(pady=20)

        # Font untuk tombol
        btn_font = ("Arial", 14)

        # Stopwatch buttons
        frame_controls = tk.Frame(root)
        frame_controls.pack(pady=10)

        tk.Button(frame_controls, text="Start", font=btn_font, width=8, command=self.start).pack(side="left", padx=5)
        tk.Button(frame_controls, text="Stop", font=btn_font, width=8, command=self.stop).pack(side="left", padx=5)
        tk.Button(frame_controls, text="Reset", font=btn_font, width=8, command=self.reset).pack(side="left", padx=5)

        # Timer controls
        frame_timer = tk.Frame(root)
        frame_timer.pack(pady=10)

        self.timer_entry = tk.Entry(frame_timer, width=12, font=("Arial", 14))
        self.timer_entry.pack(side="left", padx=5)
        tk.Button(frame_timer, text="Set Timer (sec)", font=btn_font, command=self.start_timer).pack(side="left", padx=5)

        # Variabel internal
        self.running = False
        self.start_time = 0
        self.elapsed = 0

    def update(self):
        if self.running:
            now = time.time()
            self.elapsed = now - self.start_time
            # Format HH:MM:SS.ss
            hours = int(self.elapsed // 3600)
            minutes = int((self.elapsed % 3600) // 60)
            seconds = int(self.elapsed % 60)
            millis = int((self.elapsed - int(self.elapsed)) * 100)  # 2 digit
            self.time_var.set(f"{hours:02}:{minutes:02}:{seconds:02}.{millis:02}")
            self.root.after(50, self.update)  # update tiap 50ms

    def start(self):
        if not self.running:
            self.start_time = time.time() - self.elapsed
            self.running = True
            self.update()

    def stop(self):
        self.running = False

    def reset(self):
        self.running = False
        self.elapsed = 0
        self.time_var.set("00:00:00.00")

    def start_timer(self):
        try:
            seconds = int(self.timer_entry.get())
            self.root.after(seconds * 1000, self.timer_done)
        except ValueError:
            messagebox.showerror("Error", "Please enter valid number!")

    def timer_done(self):
        messagebox.showinfo("Timer", "⏰ Time's up!")

if __name__ == "__main__":
    root = tk.Tk()
    StopwatchTimer(root)
    root.mainloop()
