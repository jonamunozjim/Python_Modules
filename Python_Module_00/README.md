This project has been created as part of the 42 curriculum by jmunoz-j.

<div align="right">
  <strong>Languages:</strong>
  <a href="README.md">English</a> ｜ 
  <a href="README_es.md">Español</a>
</div>

# Growing Code — Python Fundamentals Through Garden Data

> **Summary:** Discover Python's fundamental syntax and semantics by analyzing community garden data. Learn expressions, variables, functions, control flow, recursion, and type annotations while contributing to sustainable community initiatives. *(Version 3.0)*

---

## 📋 General Requirements

- **Python Version:** `3.10+`
- **Linter:** `flake8` compliant
- **Function-Only Files:** Each file must contain **only** the requested function (no `if __name__ == "__main__":` blocks or top-level calls)
- **Type Checking:** Type hints are optional in exercises 0–6 and **required** in exercise 7 (`mypy`)

---

## 📂 Project Structure & Exercises

| Exercise | Directory & File | Key Concepts |
| :--- | :--- | :--- |
| **Ex0: Hello Garden** | `ex0/ft_hello_garden.py` | Basic function definition and `print()` output |
| **Ex1: Garden Name** | `ex1/ft_garden_name.py` | Reading user input (`input()`) and formatted output |
| **Ex2: Garden Plot Area** | `ex2/ft_plot_area.py` | Integer conversion (`int()`), arithmetic expressions |
| **Ex3: Harvest Total** | `ex3/ft_harvest_total.py` | Variables and summing multiple inputs |
| **Ex4: Plant Age Check** | `ex4/ft_plant_age.py` | Conditional branching (`if`/`else`) |
| **Ex5: Water Reminder** | `ex5/ft_water_reminder.py` | Threshold comparisons and control flow |
| **Ex6: Count to Harvest** | `ex6/ft_count_harvest_iterative.py`, `ex6/ft_count_harvest_recursive.py` | Loops (`range()`) vs. recursion with helper functions |
| **Ex7: Seed Inventory** | `ex7/ft_seed_inventory.py` | String methods, unit handling, and `mypy` type annotations |

---

## 🚀 Usage

Functions can be tested interactively in Python or using the provided `main.py` helper script (in the same directory as the exercise files):

```bash
python3 main.py
```

Check code style and type hints:

```bash
flake8
mypy ex7/ft_seed_inventory.py
```
