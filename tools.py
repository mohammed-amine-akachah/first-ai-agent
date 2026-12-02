from langchain_core.tools import tool


@tool
def addition(a: float, b: float) -> float:
    """Additionne deux nombres a et b et retourne leur somme. À utiliser pour tout calcul d'addition."""
    return a + b


@tool
def celsius_to_fahrenheit(celsius: float) -> float:
    """Convertit une température de degrés Celsius en degrés Fahrenheit. À utiliser quand on demande une conversion de °C vers °F."""
    return celsius * 9 / 5 + 32