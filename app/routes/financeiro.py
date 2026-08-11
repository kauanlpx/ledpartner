
from flask import Blueprint, render_template

from flask_login import login_required

from app.models.financeiro import Financeiro


financeiro_bp = Blueprint(
    "financeiro",
    __name__,
    url_prefix="/financeiro"
)


@financeiro_bp.route("/")
@login_required
def listar():

    lancamentos = Financeiro.query.order_by(
        Financeiro.data.desc()
    ).all()

    # Total efetivamente recebido.
    # Somente eventos com status "Pago"
    # entram nas entradas.
    total_entradas = sum(
        item.valor
        for item in lancamentos
        if item.tipo == "Entrada"
        and item.evento is not None
        and item.evento.status == "Pago"
    )

    # Total que ainda está pendente.
    total_pendente = sum(
        item.valor
        for item in lancamentos
        if item.tipo == "Entrada"
        and item.evento is not None
        and item.evento.status == "Pendente"
    )

    return render_template(
        "financeiro/lista.html",
        lancamentos=lancamentos,
        total_entradas=total_entradas,
        total_pendente=total_pendente
    )

