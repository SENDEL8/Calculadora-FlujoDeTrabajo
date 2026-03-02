# Calculadora Python 🧮

Una función calculadora simple pero robusta en Python que realiza operaciones aritméticas básicas entre dos números.

## 📋 Descripción

Este proyecto contiene una función `calculadora()` que permite realizar las siguientes operaciones:
- ➕ **Suma** (`+`)
- ➖ **Resta** (`-`)
- ✖️ **Multiplicación** (`*`)
- ➗ **División** (`/`)
- ⚡ **Potencia** (`^`)

## 🚀 Características

- ✅ Type hints para mejor legibilidad del código
- ✅ Validación de división por cero
- ✅ Manejo de errores con mensajes claros
- ✅ Comentarios explicativos en el código
- ✅ Ejemplos de uso incluidos

## 📦 Requisitos

- Python 3.7 o superior
- Sin dependencias externas

## 💻 Uso

### Como función

```python
from calculadora import calculadora

# Suma
resultado = calculadora(4.5, 2.0, '+')
print(resultado)  # Output: 6.5

# Potencia
resultado = calculadora(2, 8, '^')
print(resultado)  # Output: 256.0

# División con validación
resultado = calculadora(10, 0, '/')
print(resultado)  # Output: Error: división por cero
```

### Como script

Ejecuta directamente el archivo para ver ejemplos:

```bash
python calculadora.py
```

### Parámetros

```python
calculadora(num1: float, num2: float, operacion: str) -> float | str
```

| Parámetro | Tipo | Descripción |
|-----------|------|-------------|
| `num1` | float | Primer operando |
| `num2` | float | Segundo operando |
| `operacion` | str | Operación a realizar: `+`, `-`, `*`, `/`, `^` |

### Retorna

- **float**: El resultado de la operación si es válida
- **str**: Mensaje de error si la operación es inválida o hay un error (ej: división por cero)

## 📝 Ejemplos

```python
calculadora(4.5, 2.0, '+')    # 6.5
calculadora(10.0, 3.0, '-')   # 7.0
calculadora(6.0, 7.0, '*')    # 42.0
calculadora(8.0, 2.0, '/')    # 4.0
calculadora(2.0, 8.0, '^')    # 256.0
calculadora(5.0, 3.0, '^')    # 125.0
calculadora(5.0, 0.0, '/')    # "Error: división por cero"
calculadora(3.0, 5.0, '%')    # "Error: operación '%' no válida. Operaciones válidas: '+', '-', '*', '/', '^'"
```

## 🔒 Validación

La función implementa las siguientes validaciones:

1. **División por cero**: Retorna un mensaje de error en lugar de lanzar una excepción
2. **Operación inválida**: Si la operación no está en la lista válida, retorna un mensaje descriptivo
3. **Operaciones soportadas**: Solo acepta `+`, `-`, `*`, `/`, `^`

## 📂 Estructura del Proyecto

```
calculadora/
├── calculadora.py     # Función principal
└── README.md         # Este archivo
```

## 🔄 Historial de Cambios

### Versión 1.1
- ✨ Adición de operación de potencia (`^`)
- 🔧 Mejora de mensajes de error

### Versión 1.0
- Operaciones básicas: suma, resta, multiplicación y división

## 👨‍💻 Buenas Prácticas Implementadas

- **Type hints**: Facilita la lectura y detección de errores
- **Docstrings**: Documentación clara de la función
- **Manejo de errores**: Validación explícita sin excepciones innecesarias
- **Código limpio**: Nombres descriptivos y estructura legible
- **Ejemplos**: Demostración de todos los casos de uso

## 🤝 Contribuciones

Para mejoras futuras, considera:
- Agregar más operaciones (módulo, raíz cuadrada, logaritmos)
- Interfaz gráfica (Tkinter, PyQt)
- Manejo de múltiples operaciones encadenadas
- Historial de cálculos

## 📄 Licencia

Código abierto para propósitos educativos.

---

**Creado**: Marzo 2026  
**Versión**: 1.1
