This project has been created as part of the 42 curriculum by jmunoz-j.

<div align="right">
  <strong>Languages:</strong>
  <a href="README.md">English</a> ｜ 
  <a href="README_es.md">Español</a>
</div>

# Data Quest — Mastering Python Collections

> **Summary:** Journey through the digital realm as a data engineer! Master Python's core data structures—lists, tuples, sets, dictionaries, generators, and comprehensions—while building and processing game analytics data. *(Version 3.1)*

---

## 📋 General Requirements

- **Python Version:** `3.10+`
- **Linter:** `flake8` compliant
- **Type Checking:** Full type hints verified with `mypy`
- **Constraints:** No file I/O operations allowed; all data is processed in-memory or via command-line arguments (`sys.argv`)

---

## 📂 Project Structure & Exercises

| Exercise | Directory & File | Key Concepts |
| :--- | :--- | :--- |
| **Ex0: Command Quest** | `ex0/ft_command_quest.py` | `lists`, `sys.argv` command-line argument parsing |
| **Ex1: Score Cruncher** | `ex1/ft_score_analytics.py` | `lists`, `try`/`except` input validation, basic analytics (`sum`, `min`, `max`, range) |
| **Ex2: Position Tracker** | `ex2/ft_coordinate_system.py` | `tuples`, 3D coordinates `(x, y, z)`, Euclidean distance with `math.sqrt()` |
| **Ex3: Achievement Hunter** | `ex3/ft_achievement_tracker.py` | `sets`, `union()`, `intersection()`, `difference()` across player achievements |
| **Ex4: Inventory Master** | `ex4/ft_inventory_system.py` | `dictionaries`, parsing `<item>:<qty>`, percentages, most/least abundant items |
| **Ex5: Stream Wizard** | `ex5/ft_data_stream.py` | `generators` (`yield`, `typing.Generator`), `next()`, on-demand event streams |
| **Ex6: Data Alchemist** | `ex6/ft_data_alchemist.py` | List & dictionary comprehensions for filtering and transforming data |

---

## 🚀 Usage

```bash
python3 ex0/ft_command_quest.py hello world 42
python3 ex1/ft_score_analytics.py 1500 2300 1800 2100 1950
python3 ex2/ft_coordinate_system.py
python3 ex3/ft_achievement_tracker.py
python3 ex4/ft_inventory_system.py sword:1 potion:5 shield:2 armor:3 helmet:1
python3 ex5/ft_data_stream.py
python3 ex6/ft_data_alchemist.py
```

Check code style and type hints:

```bash
flake8
mypy .
```
