import tkinter as tk
from tkinter import messagebox, ttk


def get_number(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value >= 0:
                return value
            print("Enter a positive value.")
        except ValueError:
            print("Please enter a valid number.")


def check_water_quality(ph, tds, turbidity):
    print("\n--- WATER QUALITY REPORT ---")

    if 6.5 <= ph <= 8.5:
        print("pH:", ph, "- Within demo range")
    else:
        print("pH:", ph, "- Outside demo range")

    if tds <= 500:
        print("TDS:", tds, "mg/L - Within demo limit")
    else:
        print("TDS:", tds, "mg/L - Above demo limit")

    if turbidity <= 5:
        print("Turbidity:", turbidity, "NTU - Within demo limit")
    else:
        print("Turbidity:", turbidity, "NTU - Above demo limit")

    if 6.5 <= ph <= 8.5 and tds <= 500 and turbidity <= 5:
        print("\nResult: All readings are within demo ranges.")
    else:
        print("\nAlert: Some readings are outside demo ranges.")
        print("Further water testing is recommended.")

    print("\nNote: Preliminary water quality assessment completed. Laboratory testing is recommended for comprehensive safety verification.")


def assess_readings(ph, tds, turbidity):
    return {
        "ph": 6.5 <= ph <= 8.5,
        "tds": tds <= 500,
        "turbidity": turbidity <= 5,
    }


class WaterQualityApp:
    def __init__(self, root):
        self.root = root
        self.root.title("AquaSense - Water Quality Monitor")
        self.root.geometry("920x660")
        self.root.minsize(820, 600)
        self.root.configure(bg="#eef6f8")

        try:
            self.root.tk.call("tk", "scaling", 1.25)
        except tk.TclError:
            pass

        self.setup_styles()
        self.create_layout()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Main.TFrame", background="#eef6f8")
        style.configure("Card.TFrame", background="#ffffff")
        style.configure("Header.TFrame", background="#123c69")
        style.configure("Title.TLabel", background="#123c69", foreground="#ffffff",
                        font=("Segoe UI", 20, "bold"))
        style.configure("Subtitle.TLabel", background="#123c69", foreground="#c8dcef",
                        font=("Segoe UI", 10))
        style.configure("Section.TLabel", background="#ffffff", foreground="#183b56",
                        font=("Segoe UI", 12, "bold"))
        style.configure("Field.TLabel", background="#ffffff", foreground="#5a6c7d",
                        font=("Segoe UI", 10))
        style.configure("Value.TLabel", background="#ffffff", foreground="#183b56",
                        font=("Segoe UI", 16, "bold"))
        style.configure("Status.TLabel", background="#ffffff", font=("Segoe UI", 11, "bold"))
        style.configure("Primary.TButton", font=("Segoe UI", 11, "bold"),
                        foreground="#ffffff", background="#1976d2", borderwidth=0,
                        focusthickness=3, focuscolor="#1976d2")
        style.map("Primary.TButton",
                  background=[("active", "#145fa8"), ("pressed", "#104e8a")])
        style.configure("Clear.TButton", font=("Segoe UI", 10, "bold"),
                        foreground="#1976d2", background="#ffffff", borderwidth=1)

    def create_layout(self):
        header = ttk.Frame(self.root, style="Header.TFrame", height=110)
        header.pack(fill="x")
        header.pack_propagate(False)

        title_box = ttk.Frame(header, style="Header.TFrame")
        title_box.place(relx=0.055, rely=0.5, anchor="w")
        ttk.Label(title_box, text="AquaSense", style="Title.TLabel").pack(anchor="w")
        ttk.Label(title_box, text="SMART WATER QUALITY MONITORING",
                  style="Subtitle.TLabel").pack(anchor="w", pady=(2, 0))

        self.status_dot = tk.Canvas(header, width=14, height=14, highlightthickness=0,
                                    bg="#123c69")
        self.status_dot.place(relx=0.93, y=55, anchor="center")
        self.status_dot.create_oval(2, 2, 12, 12, fill="#55d6a6", outline="")

        main = ttk.Frame(self.root, style="Main.TFrame", padding=(36, 28, 36, 28))
        main.pack(fill="both", expand=True)
        main.columnconfigure(0, weight=1)
        main.columnconfigure(1, weight=1)

        self.build_input_card(main)
        self.build_report_card(main)

        footer = tk.Label(main, text="Demo ranges only - laboratory testing is recommended",
                          bg="#eef6f8", fg="#7a8d9d", font=("Segoe UI", 9))
        footer.grid(row=1, column=0, columnspan=2, pady=(14, 0))

    def build_input_card(self, parent):
        card = ttk.Frame(parent, style="Card.TFrame", padding=24)
        card.grid(row=0, column=0, sticky="nsew", padx=(0, 12))

        ttk.Label(card, text="Enter water readings", style="Section.TLabel").pack(anchor="w")
        ttk.Label(card, text="Use values from your water quality sensor",
                  style="Field.TLabel").pack(anchor="w", pady=(4, 18))

        self.entries = {}
        fields = [
            ("ph", "pH level", "Enter pH", "6.5 - 8.5"),
            ("tds", "TDS", "Enter TDS", "mg/L  -  <= 500"),
            ("turbidity", "Turbidity", "Enter turbidity", "NTU  -  <= 5"),
        ]

        for key, label, placeholder, range_text in fields:
            field_frame = tk.Frame(card, bg="#ffffff")
            field_frame.pack(fill="x", pady=(0, 14))

            tk.Label(field_frame, text=label, bg="#ffffff", fg="#183b56",
                     font=("Segoe UI", 10, "bold")).pack(anchor="w")
            entry = tk.Entry(field_frame, font=("Segoe UI", 13), fg="#183b56",
                             bg="#f7fafb", relief="solid", borderwidth=1,
                             insertbackground="#1976d2")
            entry.pack(fill="x", ipady=8, pady=(6, 4))
            tk.Label(field_frame, text=range_text, bg="#ffffff", fg="#7a8d9d",
                     font=("Segoe UI", 9)).pack(anchor="w")
            entry.insert(0, placeholder)
            entry.bind("<FocusIn>", lambda event, e=entry: self.clear_placeholder(event, e))
            entry.bind("<FocusOut>", lambda event, key=key, e=entry:
                       self.restore_placeholder(event, key, e))
            entry.bind("<Return>", lambda event: self.analyze())
            self.entries[key] = entry

        button_row = tk.Frame(card, bg="#ffffff")
        button_row.pack(fill="x", pady=(10, 0))
        analyze = ttk.Button(button_row, text="Analyze water", style="Primary.TButton",
                             command=self.analyze)
        analyze.pack(side="left", fill="x", expand=True, padx=(0, 8), ipady=7)
        clear = ttk.Button(button_row, text="Clear", style="Clear.TButton",
                           command=self.clear)
        clear.pack(side="left", ipady=7, ipadx=12)

    def build_report_card(self, parent):
        card = ttk.Frame(parent, style="Card.TFrame", padding=24)
        card.grid(row=0, column=1, sticky="nsew", padx=(12, 0))

        ttk.Label(card, text="Quality report", style="Section.TLabel").pack(anchor="w")

        self.overall_frame = tk.Frame(card, bg="#eef6f8", height=92)
        self.overall_frame.pack(fill="x", pady=(12, 16))
        self.overall_frame.pack_propagate(False)

        self.overall_icon = tk.Label(self.overall_frame, text="--", bg="#eef6f8",
                                     fg="#5a6c7d", font=("Segoe UI", 20, "bold"))
        self.overall_icon.pack(side="left", padx=(18, 12), pady=18)
        overall_text = tk.Frame(self.overall_frame, bg="#eef6f8")
        overall_text.pack(side="left", pady=18)
        tk.Label(overall_text, text="OVERALL STATUS", bg="#eef6f8", fg="#7a8d9d",
                 font=("Segoe UI", 9, "bold")).pack(anchor="w")
        self.overall_label = tk.Label(overall_text, text="Awaiting readings",
                                      bg="#eef6f8", fg="#183b56",
                                      font=("Segoe UI", 13, "bold"))
        self.overall_label.pack(anchor="w")

        self.metric_labels = {}
        metrics = [
            ("ph", "pH level", "6.5 - 8.5"),
            ("tds", "TDS", "<= 500 mg/L"),
            ("turbidity", "Turbidity", "<= 5 NTU"),
        ]
        for key, title, limit in metrics:
            row = tk.Frame(card, bg="#ffffff")
            row.pack(fill="x", pady=(0, 10))

            tk.Label(row, text=title, bg="#ffffff", fg="#183b56",
                     font=("Segoe UI", 10, "bold"), width=12, anchor="w").pack(
                         side="left")
            value = tk.Label(row, text="--", bg="#ffffff", fg="#183b56",
                             font=("Segoe UI", 12, "bold"), width=10, anchor="e")
            value.pack(side="left", expand=True)
            status = tk.Label(row, text="NOT CHECKED", bg="#ffffff", fg="#8a9aa8",
                              font=("Segoe UI", 9, "bold"), width=12, anchor="e")
            status.pack(side="right")
            tk.Label(row, text=limit, bg="#ffffff", fg="#9aa8b4",
                     font=("Segoe UI", 8), width=15, anchor="e").pack(side="bottom")
            self.metric_labels[key] = (value, status)

        self.recommendation = tk.Label(
            card,
            text="Enter the three readings and select Analyze water.",
            bg="#f7fafb",
            fg="#5a6c7d",
            font=("Segoe UI", 9),
            justify="left",
            anchor="w",
            wraplength=340,
            padx=12,
            pady=12,
        )
        self.recommendation.pack(fill="x", pady=(12, 0))

    def clear_placeholder(self, event, entry):
        placeholders = {"Enter pH", "Enter TDS", "Enter turbidity"}
        if entry.get() in placeholders:
            entry.delete(0, "end")
            entry.configure(fg="#183b56")

    def restore_placeholder(self, event, key, entry):
        placeholders = {"ph": "Enter pH", "tds": "Enter TDS",
                        "turbidity": "Enter turbidity"}
        if not entry.get().strip():
            entry.insert(0, placeholders[key])
            entry.configure(fg="#183b56")

    def analyze(self):
        try:
            values = {}
            units = {"ph": "", "tds": " mg/L", "turbidity": " NTU"}
            for key, entry in self.entries.items():
                text = entry.get().strip()
                if text.startswith("Enter"):
                    raise ValueError
                value = float(text)
                if value < 0:
                    raise ValueError
                values[key] = value
        except ValueError:
            messagebox.showwarning(
                "Invalid readings",
                "Please enter a valid positive number in every field.",
            )
            return

        results = assess_readings(
            values["ph"], values["tds"], values["turbidity"]
        )

        for key, passed in results.items():
            value_label, status_label = self.metric_labels[key]
            value_label.configure(text=f"{values[key]:g}{units[key]}")
            if passed:
                status_label.configure(text="WITHIN RANGE", fg="#1c9b69")
            else:
                status_label.configure(text="OUTSIDE RANGE", fg="#d84c4c")

        if all(results.values()):
            self.overall_frame.configure(bg="#e8f7ef")
            self.overall_icon.configure(text="OK", bg="#e8f7ef", fg="#18875d")
            self.overall_label.configure(
                text="All readings are within demo ranges",
                bg="#e8f7ef",
                fg="#18875d",
            )
            self.recommendation.configure(
                text="The current readings pass all listed demo limits. Laboratory testing is still recommended for comprehensive safety verification.",
                bg="#edf8f3",
                fg="#4d7565",
            )
        else:
            failed = [name for name, passed in results.items() if not passed]
            self.overall_frame.configure(bg="#fff0ed")
            self.overall_icon.configure(text="!", bg="#fff0ed", fg="#d84c4c")
            self.overall_label.configure(
                text="Further testing recommended",
                bg="#fff0ed",
                fg="#c43c3c",
            )
            self.recommendation.configure(
                text="The " + ", ".join(failed) +
                " reading(s) are outside the demo range. Investigate the source and seek laboratory testing.",
                bg="#fff5f2",
                fg="#94534a",
            )

    def clear(self):
        placeholders = {"ph": "Enter pH", "tds": "Enter TDS",
                        "turbidity": "Enter turbidity"}
        for key, entry in self.entries.items():
            entry.delete(0, "end")
            entry.insert(0, placeholders[key])
            entry.configure(fg="#183b56")

        self.overall_frame.configure(bg="#eef6f8")
        self.overall_icon.configure(text="--", bg="#eef6f8", fg="#5a6c7d")
        self.overall_label.configure(text="Awaiting readings",
                                     bg="#eef6f8", fg="#183b56")
        for value_label, status_label in self.metric_labels.values():
            value_label.configure(text="--")
            status_label.configure(text="NOT CHECKED", fg="#8a9aa8")
        self.recommendation.configure(
            text="Enter the three readings and select Analyze water.",
            bg="#f7fafb",
            fg="#5a6c7d",
        )


def run_app():
    root = tk.Tk()
    app = WaterQualityApp(root)
    root.mainloop()


if __name__ == "__main__":
    run_app()
