# Importação
from flask import Flask

# Importa o SQLAlchemy, que é a biblioteca usada para trabalhar com banco de dados usando o modelo Pyhton (ORM.)
from flask_sqlalchemy import SQLAlchemy


# Importa o Flask-Migrate, que permite fazer migrações (criar/alterar tabelas) com comandos no terminal
from flask_migrate import Migrate

# Criando objetos de migração
db = SQLAlchemy()

#SQLAlchemy constrói e acessa as tabelas
#Migrate controla as mudanças nessas tabelas

# Cria o objeto de migração
migrate = Migrate()

# Função principal que cria o app 
def create_app():
    app = Flask(__name__)

    # Configuração do banco 
    # define qual banco vai ser usado 
    # aqui está o arquivo usando o SQLite, com arquivo chamado database.db 
    app.config["SQLALCHEMY_DATABASE_URI"] = 'sqlite:///database.db'

    # Desliga um recurso que gasta memória (não é necessário)
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY' ] =  '!5UY0UGJ4TI-IT-5I-I5'

    # Inicializando o banco e migrações no app

    # Agora conecta o sqlalchemy ao app Flask
    # Iniciaçizção de aplicação aqui ligamos o banco db ao nosso app que é p flask
    db.init_app(app)

    # Conecta o Migrate ao app e ao banco
    migrate.init_app(app, db)

    # Importar as rotas e modelos
    from estudo.models.models import Contato
    from estudo.views.routes import routes                         
    app.register_blueprint(routes)

    return app
