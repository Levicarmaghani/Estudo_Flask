# Lembrando que está sem segurança, 



# Por padrão todas as rotas recebe o métado get

from flask import render_template, Blueprint, request
from flask import redirect, url_for

# Importanto banco de dados para salva nele
from estudo.models.models import Contato
from estudo import db
from estudo.forms import ContatoForm

routes = Blueprint('routes', __name__)

@routes.route('/')
def homepage():
    # Criando variaveis dentro da função
    usuario = 'Levi Code'
    idade = 30
    # Elas serão usadas no html depois 

    # Criando uma variavel maior e armazenando usuario e idade 
    context = {
        'usuario': usuario,
        'idade': idade
    }

    return render_template("index.html", context=context)

@routes.route('/contato_old/', methods=["GET", "POST"])
def contato():
    form = ContatoForm()
    context = {}
    
    """O que você disse, escrito de forma correta:
        Se a requisição for POST, pegamos os dados do formulário com request.form.
        Depois instanciamos a classe Contato passando os valores para os atributos.
        Em seguida usamos db.session.add() para adicionar o objeto à sessão do banco e db.session.commit() para salvar os dados no banco."""
    
    if request.method == "POST":
        
        nome = request.form['nome']
        email = request.form['email']
        assunto = request.form['assunto']
        mensagem = request.form['mensagem']
        

        contato = Contato(
            nome = nome,
            email = email,
            assunto = assunto,
            mensagem = mensagem
        )

        db.session.add(contato)
        db.session.commit()

        

    return render_template ('contato.html', context=context, form=form)


# Formato não recomendado 
@routes.route('/contato_old/', methods=["GET", "POST"])
def contato_old():
    context = {}
    # A requisição que está vindo é do métado Get
    pesquisa = None
    if request.method == 'GET':
        # requeste.args = requeste é uma requisição para enviar clicar, argumentos de (pesquisa) feito pelo html 
        pesquisa = request.args.get('pesquisa')
        print(f'GET', pesquisa)
        context.update({'pesquisa': pesquisa})

    # Se a requisição for do métado Post 
    if request.method == "POST":
        
        nome = request.form['nome']
        email = request.form['email']
        assunto = request.form['assunto']
        mensagem = request.form['mensagem']
        

        contato = Contato(
            nome = nome,
            email = email,
            assunto = assunto,
            mensagem = mensagem
        )

        db.session.add(contato)
        db.session.commit()

        

    return render_template ('contato_old.html', context=context)

@routes.route('/enviado', methods=['GET', 'POST'])
def enviado():
    if request.method == 'POST':
        return render_template("enviado.html", sucesso=True)
    
    return render_template('enviado.html')