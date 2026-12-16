This project has been created as part of the 42 curriculum by jmunoz-j.

<div align="right">
  <strong>Languages:</strong>
  <a href="README.md">English</a> ｜ 
  <a href="README_es.md">Español</a>
</div>

# Data Archivist — Digital Preservation in the Cyber Archives

> **Summary:** Preserve digital knowledge by mastering file operations, managing standard I/O data streams (`stdin`, `stdout`, `stderr`), and building robust archival systems that protect information using context managers. *(Version 3.0)*

---

## 📋 General Requirements

- **Python Version:** `3.10+`
- **Linter:** `flake8` compliant
- **Type Checking:** Full type hints verified with `mypy`
- **Error Handling:** Graceful exception handling for missing or inaccessible files
- **Constraint:** The `with` statement is introduced in Exercise 3 and must not be used in Exercises 0–2

---

## 📂 Project Structure & Exercises

| Exercise | Directory & File | Key Concepts |
| :--- | :--- | :--- |
| **Ex0: Ancient Text Recovery** | `ex0/ft_ancient_text.py` | Opening, reading, and closing files (`open()`, `read()`, `close()`, `typing.IO`) |
| **Ex1: Archive Creation** | `ex1/ft_archive_creation.py` | File transformation (appending `#`), interactive saving, creating/overwriting files |
| **Ex2: Stream Management** | `ex2/ft_stream_management.py` | Standard streams (`sys.stdin`, `sys.stdout`, `sys.stderr`), `[STDERR]` error routing, reading without `input()` |
| **Ex3: Vault Security** | `ex3/ft_vault_security.py` | Context managers (`with` statement) in `secure_archive()`, returning `(bool, str)` |

---

## 🚀 Usage

```bash
python3 ex0/ft_ancient_text.py ancient_fragment.txt
python3 ex1/ft_archive_creation.py ancient_fragment.txt
python3 ex2/ft_stream_management.py ancient_fragment.txt
python3 ex3/ft_vault_security.py
```

Check code style and type hints:

```bash
flake8
mypy .
```
