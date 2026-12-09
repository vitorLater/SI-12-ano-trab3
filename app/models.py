from app import db


# Modelo da tabela de Restaurantes
class Restaurante(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    zona = db.Column(db.String(100), nullable=False)
    especialidade = db.Column(db.String(100), nullable=False)
    preco = db.Column(db.String(20), nullable=False)  # Barato, Médio, Caro


# Modelo da tabela de Locais Turísticos
class Local(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    zona = db.Column(db.String(100), nullable=False)
    tipo = db.Column(db.String(50), nullable=False)  # Monumento, Museu, Bairro, Miradouro, Outro
    descricao = db.Column(db.String(300), nullable=False)


# Coloca alguns dados na base de dados se as tabelas estiverem vazias
def dados_iniciais():
    if Restaurante.query.count() == 0:
        db.session.add_all([
            Restaurante(nome='Pastéis de Belém', zona='Belém', especialidade='Pastel de Nata', preco='Barato'),
            Restaurante(nome='O Trevo', zona='Chiado', especialidade='Bifanas', preco='Barato'),
            Restaurante(nome='Taberna da Rua das Flores', zona='Chiado', especialidade='Petiscos Portugueses', preco='Médio'),
            Restaurante(nome='Cervejaria Ramiro', zona='Anjos', especialidade='Marisco', preco='Caro'),
        ])

    if Local.query.count() == 0:
        db.session.add_all([
            Local(nome='Torre de Belém', zona='Belém', tipo='Monumento',
                  descricao='Fortaleza do século XVI à beira do Tejo, símbolo dos Descobrimentos.'),
            Local(nome='Mosteiro dos Jerónimos', zona='Belém', tipo='Monumento',
                  descricao='Obra-prima do estilo manuelino e Património Mundial da UNESCO.'),
            Local(nome='Castelo de São Jorge', zona='Castelo', tipo='Monumento',
                  descricao='Castelo no topo da colina com vista sobre toda a cidade.'),
            Local(nome='Alfama', zona='Alfama', tipo='Bairro',
                  descricao='O bairro mais antigo de Lisboa, com ruas estreitas e casas de fado.'),
            Local(nome='Miradouro da Senhora do Monte', zona='Graça', tipo='Miradouro',
                  descricao='Um dos pontos mais altos da cidade, ótimo para ver o pôr do sol.'),
            Local(nome='Oceanário de Lisboa', zona='Parque das Nações', tipo='Museu',
                  descricao='Um dos maiores aquários da Europa.'),
        ])

    db.session.commit()
