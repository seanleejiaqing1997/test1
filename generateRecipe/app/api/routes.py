from flask import Blueprint, jsonify, request, render_template
# use absolute import to avoid relative import headaches
from .generateRecipe import generatejson
import os
from dotenv import load_dotenv

# use a Blueprint rather than a second Flask application
# explicitly tell Flask where to look for templates
recipeapp = Blueprint('recipeapp', __name__, template_folder='templates')

load_dotenv(dotenv_path='C:\\Users\\SeanLee\\Downloads\\axium\\test1\\apidetails.env') # This loads the variables from .env
api_key = os.getenv("API_KEY")

@recipeapp.route('/generatejson', methods=['POST'])
def generatejson_endpoint():
    generator = generatejson(api_key)
    content = request.json.get('content', '')
    return jsonify(generator.generate_content(contents=content).text)


@recipeapp.route('/', methods=['GET', 'POST'])
def index():
    """Simple UI for submitting prompts to the API."""
    result = None
    content = ''
    if request.method == 'POST':
        content = request.form.get('content', '')
        # reuse same logic as API endpoint
        generator = generatejson(api_key)
        result = generator.generate_content(contents=content).text
    return render_template('index.html', content=content, result=result)

if __name__ == "__main__":
    recipeapp.run(debug=True)