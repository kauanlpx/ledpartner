
from app.extensions import db


class Evento(db.Model):

    __tablename__ = "eventos"


    id = db.Column(
        db.Integer,
        primary_key=True
    )


    cliente_id = db.Column(
        db.Integer,
        db.ForeignKey("clientes.id"),
        nullable=False
    )


    personagem_id = db.Column(
        db.Integer,
        db.ForeignKey("personagens.id"),
        nullable=False
    )


    data = db.Column(
        db.Date,
        nullable=False
    )


    horario = db.Column(
        db.Time,
        nullable=False
    )


    endereco = db.Column(
        db.String(250),
        nullable=False
    )


    valor = db.Column(
        db.Float,
        default=0
    )


    pagamento = db.Column(
        db.String(50)
    )


    status = db.Column(
        db.String(30),
        default="Pendente"
    )


    # ID do evento correspondente
    # no Google Calendar.
    google_calendar_event_id = db.Column(
        db.String(255),
        nullable=True
    )


    cliente = db.relationship(
        "Cliente",
        back_populates="eventos"
    )


    personagem = db.relationship(
        "Personagem",
        back_populates="eventos"
    )

