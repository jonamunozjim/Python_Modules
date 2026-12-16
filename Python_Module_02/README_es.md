Este proyecto ha sido creado como parte del currículo de 42 por jmunoz-j.

<div align="right">
  <strong>Languages:</strong>
  <a href="README.md">English</a> ｜ 
  <a href="README_es.md">Español</a>
</div>

# Garden Guardian — Ingeniería de Datos para Agricultura Inteligente

> **Resumen:** Construye pipelines de datos resilientes para un jardín inteligente. Aprende a gestionar fallos de sensores, procesar flujos de datos agrícolas y crear sistemas de monitorización robustos mediante el manejo de excepciones en Python. *(Versión 3.0)*

---

## 📋 Requisitos Generales

- **Versión de Python:** `3.10+`
- **Linter:** Cumplir con el estándar `flake8`
- **Tipado:** Anotaciones de tipo completas verificadas con `mypy` *(Nota: `ex2` provoca intencionadamente un `TypeError` para probar la excepción)*
- **Resiliencia:** Los programas deben manejar las excepciones de forma segura (`try`, `except`, `finally`, `raise`) y no cerrarse inesperadamente

---

## 📂 Estructura del Proyecto y Ejercicios

| Ejercicio | Directorio y Archivo | Conceptos Clave |
| :--- | :--- | :--- |
| **Ex0: Agricultural Data Validation** | `ex0/ft_first_exception.py` | Uso básico de `try`/`except` ante entradas de temperatura inválidas (`input_temperature`) |
| **Ex1: Agricultural Data Validation Pipeline** | `ex1/ft_raise_exception.py` | Lanzamiento de excepciones (`raise`) para valores fuera de rango (`0°C` a `40°C`) |
| **Ex2: Different Types of Problems** | `ex2/ft_different_errors.py` | Captura de `ValueError`, `ZeroDivisionError`, `FileNotFoundError` y `TypeError` |
| **Ex3: Making Your Own Error Types** | `ex3/ft_custom_errors.py` | Jerarquía de excepciones personalizadas: `GardenError`, `PlantError`, `WaterError` |
| **Ex4: Finally Block - Always Clean Up** | `ex4/ft_finally_block.py` | Liberación de recursos garantizada con `finally` en `test_watering_system()` |

---

## 🚀 Uso

Ejecuta cualquier ejercicio con Python 3:

```bash
python3 ex0/ft_first_exception.py
python3 ex1/ft_raise_exception.py
python3 ex2/ft_different_errors.py
python3 ex3/ft_custom_errors.py
python3 ex4/ft_finally_block.py
```

Verifica el estilo del código y las anotaciones de tipo:

```bash
flake8
mypy .
```
