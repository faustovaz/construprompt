from flask import Blueprint, render_template

view = Blueprint('view', __name__)

@view.route("/")
def index():
    return render_template('index.html')

@view.route("/sobre")
def sobre():
    return render_template('sobre.html')

@view.route("/marcas-formativas")
def marcas_formativas():
    return render_template('marcas.html')

@view.route("/prompts/<int:module_id>")
def prompts(module_id):
    modules = {
        1: "Saúde da mulher",
        2: "Centro cirúrgico",
        3: "Exames por Imagem - Tomografia Computadorizada",
        4: "Saúde do homem",
        5: "Pediatria",
        6: "Saúde da pessoa idosa"
    }

    return render_template('prompts.html', module_name=modules.get(module_id, "Unknown Module"))