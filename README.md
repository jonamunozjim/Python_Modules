This project has been created as part of the 42 curriculum by jmunoz-j.

<div align="right">
  <strong>Languages:</strong>
  <a href="README.md">English</a> ｜ 
  <a href="README_es.md">Español</a>
</div>

# 42 Python Modules

> **Summary:** Complete progression through the 42 Python curriculum, from fundamental syntax and Object-Oriented Programming to exception handling, data structures, file I/O, packaging, abstract design patterns, and data validation with Pydantic v2.

---

## 📚 Modules Overview

| Module | Title | Key Topics | Documentation |
| :--- | :--- | :--- | :--- |
| **00** | **Growing Code** | Python basics, functions, control flow, recursion, basic type hints | [Python_Module_00/README.md](Python_Module_00/README.md) |
| **01** | **Code Cultivation** | Object-Oriented Programming (OOP), encapsulation, inheritance, `super()`, nested classes | [Python_Module_01/README.md](Python_Module_01/README.md) |
| **02** | **Garden Guardian** | Exception handling (`try`/`except`/`finally`/`raise`), custom exception hierarchies | [Python_Module_02/README.md](Python_Module_02/README.md) |
| **03** | **Data Quest** | Collections (`list`, `tuple`, `set`, `dict`), generators (`yield`), comprehensions | [Python_Module_03/README.md](Python_Module_03/README.md) |
| **04** | **Data Archivist** | File operations (`open`, `read`, `write`), standard streams (`stdin`/`stdout`/`stderr`), `with` | [Python_Module_04/README.md](Python_Module_04/README.md) |
| **05bis** | **The Codex** | Virtual environments (`venv`), `pip` & `Poetry`, `.env`, packages (`__init__.py`), imports | [Python_Module_05bis/README.md](Python_Module_05/README.md) |
| **06bis** | **Code Nexus** | Abstract classes (`ABC`), `Protocol` (duck typing), Abstract Factory, capabilities, Strategy | [Python_Module_06bis/README.md](Python_Module_06/README.md) |
| **09** | **Cosmic Data** | Pydantic v2 (`BaseModel`, `Field`, `@model_validator`), nested models & validation | [Python_Module_09/README.md](Python_Module_09/README.md) |

---

## 🛠️ Standards & Tooling

- **Python Version:** `3.10+`
- **Code Style:** [`flake8`](https://flake8.pycqa.org/)
- **Static Type Checking:** [`mypy`](https://mypy-lang.org/)
- **Environment & Packaging:** `venv`, `pip`, `Poetry`, `python-dotenv`, `pydantic` (`2.x`)

```bash
flake8
mypy .
```
