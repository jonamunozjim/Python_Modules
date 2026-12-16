Este proyecto ha sido creado como parte del currículo de 42 por jmunoz-j.

<div align="right">
  <strong>Languages:</strong>
  <a href="README.md">English</a> ｜ 
  <a href="README_es.md">Español</a>
</div>

# Data Quest — Dominando las Colecciones en Python

> **Resumen:** Recorre el reino digital como ingeniero de datos. Domina las estructuras de datos fundamentales de Python —listas, tuplas, conjuntos, diccionarios, generadores y comprensiones— mientras construyes y procesas datos de analítica de videojuegos. *(Versión 3.1)*

---

## 📋 Requisitos Generales

- **Versión de Python:** `3.10+`
- **Linter:** Cumplir con el estándar `flake8`
- **Tipado:** Anotaciones de tipo completas verificadas con `mypy`
- **Restricciones:** No se permiten operaciones de entrada/salida con archivos; todos los datos se procesan en memoria o mediante argumentos de línea de comandos (`sys.argv`)

---

## 📂 Estructura del Proyecto y Ejercicios

| Ejercicio | Directorio y Archivo | Conceptos Clave |
| :--- | :--- | :--- |
| **Ex0: Command Quest** | `ex0/ft_command_quest.py` | `listas`, lectura de argumentos por línea de comandos con `sys.argv` |
| **Ex1: Score Cruncher** | `ex1/ft_score_analytics.py` | `listas`, validación con `try`/`except`, estadísticas básicas (`sum`, `min`, `max`, rango) |
| **Ex2: Position Tracker** | `ex2/ft_coordinate_system.py` | `tuplas`, coordenadas 3D `(x, y, z)`, distancia euclidiana con `math.sqrt()` |
| **Ex3: Achievement Hunter** | `ex3/ft_achievement_tracker.py` | `sets`, `union()`, `intersection()`, `difference()` aplicados a logros de jugadores |
| **Ex4: Inventory Master** | `ex4/ft_inventory_system.py` | `diccionarios`, parseo de `<item>:<cantidad>`, porcentajes e ítems más/menos abundantes |
| **Ex5: Stream Wizard** | `ex5/ft_data_stream.py` | `generadores` (`yield`, `typing.Generator`), `next()`, flujos de eventos bajo demanda |
| **Ex6: Data Alchemist** | `ex6/ft_data_alchemist.py` | Comprensiones de listas y diccionarios para filtrar y transformar datos |

---

## 🚀 Uso

```bash
python3 ex0/ft_command_quest.py hello world 42
python3 ex1/ft_score_analytics.py 1500 2300 1800 2100 1950
python3 ex2/ft_coordinate_system.py
python3 ex3/ft_achievement_tracker.py
python3 ex4/ft_inventory_system.py sword:1 potion:5 shield:2 armor:3 helmet:1
python3 ex5/ft_data_stream.py
python3 ex6/ft_data_alchemist.py
```

Verifica el estilo del código y las anotaciones de tipo:

```bash
flake8
mypy .
```
