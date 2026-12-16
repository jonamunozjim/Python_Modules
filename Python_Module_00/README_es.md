Este proyecto ha sido creado como parte del currículo de 42 por jmunoz-j.

<div align="right">
  <strong>Languages:</strong>
  <a href="README.md">English</a> ｜ 
  <a href="README_es.md">Español</a>
</div>

# Growing Code — Fundamentos de Python con Datos de Jardinería

> **Resumen:** Descubre la sintaxis y semántica fundamental de Python analizando datos de huertos comunitarios. Aprende expresiones, variables, funciones, control de flujo, recursividad y anotaciones de tipo mientras contribuyes a iniciativas comunitarias sostenibles. *(Versión 3.0)*

---

## 📋 Requisitos Generales

- **Versión de Python:** `3.10+`
- **Linter:** Cumplir con el estándar `flake8`
- **Solo Funciones:** Cada archivo debe contener **únicamente** la función solicitada (sin bloques `if __name__ == "__main__":` ni llamadas globales)
- **Tipado:** Las anotaciones de tipo son opcionales en los ejercicios 0–6 y **obligatorias** en el ejercicio 7 (`mypy`)

---

## 📂 Estructura del Proyecto y Ejercicios

| Ejercicio | Directorio y Archivo | Conceptos Clave |
| :--- | :--- | :--- |
| **Ex0: Hello Garden** | `ex0/ft_hello_garden.py` | Definición básica de funciones y salida por pantalla con `print()` |
| **Ex1: Garden Name** | `ex1/ft_garden_name.py` | Lectura de entrada del usuario (`input()`) y salida formateada |
| **Ex2: Garden Plot Area** | `ex2/ft_plot_area.py` | Conversión a enteros (`int()`) y expresiones aritméticas |
| **Ex3: Harvest Total** | `ex3/ft_harvest_total.py` | Variables y suma de múltiples entradas |
| **Ex4: Plant Age Check** | `ex4/ft_plant_age.py` | Estructuras condicionales (`if`/`else`) |
| **Ex5: Water Reminder** | `ex5/ft_water_reminder.py` | Comparaciones de umbral y control de flujo |
| **Ex6: Count to Harvest** | `ex6/ft_count_harvest_iterative.py`, `ex6/ft_count_harvest_recursive.py` | Bucles (`range()`) vs. recursividad con funciones auxiliares |
| **Ex7: Seed Inventory** | `ex7/ft_seed_inventory.py` | Métodos de cadenas, manejo de unidades y anotaciones de tipo (`mypy`) |

---

## 🚀 Uso

Las funciones pueden probarse en el intérprete interactivo de Python o mediante el script auxiliar `main.py` proporcionado (colocado en el mismo directorio que los ejercicios):

```bash
python3 main.py
```

Verifica el estilo del código y las anotaciones de tipo:

```bash
flake8
mypy ex7/ft_seed_inventory.py
```
