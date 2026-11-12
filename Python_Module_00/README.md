# Code Cultivation - Object-Oriented Garden Systems

Welcome to **Code Cultivation**, the second Python module of the curriculum! Building upon the basics learned in the introductory project, this module introduces **Object-Oriented Programming (OOP)**, advanced data structures, inheritance, and encapsulation through the metaphor of managing a digital community garden ecosystem.

## 📋 Table of Contents

1. [About the Project](#-about-the-project)
2. [General Rules & Requirements](#-general-rules--requirements)
3. [Exercises Overview](#-exercises-overview)
4. [What You Will Learn in Each Exercise](#-what-you-will-learn-in-each-exercise)
5. [Compilation & Testing](#-compilation--testing)

## 🌿 About the Project

This project transitions procedural scripts into modular, scalable, and secure object-oriented systems. Throughout the exercises, you will model plants, simulate growth behaviors, implement factories, enforce data encapsulation, leverage inheritance, and analyze complex garden metrics using static and class methods.

## ⚙️ General Rules & Requirements

* **Language:** Python 3.10+
* **Linter Standards:** Must strictly respect `flake8` guidelines.
* **Type Hints:** All functions and methods must include type hints and pass `mypy` validation.
* **Directory Structure:** Each exercise must be isolated in its respective directory (`ex0/` to `ex6/`).
* **Naming Conventions:**
  * Classes in `PascalCase`
  * Functions and variables in `snake_case`

## 📂 Exercises Overview

| Exercise | Directory & File | Core Concept |
| :--- | :--- | :--- |
| **Ex 0** | `ex0/ft_garden_intro.py` | Program execution structure and `if __name__ == "__main__":` pattern. |
| **Ex 1** | `ex1/ft_garden_data.py` | Introduction to Classes (`Plant`) and basic instantiation with a `show()` method. |
| **Ex 2** | `ex2/ft_plant_growth.py` | Instance methods (`grow()`, `age()`) to simulate multi-day state changes. |
| **Ex 3** | `ex3/ft_plant_factory.py` | Constructors (`__init__`) for streamlined and immediate object initialization. |
| **Ex 4** | `ex4/ft_garden_security.py` | Encapsulation, protected attributes (`_attribute`), and data validation getters/setters. |
| **Ex 5** | `ex5/ft_plant_types.py` | Inheritance (`super()`) and specialized plant types (`Flower`, `Tree`, `Vegetable`). |
| **Ex 6** | `ex6/ft_garden_analytics.py` | Advanced OOP features: static/class methods, nested statistical classes, and inheritance chains. |

## 📚 What You Will Learn in Each Exercise

* **`Exercise 0: ft_garden_intro`**
  * **Concepts:** Basic program structure, script execution flow, and the `if __name__ == "__main__":` pattern.
  * **Goal:** Understand how Python scripts start and how to separate test code from module definitions.

* **`Exercise 1: ft_garden_data`**
  * **Concepts:** Introduction to Classes and Objects (OOP basics), instantiation, attributes, and instance methods (`show()`).
  * **Goal:** Transition from handling isolated variables to modeling real-world entities using a blueprint (`Plant` class).

* **`Exercise 2: ft_plant_growth`**
  * **Concepts:** State mutation, object behaviors (methods that modify internal state), loops (`range()`), and rounding (`round()`).
  * **Goal:** Give objects dynamic behaviors so they can evolve and change over time (e.g., growing and aging).

* **`Exercise 3: ft_plant_factory`**
  * **Concepts:** Constructors (`__init__`), object initialization parameters, and batch object creation.
  * **Goal:** Streamline the instantiation process so objects are fully initialized and ready to use immediately upon creation.

* **`Exercise 4: ft_garden_security`**
  * **Concepts:** Encapsulation, data protection, getters/setters, and validation logic.
  * **Goal:** Safeguard object data integrity by preventing invalid states (like negative heights or ages) using controlled access conventions.

* **`Exercise 5: ft_plant_types`**
  * **Concepts:** Inheritance, method overriding, and the `super()` function.
  * **Goal:** Create specialized subclasses (`Flower`, `Tree`, `Vegetable`) that inherit common features from a parent `Plant` class while adding unique attributes and behaviors.

* **`Exercise 6: ft_garden_analytics`**
  * **Concepts:** Advanced OOP features including static methods (`@staticmethod`), class methods (`@classmethod`), nested/inner classes, and complex inheritance.
  * **Goal:** Build a robust, enterprise-grade system that brings together all learned patterns to track internal statistics, manage anonymous instances, and analyze complex data relationships.

## 🧪 Compilation & Testing

To test your code locally while adhering to style and type standards, use the following terminal commands:

```bash
# Run a specific exercise
python3 ex0/ft_garden_intro.py

# Check style guidelines with flake8
flake8 ex1/ft_garden_data.py

# Validate type hints with mypy
mypy --strict ex7/ft_seed_inventory.py
```