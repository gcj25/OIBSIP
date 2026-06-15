import tkinter as tk
from tkinter import ttk, messagebox
import random
import string
import pyperclip

# ─────────────────────────────────────────────
#  Colour palette
# ─────────────────────────────────────────────
BG        = "#0f0f1a"   # near-black background
SURFACE   = "#1a1a2e"   # card surface
BORDER    = "#2a2a4a"   # subtle borders
ACCENT    = "#7c3aed"   # violet accent
ACCENT_LT = "#a855f7"   # lighter violet for hover
GREEN     = "#22c55e"   # strength: strong
YELLOW    = "#eab308"   # strength: medium
RED       = "#ef4444"   # strength: weak
FG        = "#e2e8f0"   # primary text
FG_DIM    = "#94a3b8"   # secondary text
FONT      = "Segoe UI"


# ─────────────────────────────────────────────
#  Password logic
# ─────────────────────────────────────────────
def build_charset(use_upper, use_lower, use_digits, use_symbols, exclude_chars):
    charset = ""
    if use_upper:   charset += string.ascii_uppercase
    if use_lower:   charset += string.ascii_lowercase
    if use_digits:  charset += string.digits
    if use_symbols: charset += string.punctuation
    # Remove excluded characters
    charset = "".join(c for c in charset if c not in exclude_chars)
    return charset


def generate_password(length, use_upper, use_lower, use_digits, use_symbols, exclude_chars):
    charset = build_charset(use_upper, use_lower, use_digits, use_symbols, exclude_chars)
    if not charset:
        return None, "Select at least one character type."

    # Guarantee at least one character from each selected group
    guaranteed = []
    if use_upper:
        pool = [c for c in string.ascii_uppercase if c not in exclude_chars]
        if pool: guaranteed.append(random.choice(pool))
    if use_lower:
        pool = [c for c in string.ascii_lowercase if c not in exclude_chars]
        if pool: guaranteed.append(random.choice(pool))
    if use_digits:
        pool = [c for c in string.digits if c not in exclude_chars]
        if pool: guaranteed.append(random.choice(pool))
    if use_symbols:
        pool = [c for c in string.punctuation if c not in exclude_chars]
        if pool: guaranteed.append(random.choice(pool))

    remaining = length - len(guaranteed)
    if remaining < 0:
        remaining = 0
    rest = [random.choice(charset) for _ in range(remaining)]
    password_list = guaranteed + rest
    random.shuffle(password_list)
    return "".join(password_list), None


def password_strength(password):
    score = 0
    if len(password) >= 8:  score += 1
    if len(password) >= 14: score += 1
    if any(c in string.ascii_uppercase for c in password): score += 1
    if any(c in string.ascii_lowercase for c in password): score += 1
    if any(c in string.digits for c in password):          score += 1
    if any(c in string.punctuation for c in password):     score += 1

    if score <= 2:   return "Weak",   RED,    score
    elif score <= 4: return "Medium", YELLOW, score
    else:            return "Strong", GREEN,  score


