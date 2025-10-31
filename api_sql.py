from flask import Flask 
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///bancoDados.db"
db=SQLAlchemy()
db.init_app(app)

class Usuario(db.Model): # model serve para fazer as entidades
    __tablename__ = 'usuarios' #nome da tabela

    id = db.Column(db.Integer, primary_key=True) # criar id com chave primária
    nome = db.Column(db.String(40), nullable=False, unique=True) # nomes com unicos que não podem ser nulos 

@app.route('/')
def index():
    return 'Olá, Mundo!'

if __name__=='__main__':
    with app.app_context():
        #deletando dado
        #usuarios = db.session.query(Usuario).filter_by(id=1).first() # .filter_by(nome='Alan') filtra o valor e .first() retorna o primeiro valor que for achado
        #db.session.delete(usuarios) # deleta o dado
        #db.session.commit()        



        # alterando dado
        #usuarios = db.session.query(Usuario).filter_by(id=1).first() # .filter_by(nome='Alan') filtra o valor e .first() retorna o primeiro valor que for achado
        #usuarios.nome = "Renata" # faz a alteração do nome
        #db.session.commit()


        # pesquisa específica
        #usuarios = db.session.query(Usuario).filter_by(nome='Alan').first() # .filter_by(nome='Alan') filtra o valor e .first() retorna o primeiro valor que for achado
        #print(f"Usuario: {usuarios.id}") # pode colocar o id ou o nome, pois esse comando funciona como se fosse o comando select do sql


        # fazendo pesquisa
        #usuarios = db.session.query(Usuario).all()
        #for us in usuarios:
        #    print(f"Usuario: {us.nome}")


        # inserindo dados
        #user = Usuario(nome='de Souza') # cria o usuario
        #db.session.add(user) # adiciona o usuario
        #db.session.commit() # confirma a inserção do usuario
        #db.create_all()

    app.run(debug=True)
