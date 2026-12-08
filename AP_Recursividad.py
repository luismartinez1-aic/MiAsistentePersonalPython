
# Recursividad

def factorial(n):
    """Calcula el factorial mediante recursividad."""

    if n < 0:
        raise ValueError("No existe factorial de negativos.")

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


def fibonacci(n):
    """Calcula el término n de Fibonacci."""

    if n < 0:
        raise ValueError("Introduce un número positivo.")

    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


if __name__ == "__main__":
    print("Factorial:", factorial(5))
    print("Fibonacci:", fibonacci(6))
