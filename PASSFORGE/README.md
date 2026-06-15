# PassForge — Secure Password Generator

A secure and feature-rich password generator built with Python and Tkinter, designed to create strong, customizable passwords through an intuitive dark-themed graphical interface.

---

## Features

* Modern dark-themed Tkinter GUI
* Adjustable password length (6–64 characters)
* Toggle character sets:

  * Uppercase letters
  * Lowercase letters
  * Numbers
  * Symbols
* Exclude ambiguous characters such as `0`, `O`, `l`, and `I`
* Guaranteed password complexity
* Real-time password strength meter
* One-click copy to clipboard
* Password history for the last 20 generated passwords
* Click any previous password to copy it instantly

---

## Password Strength Levels

| Strength | Criteria                                                            |
| -------- | ------------------------------------------------------------------- |
| Weak     | Short passwords with limited character variety                      |
| Medium   | Moderate length with multiple character sets                        |
| Strong   | Long passwords containing uppercase, lowercase, digits, and symbols |

---

## How to Run

### Step 1 — Clone the repository

```bash
git clone https://github.com/gcj25/OIBSIP.git
cd OIBSIP/PASSFORGE
```

### Step 2 — Create and activate a virtual environment

```bash
python -m venv venv
```

Activate it:

* **Windows:**

```bash
venv\Scripts\activate
```

* **Mac/Linux:**

```bash
source venv/bin/activate
```

You should see `(venv)` appear at the beginning of your terminal.

### Step 3 — Install dependencies

```bash
pip install pyperclip
```

> **Note:** Tkinter is included with most Python installations by default.

### Step 4 — Run the application

```bash
python password_generator.py
```

✅ The PassForge GUI launches instantly. No server or internet connection is required.

---

## File Structure

## File Structure

```text
PASSFORGE/
├── password_generator.py   # Main application containing GUI and password logic
├── .gitignore             # Prevents unnecessary files from being tracked
└── README.md              # Project documentation
```


---

## How It Works

| Feature               | Implementation                                                  |
| --------------------- | --------------------------------------------------------------- |
| Password Generation   | `random.choice()` selects characters from active character sets |
| Randomization         | `random.shuffle()` randomizes character positions               |
| Guaranteed Complexity | At least one character from each selected category is included  |
| Strength Evaluation   | A 6-point scoring system evaluates password strength            |
| Clipboard Support     | `pyperclip.copy()` enables cross-platform copying               |
| Password History      | Generated passwords are stored temporarily in memory            |

---

## Technical Highlights

| Component          | Purpose                                     |
| ------------------ | ------------------------------------------- |
| Tkinter            | Builds the graphical user interface         |
| Random Module      | Generates secure randomized passwords       |
| Pyperclip          | Handles clipboard operations                |
| Event Handling     | Manages button clicks and user interactions |
| Dynamic Validation | Ensures valid password configurations       |

---

## Tech Stack

* **Python 3.x**
* **Tkinter** — Graphical User Interface
* **Random** — Password generation and shuffling
* **Pyperclip** — Clipboard support
* **Standard Python Libraries** — Includes modules such as `string`, `secrets`, and `collections` for character handling and application logic

---

## Security Considerations

* Passwords are generated locally on the user's machine
* No passwords are stored permanently
* No internet connection is required
* Character complexity improves resistance against brute-force attacks

---

## Development Setup

Create a `.gitignore` file to exclude virtual environments and cache files:

```gitignore
venv/
__pycache__/
*.pyc
```

This keeps the repository clean and ensures only the source code and documentation are uploaded to GitHub.

## Future Enhancements

* Password export to encrypted files
* Password entropy calculation
* Dark/Light theme switching
* Password generation using passphrases
* Integration with password managers
* Save encrypted password vault locally

---

## Author

**Grace Catherine J**
GitHub: https://github.com/gcj25

---

## License

This project is open source under the MIT License.
