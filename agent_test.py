import logging

from agent import agent_executor

logging.info("Début : test de l'agent")

for question in ("Calcule 12 + 8", "Rappelle-moi le calcul précédent"):
    logging.info("Question : %s", question)
    resultat = agent_executor.invoke({"input": question})
    print(f"\nQ : {question}\nR : {resultat['output']}\n")

logging.info("Fin")