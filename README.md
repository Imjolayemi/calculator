# 🐍 Python CLI Calculator

![Language](https://img.shields.io/badge/Language-Python_3.x-blue.svg) ![License](https://img.shields.io/badge/License-MIT-green.svg) ![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-brightgreen.svg)

## 📖 Description
**Python CLI Calculator** is a command-line application that performs arithmetic operations. It is designed to be lightweight, efficient, and robust. 

Unlike a standard script that runs once and exits, this calculator features an **interactive loop**, allowing the user to perform multiple calculations in a single session. It also includes error handling to manage invalid inputs and division by zero gracefully.

## ✨ Key Features
* **➕ Basic Arithmetic:** Supports Addition, Subtraction, Multiplication, and Division.
* **🔄 Continuous Session:** Keeps running until the user explicitly types 'exit' or 'quit'.
* **🛡️ Error Handling:** * Catches `ZeroDivisionError` so the app doesn't crash.
    * Catches `ValueError` if a user types text instead of a number.
* **🧹 Clean Interface:** formatted terminal output for easy reading.

## ⚙️ Prerequisites
Before you begin, ensure you have met the following requirements:
* You have installed **Python 3.0** or later.
* You have a basic terminal/command prompt available (Windows CMD, PowerShell, macOS Terminal, or Linux Bash).

## 🚀 Installation & Usage

1.  **Clone the repository**
    ```bash
    git clone [https://github.com/your-username/python-cli-calculator.git](https://github.com/your-username/python-cli-calculator.git)
    ```

2.  **Navigate to the project directory**
    ```bash
    cd python-cli-calculator
    ```

3.  **Run the application**
    ```bash
    python main.py
    ```
    *(Note: Depending on your system setup, you might need to use `python3 main.py`)*

## 🖥️ Usage Example
Here is what the application looks like when running:

```text
====================================
   PY CALCULATOR - COMMAND LINE
====================================
Select operation:
1. Add (+)
2. Subtract (-)
3. Multiply (*)
4. Divide (/)
Q. Quit

Enter choice (1/2/3/4/Q): 1
------------------------------------
Enter first number: 15
Enter second number: 10
------------------------------------
✅ Result: 15.0 + 10.0 = 25.0
------------------------------------