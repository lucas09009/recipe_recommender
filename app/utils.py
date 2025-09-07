import json

def parse_openai_response(response):
    """
    Transforme la réponse OpenAI en liste de dicts :
    [{'title': ..., 'ingredients': [...], 'instructions': ...}, ...]
    """
    try:
        text = response.choices[0].message.content.strip()
        recipes = json.loads(text)  # On suppose que le modèle renvoie du JSON strict
        return recipes
    except Exception as e:
        print("Erreur parse_openai_response:", e)
        return []