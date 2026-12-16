Este proyecto ha sido creado como parte del currículo de 42 por jmunoz-j.

<div align="right">
  <strong>Languages:</strong>
  <a href="README.md">English</a> ｜ 
  <a href="README_es.md">Español</a>
</div>

# The Codex — Paquetes, Entornos y la Cadena de Herramientas del Alquimista

> **Resumen:** Configura un entorno virtual aislado, gestiona dependencias con `pip` y `Poetry`, protege secretos mediante archivos `.env` y organiza el código en paquetes de Python dominando `__init__.py`, importaciones absolutas vs. relativas y dependencias circulares. *(Versión 1.0)*

---

## 📋 Requisitos Generales

- **Versión de Python:** `3.10+`
- **Linter:** Cumplir con el estándar `flake8`
- **Tipado:** Anotaciones de tipo completas verificadas con `mypy` *(Nota: error intencionado en `ft_alembic_1.py`)*
- **Restricciones:** Prohibido modificar `sys.path`; no subir entornos virtuales ni archivos `.env` al repositorio

---

## 📂 Estructura del Proyecto y Ejercicios

| Ejercicio | Archivos y Directorios | Conceptos Clave |
| :--- | :--- | :--- |
| **Ex0: The Sealed Laboratory** | `ex0/construct.py`, `ex0/loading.py`, `ex0/requirements.txt`, `ex0/pyproject.toml` | Entornos virtuales (`venv`), gestión de dependencias (`pip` vs `Poetry`) |
| **Ex1: The Oracle** | `ex1/oracle.py`, `ex1/requirements.txt`, `ex1/.env.example`, `ex1/.gitignore` | Variables de entorno, `python-dotenv`, configuración dev vs prod, seguridad de secretos |
| **Ex2: The Alembic** | `elements.py`, `alchemy/__init__.py`, `alchemy/elements.py`, `ft_alembic_0.py`, `ft_alembic_1.py` | Importaciones desde raíz vs paquete, control de exposición con `__init__.py` |
| **Ex3: Distillation and Transmutation** | `alchemy/potions.py`, `alchemy/transmutation/`, `ft_distillation_0.py`, `ft_transmutation_0.py` | Subpaquetes anidados, importaciones absolutas y relativas |
| **Ex4: Avoid the Explosion** | `alchemy/grimoire/` (`light_*`, `dark_*`), `ft_kaboom_0.py`, `ft_kaboom_1.py` | Comprensión y resolución de dependencias circulares |

---

## 🚀 Uso

```bash
# Ex0: Entorno Virtual y Dependencias
python3 ex0/construct.py
python3 -m venv lab_env && source lab_env/bin/activate
pip install -r ex0/requirements.txt
python3 ex0/loading.py

# Ex1: Configuración por Entorno
cp ex1/.env.example ex1/.env
python3 ex1/oracle.py

# Ex2 – Ex4: Paquetes e Importaciones (ejecutar desde la raíz)
python3 ft_alembic_0.py
python3 ft_alembic_1.py
python3 ft_distillation_0.py
python3 ft_transmutation_0.py
python3 ft_kaboom_0.py
python3 ft_kaboom_1.py
```

Verifica el estilo del código y las anotaciones de tipo:

```bash
flake8
mypy .
```
