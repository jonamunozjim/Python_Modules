This project has been created as part of the 42 curriculum by jmunoz-j.

<div align="right">
  <strong>Languages:</strong>
  <a href="README.md">English</a> ｜ 
  <a href="README_es.md">Español</a>
</div>

# Cosmic Data — Discover Pydantic Models & Validation

> **Summary:** Master Pydantic v2 data validation through space-themed exercises. Learn to create robust models with `BaseModel` and `Field`, implement custom business rules with `@model_validator`, and handle nested structures while managing cosmic data streams. *(Version 3.0)*

---

## 📋 General Requirements

- **Python Version:** `3.10+`
- **Virtual Environment:** `venv`, `virtualenv`, or `conda`
- **Dependencies:** `pydantic` (`2.x`) installed via `pip`
- **Linter:** `flake8` compliant
- **Type Checking:** Full type annotations verified with `mypy`
- **Pydantic v2 Syntax:** Use `@model_validator(mode='after')` instead of deprecated v1 `@validator`

---

## 📂 Project Structure & Exercises

| Exercise | Directory & File | Key Concepts |
| :--- | :--- | :--- |
| **Ex0: Space Station Data** | `ex0/space_station.py` | `SpaceStation` (`BaseModel`), `Field(...)` constraints, automatic type conversion (`datetime`) |
| **Ex1: Alien Contact Logs** | `ex1/alien_contact.py` | `ContactType` (`Enum`), `AlienContact` model, custom business rules with `@model_validator(mode='after')` |
| **Ex2: Space Crew Management** | `ex2/space_crew.py` | `Rank` (`Enum`), `CrewMember` & nested `SpaceMission` models, cross-field safety validation |

---

## 🚀 Setup & Usage

```bash
python3 -m venv venv
source venv/bin/activate
pip install pydantic
```

Run the demonstration scripts:

```bash
python3 ex0/space_station.py
python3 ex1/alien_contact.py
python3 ex2/space_crew.py
```

Check code style and type hints:

```bash
flake8
mypy .
```
