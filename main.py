from sqlalchemy import create_engine, Column, String, Integer, Boolean, ForeignKey
from sqlalchemy.orm import sessionmaker, declarative_base

db = create_engine("sqlite:///banco.db")
Session = sessionmaker(bind=db)
session = Session()


Base = declarative_base()

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    nome = Column("nome", String)
    email = Column("email", String)
    senha = Column("senha", String)
    ativo = Column("ativo", Boolean)

    def __init__(self, nome, email, senha, ativo=True):
        self.nome = nome
        self.email = email
        self.senha = senha
        self.ativo = ativo

class Livro(Base):
    __tablename__ = "livros"

    id = Column("id", Integer, primary_key=True, autoincrement=True)
    titulo = Column("titulo", String)
    paginas = Column("paginas", Integer)
    dono = Column("dono", ForeignKey("usuarios.id"))

    def __init__(self, titulo, paginas, dono):
        self.titulo = titulo
        self.paginas = paginas
        self.dono = dono    

Base.metadata.create_all(bind=db)


# C - Create
usuario = Usuario(nome = "Lira", email = "f@gmail.com", senha = "1234")
session.add(usuario)
session.commit()

# R - Read

#lista_usuarios = session.query(Usuario).all()
#print(lista_usuarios[0])
#usuario_lira = session.query(Usuario).filter_by(nome="Lira")
#print(usuario_lira.nome)

#livro = Livro(titulo="Amn", paginas = 100, dono = usuario_lira.id)
#session.add(livro)
#session.commit()

# U - update
#usuario_lira.nome = "Lara Lira"
#session.add(usuario_lira)
#session.commit()

# D - Delete
#session.delete(usuario_lira)
#session.commit()