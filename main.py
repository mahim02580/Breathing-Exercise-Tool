from tkinter import *
import time

# Define colors
PRIMARY_COLOR = "#00A9A5"  # Teal for inhale
EXHALE_COLOR = "#FF5722"  # Orange-red for exhale
TEXT_COLOR = "#333"  # Dark gray for text
BUTTON_COLOR = "#4CAF50"  # Green for Start button
RESET_COLOR = "#FF9800"  # Orange for Reset button
TEXT_BG_COLOR = "#ECEFF1"  # Light background for text areas


class BreathingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Breathing Exercise Meter")
        self.root.configure(bg="#F8F1F1")  # Light background for the app
        self.running = False
        self.elapsed_seconds = 0
        self.after_id = None
        self.time_id = None
        self.breath_label = Label(root, text="", font=("Helvetica", 18, "italic"),
                                  bg="#F8F1F1", fg=PRIMARY_COLOR)  # Background set to light color
        self.breath_label.pack(pady=10)

        # Title
        Label(root, text="Breathing Exercise", font=("Helvetica", 22, "bold"),
              bg="#F8F1F1", fg=TEXT_COLOR).pack(pady=15)

        # Scale
        self.scale = Scale(root, from_=100, to=0, length=300, width=40, sliderrelief="flat", showvalue=False,
                           troughcolor=PRIMARY_COLOR, bg="#F8F1F1", highlightthickness=0)  # Background removed
        self.scale.set(0)
        self.scale.pack(pady=20)

        # Duration Spinbox
        frame = Frame(root, bg="#F8F1F1")  # Frame background removed
        frame.pack(pady=10)
        Label(frame, text="Inhale/Exhale Duration (sec):", bg="#F8F1F1", fg=TEXT_COLOR).pack(side=LEFT, padx=5)
        self.duration_spinbox = Spinbox(frame, from_=2, to=20, width=5, font=("Helvetica", 12))
        self.duration_spinbox.pack(side=LEFT)

        # Stopwatch label
        self.time_label = Label(root, text="Elapsed Time: 0s", font=("Helvetica", 14),
                                bg=TEXT_BG_COLOR, fg=TEXT_COLOR)  # Background is light
        self.time_label.pack(pady=10)

        # Buttons
        btn_frame = Frame(root, bg="#F8F1F1")  # Frame background removed
        btn_frame.pack(pady=15)

        self.start_btn = Button(btn_frame, text="Start", command=self.start,
                                bg=BUTTON_COLOR, fg="white", width=12, font=("Helvetica", 12, "bold"),
                                relief="flat", bd=0, padx=10, pady=5)
        self.start_btn.pack(side=LEFT, padx=10)

        self.stop_btn = Button(btn_frame, text="Stop", command=self.stop,
                               bg=EXHALE_COLOR, fg="white", width=12, font=("Helvetica", 12, "bold"),
                               relief="flat", bd=0, padx=10, pady=5)
        self.stop_btn.pack(side=LEFT, padx=10)

        self.reset_btn = Button(btn_frame, text="Reset", command=self.reset,
                                bg=RESET_COLOR, fg="black", width=12, font=("Helvetica", 12, "bold"),
                                relief="flat", bd=0, padx=10, pady=5)
        self.reset_btn.pack(side=LEFT, padx=10)

    def start(self):
        if not self.running:
            self.running = True
            self.elapsed_seconds = 0
            self.update_time()
            self.breathe_in()

    def stop(self):
        self.running = False
        if self.after_id:
            self.root.after_cancel(self.after_id)
            self.after_id = None
        if self.time_id:
            self.root.after_cancel(self.time_id)
            self.time_id = None

    def reset(self):
        self.stop()
        self.scale.set(0)
        self.time_label.config(text="Elapsed Time: 0s")

    def update_time(self):
        if self.running:
            self.elapsed_seconds += 1
            minutes = self.elapsed_seconds // 60
            seconds = self.elapsed_seconds % 60
            self.time_label.config(text=f"Elapsed Time: {minutes}m {seconds}s")
            self.time_id = self.root.after(1000, self.update_time)

    def breathe_in(self):
        if not self.running:
            return
        self.breath_label.config(text="Inhale...", fg=PRIMARY_COLOR)
        self.scale.config(troughcolor=PRIMARY_COLOR)
        duration = int(self.duration_spinbox.get())
        self.animate_scale(0, 100, duration * 1000, self.hold_top)

    def hold_top(self):
        if not self.running:
            return
        self.breath_label.config(text="Hold...", fg=TEXT_COLOR)
        self.after_id = self.root.after(1000, self.breathe_out)

    def breathe_out(self):
        if not self.running:
            return
        self.breath_label.config(text="Exhale...", fg=PRIMARY_COLOR)
        duration = int(self.duration_spinbox.get())
        self.animate_scale(100, 0, duration * 1000, self.hold_bottom)

    def hold_bottom(self):
        if not self.running:
            return
        self.breath_label.config(text="Hold...", fg=TEXT_COLOR)
        self.after_id = self.root.after(1000, self.breathe_in)

    def animate_scale(self, start, end, duration_ms, callback):
        start_time = time.perf_counter()  # Get the precise start time
        change = end - start  # Total range (100 for inhale, 0 for exhale)

        def update():
            if not self.running:
                return
            elapsed = (time.perf_counter() - start_time) * 1000  # Time passed in milliseconds
            progress = min(elapsed / duration_ms, 1.0)  # Percentage of progress
            value = start + change * progress  # Current value to be set on scale

            # Set the scale position
            self.scale.set(round(value))

            # Update every 10 ms for smoother transitions
            if progress < 1.0:
                self.after_id = self.root.after(10, update)  # Continue updating the scale
            else:
                self.scale.set(end)  # Ensure scale hits the exact value at the end
                callback()  # Proceed to the next phase (hold, exhale, etc.)

        update()  # Start the animation loop


# Run the app
window = Tk()
app = BreathingApp(window)
window.mainloop()
