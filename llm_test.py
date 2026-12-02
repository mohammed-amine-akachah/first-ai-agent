import logging
import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[logging.FileHandler("app.log", encoding="utf-8"), logging.StreamHandler()],
)

logging.info("Début : test du LLM")
load_dotenv()

for temperature in (0.2, 1.0):
    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=os.getenv("GEMINI_API_KEY"),
        temperature=temperature,
    )
    logging.info("Température %s : envoi de la question", temperature)
    for essai in (1, 2):
        reponse = llm.invoke("Écris une phrase motivante pour moi")
        print(f"[T={temperature}, essai {essai}] {reponse.content}")
logging.info("Fin")