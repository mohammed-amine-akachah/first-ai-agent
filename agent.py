import logging
import os

from dotenv import load_dotenv
from langchain_classic.agents import AgentExecutor, create_react_agent
from langchain_classic.memory import ConversationBufferMemory
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

from tools import addition, celsius_to_fahrenheit

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[logging.FileHandler("app.log", encoding="utf-8"), logging.StreamHandler()],
)

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0.2,
)
tools = [addition, celsius_to_fahrenheit]
memory = ConversationBufferMemory(memory_key="chat_history")

template = """Réponds à la question du mieux possible. Tu as accès à ces outils :

{tools}

Utilise ce format :

Question: la question à traiter
Thought: ce que tu dois faire
Action: l'outil à utiliser, parmi [{tool_names}]
Action Input: l'entrée de l'outil
Observation: le résultat de l'outil
... (Thought/Action/Action Input/Observation peut se répéter)
Thought: je connais la réponse finale
Final Answer: la réponse finale

Historique de la conversation :
{chat_history}

Question: {input}
Thought:{agent_scratchpad}"""
prompt = PromptTemplate.from_template(template)

agent = create_react_agent(llm, tools, prompt)
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    memory=memory,
    verbose=True,
    handle_parsing_errors=True,
)

if __name__ == "__main__":
    logging.info("Début : agent créé")
    print("Agent prêt.")
    logging.info("Fin")