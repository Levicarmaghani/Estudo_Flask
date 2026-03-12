# FlaskForm é uma classe pronta, cheia de métados úteis, que voce estende para criar seus próprios formulários 

# Os dados vem do navegador, quando o formúlario é enviado (POST)
# HTML Browser Request (post) Flask Flask-WTF WTFForms 
from flask_wtf import FlaskForm

# Como vamos trabalha em forma de texto, importamos a String 
# submit para enviar 
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired, Email # uma importação de validação para ser obrigatorio

# CONTATOFORMS a classe esse nome é importante para indentificão
class ContatoForm(FlaskForm):
    #Campo do texto equivalente a <input type="text"
    nome = StringField('Nome', validators=[DataRequired()])
    email = StringField('Email', validators=[DataRequired(), Email()])
    assunto = StringField('Assunto', validators=[DataRequired()])
    mensagem = StringField('Mensagem', validators=[DataRequired()])
    btnSubmit = SubmitField('Enviar')
