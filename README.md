# 🏧 ATM System (Python)

A beginner-friendly **ATM System** built in Python using **OOP concepts**.  
This project simulates a simple ATM machine where users can check balance, deposit, and withdraw money.

---

## 🔹 Features
- **Check Balance** → View your current account balance (getter property).  
- **Deposit Money** → Add funds with validation (no negative or zero deposits).  
- **Withdraw Money** → Withdraw funds with rules:  
  - Amount must be positive  
  - Must not exceed balance  
- **Error Handling** → Prevents invalid inputs and non-integer menu choices.  

---

## 🔹 Concepts Used
- **Encapsulation** → `__balance` is kept private.  
- **Getter (@property)** → Safely fetch the account balance.  
- **Setter-like Methods** → `deposit()` and `withdraw()` ensure validation before updating balance.  
- **Exception Handling** → `try-except` handles invalid inputs gracefully.  
- **Loop & Menu System** → Provides continuous user interaction until exit.  

---

## 🚀 How to Run
1. Clone this repository or download the project files.  
   ```bash
   git clone https://github.com/rbencodez-ai/python-atm-system.git