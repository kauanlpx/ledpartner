from datetime import date
from flask import Blueprint, render_template
from flask_login import login_required

from sqlalchemy import func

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

    # =========================================
    # TOTAIS
    # =========================================

    total_eventos = Evento.query.count()

    total_clientes = Cliente.query.count()

    total_personagens = Personagem.query.count()


    # =========================================
    # FATURAMENTO TOTAL
    # =========================================

    eventos = Evento.query.all()

    faturamento = 0

    for evento in eventos:

        if evento.valor:
            faturamento += evento.valor


    # =========================================
    # FATURAMENTO POR MÊS
    # =========================================

    faturamento_mensal = {}

    for evento in eventos:

        if not evento.data:
            continue

        mes = evento.data.strftime("%m/%Y")

        if mes not in faturamento_mensal:
            faturamento_mensal[mes] = 0

        faturamento_mensal[mes] += evento.valor or 0


    # =========================================
    # ORDENA OS MESES
    # =========================================

    faturamento_mensal = dict(
        sorted(
            faturamento_mensal.items(),
            key=lambda item: datetime_from_mes(item[0])
        )
    )


    # =========================================
    # SE NÃO HOUVER DADOS
    # =========================================

    meses = list(faturamento_mensal.keys())

    valores = list(faturamento_mensal.values())


    # =========================================
    # DATA ATUAL
    # =========================================

    hoje = date.today()


    # =========================================
    # RENDER
    # =========================================

    return render_template(
        "dashboard.html",

        total_eventos=total_eventos,

        total_clientes=total_clientes,

        total_personagens=total_personagens,

        faturamento=faturamento,

        eventos=eventos,

        meses=meses,

        valores=valores,

        hoje=hoje
    )


# =========================================
# CONVERTE MM/YYYY PARA DATA
# =========================================

def datetime_from_mes(mes):

    mes_numero, ano = mes.split("/")

    return (
        int(ano),
        int(mes_numero)
    )