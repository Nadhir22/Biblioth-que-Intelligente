from groq import Groq
from database import afficher_livres

client = Groq(api_key="api key")

def ask_chatbot(question):
    try:
        livres = afficher_livres()

        contexte = "Voici les livres de la bibliothèque :\n"
        for livre in livres:
            contexte += f"""
ID: {livre[0]}, Titre: {livre[1]}, Auteur: {livre[2]}
Categorie: {livre[3]}, Annee: {livre[4]}, Quantite: {livre[5]}, Statut: {livre[6]}
"""

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile", 
            messages=[
                {
                    "role": "system",
                    "content": "Tu es un assistant intelligent de bibliothèque. repond a tous les qustions pose meme dehors le contexte "
                },
                {
                    "role": "user",
                    "content": f"{contexte}\n\nQuestion: {question}"
                }
            ],
            max_tokens=1024
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"❌ Erreur : {str(e)}"