# ─────────────────────────────────────────────
#  App
# ─────────────────────────────────────────────
class PasswordGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PassForge — Password Generator")
        self.root.geometry("560x680")
        self.root.resizable(False, False)
        self.root.configure(bg=BG)

        self.history = []   # stores generated passwords
        self._build_ui()

    # ── UI construction ──────────────────────
    def _build_ui(self):
        # Header
        hdr = tk.Frame(self.root, bg=ACCENT, pady=18)
        hdr.pack(fill=tk.X)
        tk.Label(hdr, text="🔐  PassForge", font=(FONT, 20, "bold"),
                 bg=ACCENT, fg="#ffffff").pack()
        tk.Label(hdr, text="Generate strong, secure passwords instantly",
                 font=(FONT, 10), bg=ACCENT, fg="#ddd6fe").pack()

        # Main card
        card = tk.Frame(self.root, bg=SURFACE, padx=28, pady=22)
        card.pack(fill=tk.BOTH, expand=True, padx=20, pady=16)

        # ── Length slider ──
        self._section_label(card, "Password Length")
        length_row = tk.Frame(card, bg=SURFACE)
        length_row.pack(fill=tk.X, pady=(4, 12))

        self.length_var = tk.IntVar(value=16)
        self.length_label = tk.Label(length_row, text="16", font=(FONT, 14, "bold"),
                                     bg=SURFACE, fg=ACCENT_LT, width=3)
        self.length_label.pack(side=tk.RIGHT)

        slider = tk.Scale(
            length_row, from_=6, to=64,
            orient=tk.HORIZONTAL, variable=self.length_var,
            command=self._on_length_change,
            bg=SURFACE, fg=FG, troughcolor=BORDER,
            activebackground=ACCENT, highlightthickness=0,
            sliderrelief=tk.FLAT, bd=0, showvalue=False
        )
        slider.pack(side=tk.LEFT, fill=tk.X, expand=True)

        # ── Character types ──
        self._section_label(card, "Character Types")
        types_frame = tk.Frame(card, bg=SURFACE)
        types_frame.pack(fill=tk.X, pady=(4, 12))

        self.use_upper   = tk.BooleanVar(value=True)
        self.use_lower   = tk.BooleanVar(value=True)
        self.use_digits  = tk.BooleanVar(value=True)
        self.use_symbols = tk.BooleanVar(value=False)

        checks = [
            ("A–Z  Uppercase", self.use_upper),
            ("a–z  Lowercase", self.use_lower),
            ("0–9  Numbers",   self.use_digits),
            ("!@#  Symbols",   self.use_symbols),
        ]
        for col, (label, var) in enumerate(checks):
            self._check(types_frame, label, var).grid(row=0, column=col, padx=6, sticky="w")

        # ── Exclude characters ──
        self._section_label(card, "Exclude Characters  (type any chars to skip)")
        self.exclude_var = tk.StringVar()
        exc_entry = tk.Entry(
            card, textvariable=self.exclude_var,
            bg=BORDER, fg=FG, insertbackground=FG,
            font=(FONT, 11), relief=tk.FLAT, bd=0
        )
        exc_entry.pack(fill=tk.X, ipady=7, pady=(4, 12))

        # ── Generate button ──
        gen_btn = tk.Button(
            card, text="⚡  Generate Password",
            font=(FONT, 12, "bold"),
            bg=ACCENT, fg="#ffffff", activebackground=ACCENT_LT,
            relief=tk.FLAT, bd=0, cursor="hand2", pady=10,
            command=self.generate
        )
        gen_btn.pack(fill=tk.X, pady=(4, 16))

        # ── Output ──
        self._section_label(card, "Generated Password")
        out_frame = tk.Frame(card, bg=BORDER, padx=2, pady=2)
        out_frame.pack(fill=tk.X, pady=(4, 6))

        self.output_var = tk.StringVar()
        out_entry = tk.Entry(
            out_frame, textvariable=self.output_var,
            font=("Consolas", 13), bg=SURFACE, fg=ACCENT_LT,
            insertbackground=ACCENT_LT, relief=tk.FLAT, bd=0,
            state="readonly", readonlybackground=SURFACE
        )
        out_entry.pack(fill=tk.X, ipady=9, padx=6)

        # ── Strength bar ──
        strength_row = tk.Frame(card, bg=SURFACE)
        strength_row.pack(fill=tk.X, pady=(2, 10))
        tk.Label(strength_row, text="Strength:", font=(FONT, 10),
                 bg=SURFACE, fg=FG_DIM).pack(side=tk.LEFT)
        self.strength_label = tk.Label(strength_row, text="—",
                                       font=(FONT, 10, "bold"), bg=SURFACE, fg=FG_DIM)
        self.strength_label.pack(side=tk.LEFT, padx=6)

        self.bar_canvas = tk.Canvas(strength_row, bg=BORDER, height=8,
                                    highlightthickness=0, bd=0)
        self.bar_canvas.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(6, 0))

        # ── Copy + History buttons ──
        btn_row = tk.Frame(card, bg=SURFACE)
        btn_row.pack(fill=tk.X, pady=(0, 12))

        self._action_btn(btn_row, "📋  Copy to Clipboard", self.copy_password).pack(
            side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 6))
        self._action_btn(btn_row, "🕘  History", self.show_history).pack(
            side=tk.LEFT, expand=True, fill=tk.X)

    # ── Helpers ──────────────────────────────
    def _section_label(self, parent, text):
        tk.Label(parent, text=text, font=(FONT, 9, "bold"),
                 bg=SURFACE, fg=FG_DIM).pack(anchor="w")

    def _check(self, parent, text, var):
        return tk.Checkbutton(
            parent, text=text, variable=var,
            font=(FONT, 10), bg=SURFACE, fg=FG,
            selectcolor=ACCENT, activebackground=SURFACE,
            activeforeground=FG, relief=tk.FLAT, bd=0
        )

    def _action_btn(self, parent, text, cmd):
        return tk.Button(
            parent, text=text, font=(FONT, 10),
            bg=BORDER, fg=FG, activebackground=ACCENT,
            activeforeground="#fff", relief=tk.FLAT, bd=0,
            cursor="hand2", pady=7, command=cmd
        )

    def _on_length_change(self, val):
        self.length_label.config(text=str(int(float(val))))

    # ── Core actions ─────────────────────────
    def generate(self):
        pwd, err = generate_password(
            length       = self.length_var.get(),
            use_upper    = self.use_upper.get(),
            use_lower    = self.use_lower.get(),
            use_digits   = self.use_digits.get(),
            use_symbols  = self.use_symbols.get(),
            exclude_chars= self.exclude_var.get()
        )
        if err:
            messagebox.showwarning("PassForge", err)
            return

        self.output_var.set(pwd)
        self.history.insert(0, pwd)
        if len(self.history) > 20:
            self.history = self.history[:20]
        self._update_strength(pwd)

    def _update_strength(self, password):
        label, colour, score = password_strength(password)
        self.strength_label.config(text=label, fg=colour)

        # Draw bar
        self.bar_canvas.update_idletasks()
        w = self.bar_canvas.winfo_width()
        self.bar_canvas.delete("all")
        fill_w = int(w * (score / 6))
        self.bar_canvas.create_rectangle(0, 0, fill_w, 8, fill=colour, outline="")

    def copy_password(self):
        pwd = self.output_var.get()
        if not pwd:
            messagebox.showinfo("PassForge", "Generate a password first.")
            return
        try:
            pyperclip.copy(pwd)
            messagebox.showinfo("PassForge", "✅ Password copied to clipboard!")
        except Exception:
            messagebox.showerror("PassForge",
                "Could not copy.\nInstall pyperclip: pip install pyperclip")

    def show_history(self):
        if not self.history:
            messagebox.showinfo("PassForge", "No passwords generated yet.")
            return

        win = tk.Toplevel(self.root)
        win.title("Password History")
        win.geometry("420x380")
        win.configure(bg=BG)
        win.resizable(False, False)

        tk.Label(win, text="🕘  Recent Passwords", font=(FONT, 13, "bold"),
                 bg=BG, fg=FG).pack(pady=(16, 8))
        tk.Label(win, text="Click any password to copy it",
                 font=(FONT, 9), bg=BG, fg=FG_DIM).pack()

        listbox = tk.Listbox(
            win, font=("Consolas", 11),
            bg=SURFACE, fg=ACCENT_LT,
            selectbackground=ACCENT, selectforeground="#fff",
            relief=tk.FLAT, bd=0, activestyle="none",
            highlightthickness=0
        )
        listbox.pack(fill=tk.BOTH, expand=True, padx=16, pady=12)

        for p in self.history:
            listbox.insert(tk.END, "  " + p)

        def on_select(event):
            sel = listbox.curselection()
            if sel:
                pwd = self.history[sel[0]]
                try:
                    pyperclip.copy(pwd)
                    win.title("Copied! ✅")
                except Exception:
                    pass

        listbox.bind("<<ListboxSelect>>", on_select)

        tk.Button(win, text="Close", font=(FONT, 10),
                  bg=BORDER, fg=FG, relief=tk.FLAT, bd=0,
                  cursor="hand2", pady=6, command=win.destroy
                  ).pack(fill=tk.X, padx=16, pady=(0, 16))


# ─────────────────────────────────────────────
#  Entry point
# ─────────────────────────────────────────────
if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGeneratorApp(root)
    root.mainloop()