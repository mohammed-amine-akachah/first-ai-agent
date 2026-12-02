import logging
import os

from dotenv import load_dotenv

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[logging.FileHandler("app.log", encoding="utf-8"), logging.StreamHandler()],
)

logging.info("Début : chargement de la clé API")
load_dotenv()
key = os.getenv("GEMINI_API_KEY")

if key:
    print("Clé chargée :", key)
    logging.info("Clé chargée (longueur : %d)", len(key))
else:
    logging.error("GEMINI_API_KEY introuvable dans .env")
logging.info("Fin")