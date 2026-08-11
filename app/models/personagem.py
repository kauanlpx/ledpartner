from app.extensions import db


class Personagem(db.Model):

    __tablename__ = "personagens"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    nome = db.Column(
        db.String(100),
        nullable=False
    )

    status = db.Column(
        db.String(50),
        default="Disponível"
    )

    valor = db.Column(
        db.Float,
        default=0
    )


    eventos = db.relationship(
        "Evento",
        back_populates="personagem"
    )


    def __repr__(self):
        return f"<Personagem {self.nome}>"