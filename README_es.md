Este proyecto ha sido creado como parte del currículo de 42 por jmunoz-j.

<div align="right">
  <strong>Languages:</strong>
  <a href="README.md">English</a> ｜ 
  <a href="README_es.md">Español</a>
</div>

# Módulos de Python — 42

> **Resumen:** Recorrido completo por el currículo de Python de 42, desde sintaxis básica y Programación Orientada a Objetos hasta manejo de excepciones, estructuras de datos, operaciones con archivos, empaquetado, patrones de diseño abstractos y validación de datos con Pydantic v2.

---

## 📚 Índice de Módulos

| Módulo | Título | Temas Principales | Documentación |
| :--- | :--- | :--- | :--- |
| **00** | **Growing Code** | Sintaxis básica, funciones, control de flujo, recursividad, tipado básico | [Python_Module_00/README_es.md](Python_Module_00/README_es.md) |
| **01** | **Code Cultivation** | Programación Orientada a Objetos (POO), encapsulación, herencia, `super()`, clases anidadas | [Python_Module_01/README_es.md](Python_Module_01/README_es.md) |
| **02** | **Garden Guardian** | Manejo de excepciones (`try`/`except`/`finally`/`raise`), excepciones personalizadas | [Python_Module_02/README_es.md](Python_Module_02/README_es.md) |
| **03** | **Data Quest** | Colecciones (`list`, `tuple`, `set`, `dict`), generadores (`yield`), comprensiones | [Python_Module_03/README_es.md](Python_Module_03/README_es.md) |
| **04** | **Data Archivist** | Operaciones con archivos (`open`, `read`, `write`), flujos estándar (`stdin`/`stdout`/`stderr`), `with` | [Python_Module_04/README_es.md](Python_Module_04/README_es.md) |
| **05bis** | **The Codex** | Entornos virtuales (`venv`), `pip` y `Poetry`, `.env`, paquetes (`__init__.py`), importaciones | [Python_Module_05bis/README_es.md](Python_Module_05/README_es.md) |
| **06bis** | **Code Nexus** | Clases abstractas (`ABC`), `Protocol` (duck typing), Abstract Factory, capacidades, Strategy | [Python_Module_06bis/README_es.md](Python_Module_06/README_es.md) |
| **09** | **Cosmic Data** | Pydantic v2 (`BaseModel`, `Field`, `@model_validator`), modelos anidados y validación | [Python_Module_09/README_es.md](Python_Module_09/README_es.md) |

---

## 🛠️ Estándares y Herramientas

- **Versión de Python:** `3.10+`
- **Estilo de Código:** [`flake8`](https://flake8.pycqa.org/)
- **Comprobación de Tipos:** [`mypy`](https://mypy-lang.org/)
- **Entornos y Dependencias:** `venv`, `pip`, `Poetry`, `python-dotenv`, `pydantic` (`2.x`)

```bash
flake8
mypy .
```
