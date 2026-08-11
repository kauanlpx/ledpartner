from flask import Blueprint, render_template
from flask_login import login_required

from app.models.evento import Evento
from app.models.cliente import Cliente
from app.models.personagem import Personagem


dashboard_bp = Blueprint(
    "dashboard",
    __name__,
    url_prefix=""
)


@dashboard_bp.route("/")
@login_required
def index():

    total_eventos = Evento.query.count()

    total_clientes = Cliente.query.count()

    total_personagens = Personagem.query.count()


    faturamento = 0

    eventos = Evento.query.all()

    for evento in eventos:
        if evento.valor:
            faturamento += evento.valor



    return render_template(
        "dashboard.html",

        total_eventos=total_eventos,

        total_clientes=total_clientes,

        total_personagens=total_personagens,

        faturamento=faturamento,

        eventos=eventos
    )