# calculadora.py
# Función que simula el funcionamiento básico de una calculadora.

def calculadora(num1: float, num2: float, operacion: str):
    """
    Realiza una operación aritmética básica entre dos números.

    Parámetros:
    - num1 (float): primer operando.
    - num2 (float): segundo operando.
    - operacion (str): cadena que indica la operación; debe ser uno de
      '+', '-', '*', '/', '^'.

    Retorna:
    - El resultado de la operación si la entrada es válida.
    - Un mensaje de error si la operación no es válida o si se intenta
      dividir por cero.

    La validación se hace en el mismo orden en que se recibieron los
    parámetros: primero se comprueba la operación, y en caso de división,
    se verifica que el divisor no sea cero.
    """

    # Comprobamos la operación solicitada
    if operacion == '+':
        return num1 + num2
    elif operacion == '-':
        return num1 - num2
    elif operacion == '*':
        return num1 * num2
    elif operacion == '/':
        # Validación explícita para evitar división por cero
        if num2 == 0:
            return "Error: división por cero"
        return num1 / num2
    elif operacion == '^':
        # Cálculo de potencia (num1 elevado a num2)
        return num1 ** num2
    else:
        # Operación no reconocida
        return f"Error: operación '{operacion}' no válida. Operaciones válidas: '+', '-', '*', '/', '^'"


if __name__ == "__main__":
    # Ejemplos de uso de la función 'calculadora'
    ejemplos = [
        (4.5, 2.0, '+'),       # Suma
        (10.0, 3.0, '-'),      # Resta
        (6.0, 7.0, '*'),       # Multiplicación
        (8.0, 2.0, '/'),       # División
        (2.0, 8.0, '^'),       # Potencia (nueva funcionalidad)
        (5.0, 3.0, '^'),       # Potencia: 5^3 = 125
        (5.0, 0.0, '/'),       # Error: división por cero
        (3.0, 5.0, '%'),       # Error: operación no válida
    ]

    print("=" * 50)
    print("CALCULADORA - Ejemplos de Uso")
    print("=" * 50)
    for a, b, op in ejemplos:
        resultado = calculadora(a, b, op)
        print(f"{a} {op} {b} = {resultado}")
    print("=" * 50)
