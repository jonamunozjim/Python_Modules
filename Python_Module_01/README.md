This project has been created as part of the 42 curriculum by jmunoz-j.

<div align="right">
  <strong>Languages:</strong>
  <a href="README.md">English</a> ｜ 
  <a href="README_es.md">Español</a>
</div>

# Code Cultivation — Object-Oriented Garden Systems

> **Summary:** Build a comprehensive digital garden ecosystem while discovering Python program structure and Object-Oriented Programming (OOP). Create tools to manage community gardens efficiently through data-driven approaches. *(Version 3.2)*

---

## 📋 General Requirements

- **Python Version:** `3.10+`
- **Linter:** `flake8` compliant
- **Type Checking:** Full type annotations verified with `mypy`
- **Naming Conventions:** `PascalCase` for classes, `snake_case` for functions and variables
- **Entry Point:** Exercises use `if __name__ == "__main__":` blocks for execution and testing

---

## 📂 Project Structure & Exercises

| Exercise | Directory & File | Key Concepts |
| :--- | :--- | :--- |
| **Ex0: Planting Your First Seed** | `ex0/ft_garden_intro.py` | Script entry point (`if __name__ == "__main__":`), variables, shebang (`#!`) |
| **Ex1: Garden Data Organizer** | `ex1/ft_garden_data.py` | Basic `Plant` class, attributes (`name`, `height`, `age`), `show()` method |
| **Ex2: Plant Growth Simulator** | `ex2/ft_plant_growth.py` | Object state mutation via `grow()` and `age()` methods over a 7-day simulation |
| **Ex3: Plant Factory** | `ex3/ft_plant_factory.py` | Streamlined object instantiation and initialization (`__init__`) |
| **Ex4: Garden Security System** | `ex4/ft_garden_security.py` | Encapsulation (protected attributes), getters/setters (`get_*`, `set_*`), validation |
| **Ex5: Specialized Plant Types** | `ex5/ft_plant_types.py` | Inheritance (`Flower`, `Tree`, `Vegetable`), `super()`, method overriding |
| **Ex6: Garden Analytics** | `ex6/ft_garden_analytics.py` | `@staticmethod`, `@classmethod`, multi-level inheritance (`Seed`), nested stats class |

---

## 🚀 Usage

Run any exercise directly with Python 3:

```bash
python3 ex0/ft_garden_intro.py
python3 ex1/ft_garden_data.py
python3 ex2/ft_plant_growth.py
python3 ex3/ft_plant_factory.py
python3 ex4/ft_garden_security.py
python3 ex5/ft_plant_types.py
python3 ex6/ft_garden_analytics.py
```

Check code style and type hints:

```bash
flake8
mypy .
```
