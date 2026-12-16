Este proyecto ha sido creado como parte del currículo de 42 por jmunoz-j.

<div align="right">
  <strong>Languages:</strong>
  <a href="README.md">English</a> ｜ 
  <a href="README_es.md">Español</a>
</div>

# Code Nexus — Arquitectura Abstracta, de Flujos de Datos a Estrategias de Combate

> **Resumen:** Domina las clases base abstractas (`ABC`), la sobreescritura de métodos y el polimorfismo de subtipos, y aplícalos mediante patrones de arquitectura: tipado estructural (`Protocol`), fábricas abstractas, capacidades y estrategias intercambiables. *(Versión 1.0)*

---

## 📋 Requisitos Generales

- **Versión de Python:** `3.10+`
- **Linter:** Cumplir con el estándar `flake8`
- **Tipado:** Anotaciones de tipo completas verificadas con `mypy` *(Nota: `data_processor.py` incluye un aviso intencionado de `mypy` al probar `ingest()` con tipos inválidos)*
- **Importaciones Autorizadas:** Únicamente `abc` y `typing` (prohibidas las librerías externas)

---

## 📂 Estructura del Proyecto y Ejercicios

| Ejercicio | Archivos y Paquetes | Conceptos Clave |
| :--- | :--- | :--- |
| **Ex0: Data Processor** | `data_processor.py` | ABC `DataProcessor` (`validate`, `ingest`, `output`), `NumericProcessor`, `TextProcessor`, `LogProcessor` |
| **Ex1: Polymorphic Data Stream** | `data_stream.py` | `DataStream` enrutando flujos mixtos polimórficamente (`register_processor`, `process_stream`, `print_processors_stats`) |
| **Ex2: Data Pipeline** | `data_pipeline.py` | `ExportPlugin` (`typing.Protocol`), duck typing, `output_pipeline()`, plugins CSV y JSON manuales |
| **Ex3: Entity Factories & Capabilities** | `ex3/`, `battle.py`, `capacitor.py` | Abstract Factory (`CreatureFactory`), ABC `Creature`, capacidad desacoplada `TransformCapability` |
| **Ex4: Abstract Strategy** | `ex4/`, `tournament.py` | Patrón Strategy (`BattleStrategy`, `NormalStrategy`, `AggressiveStrategy`) verificando capacidades con `isinstance` |

---

## 🚀 Uso

```bash
python3 data_processor.py
python3 data_stream.py
python3 data_pipeline.py
python3 battle.py
python3 capacitor.py
python3 tournament.py
```

Verifica el estilo del código y las anotaciones de tipo:

```bash
flake8
mypy .
```
