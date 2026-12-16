Este proyecto ha sido creado como parte del currículo de 42 por jmunoz-j.

<div align="right">
  <strong>Languages:</strong>
  <a href="README.md">English</a> ｜ 
  <a href="README_es.md">Español</a>
</div>

# Cosmic Data — Descubre los Modelos y Validación con Pydantic

> **Resumen:** Domina la validación de datos con Pydantic v2 a través de ejercicios de temática espacial. Aprende a crear modelos robustos con `BaseModel` y `Field`, implementar reglas de negocio con `@model_validator` y gestionar estructuras anidadas en flujos de datos cósmicos. *(Versión 3.0)*

---

## 📋 Requisitos Generales

- **Versión de Python:** `3.10+`
- **Entorno Virtual:** `venv`, `virtualenv` o `conda`
- **Dependencias:** `pydantic` (`2.x`) instalado mediante `pip`
- **Linter:** Cumplir con el estándar `flake8`
- **Tipado:** Anotaciones de tipo completas verificadas con `mypy`
- **Sintaxis Pydantic v2:** Usar `@model_validator(mode='after')` en lugar del decorador obsoleto `@validator` de la v1

---

## 📂 Estructura del Proyecto y Ejercicios

| Ejercicio | Directorio y Archivo | Conceptos Clave |
| :--- | :--- | :--- |
| **Ex0: Space Station Data** | `ex0/space_station.py` | `SpaceStation` (`BaseModel`), restricciones con `Field(...)`, conversión automática (`datetime`) |
| **Ex1: Alien Contact Logs** | `ex1/alien_contact.py` | `ContactType` (`Enum`), modelo `AlienContact`, reglas personalizadas con `@model_validator(mode='after')` |
| **Ex2: Space Crew Management** | `ex2/space_crew.py` | `Rank` (`Enum`), modelos `CrewMember` y `SpaceMission` anidados, validación de seguridad |

---

## 🚀 Instalación y Uso

```bash
python3 -m venv venv
source venv/bin/activate
pip install pydantic
```

Ejecuta los scripts de demostración:

```bash
python3 ex0/space_station.py
python3 ex1/alien_contact.py
python3 ex2/space_crew.py
```

Verifica el estilo del código y las anotaciones de tipo:

```bash
flake8
mypy .
```
