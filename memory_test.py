import logging
import os

from dotenv import load_dotenv
from langchain_classic.memory import ConversationBufferMemory
from langchain_google_genai import ChatGoogleGenerativeAI

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[logging.FileHandler("app.log", encoding="utf-8"), logging.StreamHandler()],
)

logging.info("Début : test de la mémoire")
load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=os.getenv("GEMINI_API_KEY"),
)
memory = ConversationBufferMemory(return_messages=True)


def poser(question):
    historique = memory.load_memory_variables({})["history"]
    reponse = llm.invoke(historique + [("human", question)])
    texte = reponse.text
    memory.save_context({"input": question}, {"output": texte})
    print(f"Q : {question}\nR : {texte}\n")
    logging.info("Question traitée : %s", question)


poser("Je m'appelle Amine.")
poser("Quel est mon prénom ?")
logging.info("Fin")