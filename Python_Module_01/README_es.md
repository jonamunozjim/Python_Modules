Este proyecto ha sido creado como parte del currículo de 42 por jmunoz-j.

<div align="right">
  <strong>Languages:</strong>
  <a href="README.md">English</a> ｜ 
  <a href="README_es.md">Español</a>
</div>

# Code Cultivation — Sistemas de Jardinería Orientados a Objetos

> **Resumen:** Construye un ecosistema digital de jardinería mientras descubres la estructura de programas en Python y la Programación Orientada a Objetos (POO). Crea herramientas para gestionar jardines comunitarios de forma eficiente mediante enfoques basados en datos. *(Versión 3.2)*

---

## 📋 Requisitos Generales

- **Versión de Python:** `3.10+`
- **Linter:** Cumplir con el estándar `flake8`
- **Tipado:** Anotaciones de tipo completas verificadas con `mypy`
- **Convenciones de nombres:** `PascalCase` para clases, `snake_case` para funciones y variables
- **Punto de entrada:** Los ejercicios utilizan bloques `if __name__ == "__main__":` para ejecución y pruebas

---

## 📂 Estructura del Proyecto y Ejercicios

| Ejercicio | Directorio y Archivo | Conceptos Clave |
| :--- | :--- | :--- |
| **Ex0: Planting Your First Seed** | `ex0/ft_garden_intro.py` | Punto de entrada (`if __name__ == "__main__":`), variables, shebang (`#!`) |
| **Ex1: Garden Data Organizer** | `ex1/ft_garden_data.py` | Clase básica `Plant`, atributos (`name`, `height`, `age`), método `show()` |
| **Ex2: Plant Growth Simulator** | `ex2/ft_plant_growth.py` | Modificación de estado mediante métodos `grow()` y `age()` en una simulación de 7 días |
| **Ex3: Plant Factory** | `ex3/ft_plant_factory.py` | Instanciación e inicialización optimizada (`__init__`) |
| **Ex4: Garden Security System** | `ex4/ft_garden_security.py` | Encapsulación (atributos protegidos), getters/setters (`get_*`, `set_*`), validación |
| **Ex5: Specialized Plant Types** | `ex5/ft_plant_types.py` | Herencia (`Flower`, `Tree`, `Vegetable`), `super()`, sobreescritura de métodos |
| **Ex6: Garden Analytics** | `ex6/ft_garden_analytics.py` | `@staticmethod`, `@classmethod`, herencia multinivel (`Seed`), clase anidada de estadísticas |

---

## 🚀 Uso

Ejecuta cualquier ejercicio directamente con Python 3:

```bash
python3 ex0/ft_garden_intro.py
python3 ex1/ft_garden_data.py
python3 ex2/ft_plant_growth.py
python3 ex3/ft_plant_factory.py
python3 ex4/ft_garden_security.py
python3 ex5/ft_plant_types.py
python3 ex6/ft_garden_analytics.py
```

Verifica el estilo del código y las anotaciones de tipo:

```bash
flake8
mypy .
```
