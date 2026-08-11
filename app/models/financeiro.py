from app.extensions import db


class Financeiro(db.Model):

    __tablename__ = "financeiro"


    id = db.Column(
        db.Integer,
        primary_key=True
    )


    evento_id = db.Column(
        db.Integer,
        db.ForeignKey("eventos.id"),
        nullable=True
    )


    descricao = db.Column(
        db.String(200),
        nullable=False
    )


    tipo = db.Column(
        db.String(20),
        nullable=False
    )


    valor = db.Column(
        db.Float,
        nullable=False
    )


    data = db.Column(
        db.Date,
        nullable=False
    )


    status = db.Column(
        db.String(30),
        default="Pendente"
    )


    evento = db.relationship(
        "Evento",
        backref="financeiro"
    )