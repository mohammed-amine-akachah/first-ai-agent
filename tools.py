from langchain_core.tools import tool


@tool
def addition(entree: str) -> float:
    """Additionne deux nombres. L'entrée est une chaîne 'a,b', par exemple '12,8'. À utiliser pour tout calcul d'addition."""
    a, b = entree.split(",")
    return float(a) + float(b)


@tool
def celsius_to_fahrenheit(entree: str) -> float:
    """Convertit une température de degrés Celsius en degrés Fahrenheit. L'entrée est un nombre, par exemple '25'. À utiliser quand on demande une conversion de °C vers °F."""
    return float(entree) * 9 / 5 + 32