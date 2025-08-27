import tkinter as tk
import random
import time
import numpy as np

class SimulatedEEGAttentionTask:
    def __init__(self, master, trials=10):
        self.master = master
        self.trials = trials
        self.current_trial = 0
        self.start_time = None
        self.results = []

        self.label = tk.Label(master, text="", font=("Arial", 48))
        self.label.pack(pady=20)

        self.button = tk.Button(master, text="Click if TARGET!", width=20, height=3,
                                command=self.record_response)
        self.button.pack(pady=10)

        self.next_trial()

    def generate_synthetic_eeg(self, length=100):
        """Generate random EEG-like signal for simulation."""
        t = np.linspace(0, 1, length)
        signal = np.sin(2 * np.pi * 10 * t) + 0.5 * np.random.randn(length)  # alpha-like + noise
        return signal

    def next_trial(self):
        if self.current_trial < self.trials:
            self.is_target = random.choice([True, False])
            text = "TARGET" if self.is_target else "NON-TARGET"
            self.label.config(text=text)
            self.start_time = time.time()
            self.current_eeg = self.generate_synthetic_eeg()
            self.master.after(1000, self.end_trial)
        else:
            self.show_results()

    def record_response(self):
        reaction_time = time.time() - self.start_time
        self.results.append({
            "trial": self.current_trial+1,
            "target": self.is_target,
            "clicked": True,
            "reaction_time": reaction_time,
            "eeg_signal": self.current_eeg.tolist()
        })
        self.current_trial += 1
        self.next_trial()

    def end_trial(self):
        if len(self.results) < self.current_trial + 1:
            # Record no-click if participant didn't respond
            self.results.append({
                "trial": self.current_trial+1,
                "target": self.is_target,
                "clicked": False,
                "reaction_time": None,
                "eeg_signal": self.current_eeg.tolist()
            })
        self.current_trial += 1
        self.next_trial()

    def show_results(self):
        self.label.config(text="Task Complete!")
        self.button.config(state="disabled")
        print("Trial | Target | Clicked | Reaction Time")
        for r in self.results:
            print(f"{r['trial']} | {r['target']} | {r['clicked']} | {r['reaction_time']}")
        print("\nSynthetic EEG data for each trial is available in 'eeg_signal' field.")

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Simulated EEG Attention Task")
    app = SimulatedEEGAttentionTask(root)
    root.mainloop()
