from flask import Flask
from .api.routes import recipeapp

def create_apps():
    app_generate_recipe = Flask(__name__)
    app_generate_recipe.register_blueprint(recipeapp, url_prefix="/api")
    return app_generate_recipe