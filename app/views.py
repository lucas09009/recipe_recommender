########## MES-IMPORTATIONS ##########
from flask import render_template, redirect,abort, url_for, request, jsonify, flash,current_app, session, make_response, json
from flask_login import LoginManager, login_user, logout_user, login_required, UserMixin, current_user
from app import app, db
from .models import Recipe, User
from werkzeug.security import check_password_hash   
from .forms import RecipeForm
from datetime import datetime
from werkzeug.utils import secure_filename
from functools import wraps
import openai
from openai import RateLimitError  # 👈 importer directement
import os
from itsdangerous import URLSafeTimedSerializer
from .utils import parse_openai_response

########## MA ROUTE POUR MA PAGE D'ACCEUIL ##########
@app.route('/', methods=['GET', ' POST'])
def home():
    return render_template('home.html')

# @app.route('/suggest', methods=['GET','POST'])
# def suggest():
#     print("request.data:", request.data)   # données brutes reçues
#     print("request.json:", request.json) 
#     user_input = request.json.get('prompt', '')

#     response = openai.chat.completions.create(
#         model = "gpt-5-mini",
#         messages = [
#             {"role": "system", "content": "You are a helpful assistant that suggest recipes based on user input."}
#         ],
#         max_tokens = 150
#     )

#     return jsonify({"suggestion": response.choices[0].message.content})
# @app.route('/suggest', methods=['POST'])
# def suggest():
#     data = request.json
#     ingredients = data.get('prompt', '')

#     # Appel à OpenAI
#     response = openai.chat.completions.create(
#         model="gpt-5-mini",
#         messages=[
#             {"role": "system", "content": "You are a helpful assistant that suggests recipes."},
#             {"role": "user", "content": ingredients}
#         ],
#         max_tokens=300
#     )

#     # Parse response en liste de recettes (titre, ingrédients, instructions)
#     recipes = parse_openai_response(response)  # fonction à créer pour extraire les données

#     # Sauvegarde en DB
#     for r in recipes:
#         recipe_obj = Recipe(
#             title=r['title'],
#             ingredients=','.join(r['ingredients']),
#             instructions=r['instructions']
#         )
#         db.session.add(recipe_obj)
#     db.session.commit()

#     return jsonify({"suggestion": recipes})


login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        # On cherche l’utilisateur dans la DB
        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            # flash("Connexion réussie ✅", "success")
            return redirect(url_for("home"))
        else:
            flash("Nom d’utilisateur ou mot de passe incorrect ❌", "danger")

    return render_template("login.html")



from werkzeug.security import generate_password_hash

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        email = request.form.get("email")
        password = request.form.get("password")

        # Vérifier si l’utilisateur existe déjà
        if User.query.filter((User.username == username) | (User.email == email)).first():
            flash("Utilisateur déjà existant ❌", "danger")
            return redirect(url_for("register"))

        new_user = User(
            username=username,
            email=email,
            password_hash=generate_password_hash(password)
        )
        db.session.add(new_user)
        db.session.commit()

        login_user(new_user)
        # flash("Compte créé et connecté avec succès 🎉", "success")
        return redirect(url_for("home"))
        # flash("Compte créé avec succès 🎉", "success")
        # return redirect(url_for("home"))

    return render_template("register.html")

@app.route("/logout")
def logout():
    logout_user()
    # flash("Déconnexion réussie 👋", "success")
    return redirect(url_for("home"))







# @app.route('/suggest', methods=['POST'])
# def suggest():
#     data = request.json
#     ingredients = data.get('prompt', '')

#     if not ingredients:
#         return jsonify({"error": "Aucun ingrédient fourni"}), 400

#     # Appel à OpenAI
#     try:
#         response = openai.chat.completions.create(
#             model="gpt-5-mini",
#             messages=[
#                 {"role": "system", "content": "You are a helpful assistant that suggests 3 simple recipes. Return exactly JSON like this format: [{'title':'Recipe1','ingredients':['chicken','tomato'],'instructions':'Do this...'}, ...]"},
#                 {"role": "user", "content": ingredients}
#             ],
#             max_tokens=300
#         )
#     except RateLimitError as e:
#         return jsonify({"error": f"Quota OpenAI dépassé: {e}"}), 429
#     except Exception as e:
#         return jsonify({"error": f"Erreur OpenAI: {e}"}), 500


#     # Parse response
#     recipes = parse_openai_response(response)

#     # Sauvegarde en DB
#     saved_recipes = []
#     for r in recipes:
#         recipe_obj = Recipe(
#             title=r['title'],
#             ingredients=','.join(r['ingredients']),
#             instructions=r['instructions'],
#             created_at=datetime.utcnow(),
#             updated_at=datetime.utcnow()
#         )
#         db.session.add(recipe_obj)
#         saved_recipes.append({
#             "title": r['title'],
#             "ingredients": r['ingredients'],
#             "instructions": r['instructions']
#         })
#     db.session.commit()

#     return jsonify({"suggestions": saved_recipes}), 200



# @app.route('/suggest', methods=['GET','POST'])
# @login_required 
# def suggest():
#     data = request.json
#     ingredients = data.get('prompt', '')

#     if not ingredients:
#         return jsonify({"error": "Aucun ingrédient fourni"}), 400

#     # 🔹 Mock des recettes si quota OpenAI dépassé
#     recipes = [
#         {"title": "Chicken Salad", "ingredients": ["chicken","tomato"], "instructions": "Mix and serve."},
#         {"title": "Egg Omelette", "ingredients": ["egg","onion"], "instructions": "Cook and enjoy."},
#         {"title": "Tomato Soup", "ingredients": ["tomato","onion"], "instructions": "Boil and blend."}
#     ]

#     # Sauvegarde en DB
#     saved_recipes = []
#     for r in recipes:
#         recipe_obj = Recipe(
#             title=r['title'],
#             ingredients=','.join(r['ingredients']),
#             instructions=r['instructions'],
#             created_at=datetime.utcnow(),
#             updated_at=datetime.utcnow(),
#             user_id=current_user.id  # ⚡ lier à l'utilisateur connecté
#         )
#         db.session.add(recipe_obj)
#         saved_recipes.append({
#             "title": r['title'],
#             "ingredients": r['ingredients'],
#             "instructions": r['instructions']
#         })
#     db.session.commit()
#     return jsonify({"suggestions": saved_recipes}), 200





# Sauvegarde en DB

@app.route('/suggest', methods=['GET', 'POST'])
def suggest():
    print("request.data:", request.data)   # données brutes reçues
    print("request.json:", request.json) 

    user_input = request.json.get('prompt', '')

    # response = openai.chat.completions.create(
    #     model="gpt-5-mini",
    #     messages=[
    #         {"role": "system", "content": "You are a helpful assistant that suggests recipes based on user input."},
    #         {"role": "user", "content": user_input}
    #     ],
    #     max_tokens=150
    # )

    suggestion = response.choices[0].message["content"]
    return jsonify({"suggestion": suggestion})
