This project has been created as part of the 42 curriculum by jmunoz-j.

<div align="right">
  <strong>Languages:</strong>
  <a href="README.md">English</a> ｜ 
  <a href="README_es.md">Español</a>
</div>

# Garden Guardian — Data Engineering for Smart Agriculture

> **Summary:** Build resilient data pipelines for a smart garden! Learn to handle sensor failures, process agricultural data streams, and create robust monitoring systems using Python exception handling. *(Version 3.0)*

---

## 📋 General Requirements

- **Python Version:** `3.10+`
- **Linter:** `flake8` compliant
- **Type Checking:** Full type annotations verified with `mypy` *(Note: `ex2` intentionally triggers a `TypeError` for testing purposes)*
- **Resilience:** Programs must handle exceptions gracefully (`try`, `except`, `finally`, `raise`) and never crash

---

## 📂 Project Structure & Exercises

| Exercise | Directory & File | Key Concepts |
| :--- | :--- | :--- |
| **Ex0: Agricultural Data Validation** | `ex0/ft_first_exception.py` | Basic `try`/`except` handling invalid temperature input (`input_temperature`) |
| **Ex1: Agricultural Data Validation Pipeline** | `ex1/ft_raise_exception.py` | Raising exceptions (`raise`) for out-of-range values (`0°C` to `40°C`) |
| **Ex2: Different Types of Problems** | `ex2/ft_different_errors.py` | Handling `ValueError`, `ZeroDivisionError`, `FileNotFoundError`, and `TypeError` |
| **Ex3: Making Your Own Error Types** | `ex3/ft_custom_errors.py` | Custom exception hierarchy: `GardenError`, `PlantError`, `WaterError` |
| **Ex4: Finally Block - Always Clean Up** | `ex4/ft_finally_block.py` | Resource cleanup with `finally` in `test_watering_system()` |

---

## 🚀 Usage

Run any exercise with Python 3:

```bash
python3 ex0/ft_first_exception.py
python3 ex1/ft_raise_exception.py
python3 ex2/ft_different_errors.py
python3 ex3/ft_custom_errors.py
python3 ex4/ft_finally_block.py
```

Check code style and type hints:

```bash
flake8
mypy .
```
