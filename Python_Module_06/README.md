This project has been created as part of the 42 curriculum by jmunoz-j.

<div align="right">
  <strong>Languages:</strong>
  <a href="README.md">English</a> ｜ 
  <a href="README_es.md">Español</a>
</div>

# Code Nexus — Abstract Architecture, from Data Streams to Battle Strategies

> **Summary:** Master abstract base classes (`ABC`), method overriding, and subtype polymorphism, then apply architectural design patterns: structural typing (`Protocol`), abstract factories, capabilities, and interchangeable strategies. *(Version 1.0)*

---

## 📋 General Requirements

- **Python Version:** `3.10+`
- **Linter:** `flake8` compliant
- **Type Checking:** Full type annotations verified with `mypy` *(Note: `data_processor.py` includes an intentional `mypy` warning for testing invalid `ingest()`)*
- **Authorized Imports:** `abc` and `typing` only (no external libraries)

---

## 📂 Project Structure & Exercises

| Exercise | Files & Packages | Key Concepts |
| :--- | :--- | :--- |
| **Ex0: Data Processor** | `data_processor.py` | `DataProcessor` ABC (`validate`, `ingest`, `output`), `NumericProcessor`, `TextProcessor`, `LogProcessor` |
| **Ex1: Polymorphic Data Stream** | `data_stream.py` | `DataStream` routing mixed-type streams polymorphically (`register_processor`, `process_stream`, `print_processors_stats`) |
| **Ex2: Data Pipeline** | `data_pipeline.py` | `ExportPlugin` (`typing.Protocol`), duck typing, `output_pipeline()`, manual CSV & JSON export plugins |
| **Ex3: Entity Factories & Capabilities** | `ex3/`, `battle.py`, `capacitor.py` | Abstract Factory (`CreatureFactory`), `Creature` ABC, decoupled `TransformCapability` ABC |
| **Ex4: Abstract Strategy** | `ex4/`, `tournament.py` | Strategy pattern (`BattleStrategy`, `NormalStrategy`, `AggressiveStrategy`) with capability checks (`isinstance`) |

---

## 🚀 Usage

```bash
python3 data_processor.py
python3 data_stream.py
python3 data_pipeline.py
python3 battle.py
python3 capacitor.py
python3 tournament.py
```

Check code style and type hints:

```bash
flake8
mypy .
```
