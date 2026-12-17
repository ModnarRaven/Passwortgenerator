import tkinter as tk
from tkinter import messagebox, ttk

from .generator import generate_password


class PasswordGeneratorGUI:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Passwortgenerator")
        self.root.resizable(False, False)

        self.length = tk.StringVar(value="16")
        self.count = tk.StringVar(value="1")
        self.include_lowercase = tk.BooleanVar(value=True)
        self.include_uppercase = tk.BooleanVar(value=True)
        self.include_digits = tk.BooleanVar(value=True)
        self.include_symbols = tk.BooleanVar(value=True)
        self.exclude_ambiguous = tk.BooleanVar(value=False)

        self._create_widgets()

    def _create_widgets(self) -> None:
        frame = ttk.Frame(self.root, padding=20)
        frame.grid(row=0, column=0, sticky="nsew")

        ttk.Label(
            frame,
            text="Passwortgenerator",
            font=("Arial", 18, "bold"),
        ).grid(row=0, column=0, columnspan=2, pady=(0, 15))

        ttk.Label(frame, text="Anzahl Zeichen:").grid(
            row=1,
            column=0,
            sticky="w",
            pady=4,
        )
        ttk.Spinbox(
            frame,
            from_=4,
            to=128,
            textvariable=self.length,
            width=8,
        ).grid(row=1, column=1, sticky="w", pady=4)

        ttk.Label(frame, text="Anzahl Passwörter:").grid(
            row=2,
            column=0,
            sticky="w",
            pady=4,
        )
        ttk.Spinbox(
            frame,
            from_=1,
            to=20,
            textvariable=self.count,
            width=8,
        ).grid(row=2, column=1, sticky="w", pady=4)

        options = ttk.LabelFrame(frame, text="Zeichenoptionen", padding=10)
        options.grid(
            row=3,
            column=0,
            columnspan=2,
            sticky="ew",
            pady=10,
        )

        ttk.Checkbutton(
            options,
            text="Kleinbuchstaben (a-z)",
            variable=self.include_lowercase,
        ).grid(row=0, column=0, sticky="w")
        ttk.Checkbutton(
            options,
            text="Großbuchstaben (A-Z)",
            variable=self.include_uppercase,
        ).grid(row=1, column=0, sticky="w")
        ttk.Checkbutton(
            options,
            text="Ziffern (0-9)",
            variable=self.include_digits,
        ).grid(row=2, column=0, sticky="w")
        ttk.Checkbutton(
            options,
            text="Sonderzeichen",
            variable=self.include_symbols,
        ).grid(row=3, column=0, sticky="w")
        ttk.Checkbutton(
            options,
            text="Mehrdeutige Zeichen ausschließen",
            variable=self.exclude_ambiguous,
        ).grid(row=4, column=0, sticky="w")

        ttk.Button(
            frame,
            text="Passwort erzeugen",
            command=self.generate,
        ).grid(row=4, column=0, columnspan=2, sticky="ew", pady=(5, 10))

        self.output = tk.Text(frame, width=48, height=6, wrap="none")
        self.output.grid(row=5, column=0, columnspan=2, sticky="ew")
        self.output.configure(state="disabled")

        ttk.Button(
            frame,
            text="In Zwischenablage kopieren",
            command=self.copy_to_clipboard,
        ).grid(row=6, column=0, columnspan=2, sticky="ew", pady=(10, 0))

    def generate(self) -> None:
        try:
            length = int(self.length.get())
            count = int(self.count.get())
            if count < 1:
                raise ValueError("Die Anzahl der Passwörter muss mindestens 1 sein.")

            passwords = [
                generate_password(
                    length,
                    include_lowercase=self.include_lowercase.get(),
                    include_uppercase=self.include_uppercase.get(),
                    include_digits=self.include_digits.get(),
                    include_symbols=self.include_symbols.get(),
                    exclude_ambiguous=self.exclude_ambiguous.get(),
                )
                for _ in range(count)
            ]
        except ValueError as error:
            messagebox.showerror("Eingabefehler", str(error))
            return

        self.output.configure(state="normal")
        self.output.delete("1.0", tk.END)
        self.output.insert("1.0", "\n".join(passwords))
        self.output.configure(state="disabled")

    def copy_to_clipboard(self) -> None:
        password_text = self.output.get("1.0", tk.END).strip()
        if not password_text:
            messagebox.showwarning("Keine Passwörter", "Noch keine Passwörter erzeugt.")
            return

        self.root.clipboard_clear()
        self.root.clipboard_append(password_text)


def main() -> None:
    root = tk.Tk()
    PasswordGeneratorGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()

