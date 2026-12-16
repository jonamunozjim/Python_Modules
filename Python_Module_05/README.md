This project has been created as part of the 42 curriculum by jmunoz-j.

<div align="right">
  <strong>Languages:</strong>
  <a href="README.md">English</a> ｜ 
  <a href="README_es.md">Español</a>
</div>

# The Codex — Packages, Environments and the Alchemist's Toolchain

> **Summary:** Set up an isolated virtual environment, manage dependencies with `pip` and `Poetry`, handle secrets safely via `.env` files, and organize code into Python packages while mastering `__init__.py`, absolute vs. relative imports, and circular dependencies. *(Version 1.0)*

---

## 📋 General Requirements

- **Python Version:** `3.10+`
- **Linter:** `flake8` compliant
- **Type Checking:** Full type annotations verified with `mypy` *(Note: intentional error in `ft_alembic_1.py`)*
- **Restrictions:** Modifying `sys.path` is forbidden; do not commit virtual environments or `.env` files

---

## 📂 Project Structure & Exercises

| Exercise | Files & Directories | Key Concepts |
| :--- | :--- | :--- |
| **Ex0: The Sealed Laboratory** | `ex0/construct.py`, `ex0/loading.py`, `ex0/requirements.txt`, `ex0/pyproject.toml` | Virtual environments (`venv`), dependency management (`pip` vs `Poetry`) |
| **Ex1: The Oracle** | `ex1/oracle.py`, `ex1/requirements.txt`, `ex1/.env.example`, `ex1/.gitignore` | Environment variables, `python-dotenv`, dev vs prod config, secret hygiene |
| **Ex2: The Alembic** | `elements.py`, `alchemy/__init__.py`, `alchemy/elements.py`, `ft_alembic_0.py`, `ft_alembic_1.py` | Root vs package imports, controlling package exposure with `__init__.py` |
| **Ex3: Distillation and Transmutation** | `alchemy/potions.py`, `alchemy/transmutation/`, `ft_distillation_0.py`, `ft_transmutation_0.py` | Nested subpackages, absolute vs relative imports |
| **Ex4: Avoid the Explosion** | `alchemy/grimoire/` (`light_*`, `dark_*`), `ft_kaboom_0.py`, `ft_kaboom_1.py` | Understanding and resolving circular import dependencies |

---

## 🚀 Usage

```bash
# Ex0: Virtual Environment & Dependencies
python3 ex0/construct.py
python3 -m venv lab_env && source lab_env/bin/activate
pip install -r ex0/requirements.txt
python3 ex0/loading.py

# Ex1: Environment Configuration
cp ex1/.env.example ex1/.env
python3 ex1/oracle.py

# Ex2 – Ex4: Packages & Imports (run from repository root)
python3 ft_alembic_0.py
python3 ft_alembic_1.py
python3 ft_distillation_0.py
python3 ft_transmutation_0.py
python3 ft_kaboom_0.py
python3 ft_kaboom_1.py
```

Check code style and type hints:

```bash
flake8
mypy .
```
