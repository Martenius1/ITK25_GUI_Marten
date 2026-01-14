import tkinter as tk
from tkinter import ttk
from classes.results import Results


class GUI(tk.Tk):

    def __init__(self):
        super().__init__()

        self.title("Sisestuse tuvastus")
        self.geometry("520x520")
        self.resizable(False, False)

        self.analyzer = Results()

        self._build_top()
        self._build_input()
        self._build_buttons()
        self._build_results()

    def _build_top(self):
        top = ttk.Frame(self, padding=10)
        top.pack(fill="x")

        ttk.Label(top, text="Sisesta väärtus:").pack(anchor="w")

    def _build_input(self):
        input_frame = ttk.Frame(self, padding=(10, 0))
        input_frame.pack(fill="x")

        self.entry = ttk.Entry(input_frame)
        self.entry.pack(fill="x", pady=(0, 10))
        self.entry.focus_set()

    def _build_buttons(self):
        btns = ttk.Frame(self, padding=(10, 0))
        btns.pack(fill="x")

        ttk.Button(btns, text="Näita", command=self.show_results).pack(side="left")
        ttk.Button(btns, text="Puhasta", command=self.clear_all).pack(side="left", padx=10)

    def _build_results(self):
        results_frame = ttk.LabelFrame(self, text="Tulemused", padding=10)
        results_frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.text = tk.Text(results_frame, height=18, wrap="word")
        self.text.pack(fill="both", expand=True)


    def show_results(self):
        value = self.entry.get()
        results = self.analyzer.analyze(value)

        self._clear_output()

        self._write_line(f"Sisestati: {value}")
        self._write_line("-" * 40)

        for r in results:
            self._write_line(r)

        self._write_line("")
        self.entry.delete(0, tk.END)

    def clear_all(self):
        self.entry.delete(0, tk.END)
        self._clear_output()


    def _clear_output(self):
        self.text.delete("1.0", tk.END)

    def _write_line(self, text: str):
        self.text.insert(tk.END, text + "\n")


if __name__ == "__main__":
    GUI().mainloop()
