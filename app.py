import google.generativeai as genai
from flask import Flask, render_template, request

# --- Configuration ---
app = Flask(__name__) # Crée le serveur web

# ⚠️ ÉTAPE TRÈS IMPORTANTE ⚠️
# Collez votre Clé d'API (copiée de Google AI Studio) ici, entre les guillemets :
try:
    genai.configure(api_key="AIzaSyDiN9KbFEnbbIEw7hvxNle2OHCQlD9S45M")
    model = genai.GenerativeModel('models/gemini-flash-latest')
except Exception as e:
    print(f"Erreur de configuration de l'API: {e}")
    model = None

# --- Définition des pages (routes) ---

# Cette fonction gère la page d'accueil (les règles)
@app.route('/')
def page_regles():
    # 'render_template' va chercher le fichier 'regles.html' dans le dossier 'templates'
    return render_template('regles.html')

# Cette fonction gère la page de questions
@app.route('/questions')
def page_questions():
    # Renvoie la page de questions, mais sans réponse pour l'instant
    return render_template('questions.html', question=None, answer=None)

# Cette fonction est appelée quand vous cliquez sur "Envoyer"
@app.route('/ask', methods=['POST'])
def ask_question():
    # 1. Récupère la question du formulaire HTML
    user_question = request.form['user_question']

    answer_text = ""

    if not user_question:
        answer_text = "Veuillez poser une question."
    elif not model:
        answer_text = "Erreur: Le modèle d'IA n'est pas configuré. Avez-vous bien mis votre clé API dans app.py ?"
    else:
        # 2. Prépare la question pour l'IA
        prompt = f"""
        Vous êtes un assistant spécialisé dans le droit militaire israélien.
        Répondez à la question suivante en vous basant sur les règles du חוק שיפוט צבאי (חש"ץ).
        Soyez précis et clair.
        Ne donnez pas d'avis juridique, fournissez uniquement des informations.

        Question de l'utilisateur : "{user_question}"

        Réponse :
        """

        try:
            # 3. Envoie la question à Google et attend la réponse
            response = model.generate_content(prompt)
            answer_text = response.text
        except Exception as e:
            answer_text = f"Une erreur est survenue lors de la communication avec l'IA: {e}"

    # 4. Renvoie la page 'questions.html' en y injectant la question et la réponse
    return render_template('questions.html', question=user_question, answer=answer_text)

# --- Lancement du serveur ---
if __name__ == '__main__':
    # Lance le serveur web
    app.run(debug=True, host='0.0.0.0')