import logging

from agent import agent_executor

logging.info("Début : tests pratiques")

questions = (
    "Convertis 25°C en Fahrenheit",
    "Calcule 15 + 5",
    "Convertis ce résultat en Fahrenheit comme si c'était une température",
    "Quels calculs ou conversions m'as-tu faits jusqu'ici ?",
    "Calcule 5 + 7 puis convertis le résultat en Fahrenheit si c'était une température",
)

for question in questions:
    logging.info("Question : %s", question)
    resultat = agent_executor.invoke({"input": question})
    print(f"\nQ : {question}\nR : {resultat['output']}\n")

logging.info("Fin")