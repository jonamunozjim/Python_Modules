Este proyecto ha sido creado como parte del currículo de 42 por jmunoz-j.

<div align="right">
  <strong>Languages:</strong>
  <a href="README.md">English</a> ｜ 
  <a href="README_es.md">Español</a>
</div>

# Data Archivist — Preservación Digital en los Ciberarchivos

> **Resumen:** Preserva el conocimiento digital dominando las operaciones con archivos, gestionando los flujos de datos estándar (`stdin`, `stdout`, `stderr`) y construyendo sistemas de archivado robustos mediante gestores de contexto. *(Versión 3.0)*

---

## 📋 Requisitos Generales

- **Versión de Python:** `3.10+`
- **Linter:** Cumplir con el estándar `flake8`
- **Tipado:** Anotaciones de tipo completas verificadas con `mypy`
- **Manejo de Errores:** Gestión segura de excepciones ante archivos inexistentes o sin permisos
- **Restricción:** La sentencia `with` se introduce en el Ejercicio 3 y no debe usarse en los Ejercicios 0–2

---

## 📂 Estructura del Proyecto y Ejercicios

| Ejercicio | Directorio y Archivo | Conceptos Clave |
| :--- | :--- | :--- |
| **Ex0: Ancient Text Recovery** | `ex0/ft_ancient_text.py` | Apertura, lectura y cierre de archivos (`open()`, `read()`, `close()`, `typing.IO`) |
| **Ex1: Archive Creation** | `ex1/ft_archive_creation.py` | Transformación de contenido (añadir `#`), guardado interactivo, creación/sobreescritura |
| **Ex2: Stream Management** | `ex2/ft_stream_management.py` | Flujos estándar (`sys.stdin`, `sys.stdout`, `sys.stderr`), prefijo `[STDERR]`, lectura sin `input()` |
| **Ex3: Vault Security** | `ex3/ft_vault_security.py` | Gestores de contexto (`with`) en `secure_archive()`, retornando `(bool, str)` |

---

## 🚀 Uso

```bash
python3 ex0/ft_ancient_text.py ancient_fragment.txt
python3 ex1/ft_archive_creation.py ancient_fragment.txt
python3 ex2/ft_stream_management.py ancient_fragment.txt
python3 ex3/ft_vault_security.py
```

Verifica el estilo del código y las anotaciones de tipo:

```bash
flake8
mypy .
```
