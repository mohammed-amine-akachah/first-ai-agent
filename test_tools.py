import logging

from tools import addition, celsius_to_fahrenheit

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[logging.FileHandler("app.log", encoding="utf-8"), logging.StreamHandler()],
)

logging.info("Début : test des Tools")
resultat = addition.invoke({"entree": "12,8"})
print("12 + 8 =", resultat)
logging.info("addition : %s", resultat)

resultat = celsius_to_fahrenheit.invoke({"entree": "25"})
print("25°C =", resultat, "°F")
logging.info("celsius_to_fahrenheit : %s", resultat)
logging.info("Fin")