 🧮 MVC Calculator (PyQt6)

A simple graphical calculator built with **Python** and **PyQt6**, using the **MVC (Model–View–Controller)** architecture.

This project demonstrates clean separation between **application logic**, **user interface**, and **control flow**.

---

# 📂 Project Structure

```
calculator/
│
├── main.py # Application entry point
├── controller.py # Controller (connects Model and View)
├── model.py # Calculator logic
├── view.py # PyQt6 user interface
│
└── ui/
└── button.py # Button component (optional)
```

---

# 🏗 MVC Architecture

## Model
File: `model.py`

Responsible for:

- storing the current expression
- performing calculations
- safely parsing mathematical expressions using `ast`

---

## View
File: `view.py`

Handles the **graphical user interface**:

- main window
- calculator display
- buttons

Built with **PyQt6**.

---

## Controller
File: `controller.py`

Connects **Model** and **View**.

Handles:

- button clicks
- expression input
- calculation logic
- updating the display

---

# ⚙️ Installation

## 1. Clone the repository

bash
git clone https://github.com/yourusername/mvc-calculator.git

cd mvc-calculator

2. Install dependencies

pip install PyQt6



▶️ Run the Application

python main.py
⌨️ Supported Operations



The calculator supports:

```
+
-
*
/
()
.
```


This project does not use eval().
Instead, it uses Python's AST parser to safely evaluate expressions.

Only the following are allowed:
numbers,
arithmetic operators,
parentheses

This prevents execution of arbitrary Python code.

Interface Features

The calculator interface includes:
expression display,
numeric buttons,
arithmetic operators,
clear button (C),
backspace (⌫),
calculate (=)
