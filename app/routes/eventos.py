
from datetime import datetime

from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required

from app.extensions import db

from app.models.evento import Evento
from app.models.cliente import Cliente
from app.models.personagem import Personagem
from app.models.financeiro import Financeiro

from app.services.google_calendar import (
    criar_evento_calendar,
    atualizar_evento_calendar,
    excluir_evento_calendar
)


eventos_bp = Blueprint(
    "eventos",
    __name__,
    url_prefix="/eventos"
)


# =========================================================
# LISTAR EVENTOS
# =========================================================

@eventos_bp.route("/")
@login_required
def listar():

    eventos = Evento.query.order_by(
        Evento.data.desc()
    ).all()

    return render_template(
        "eventos/lista.html",
        eventos=eventos
    )


# =========================================================
# NOVO EVENTO
# =========================================================

@eventos_bp.route(
    "/novo",
    methods=["GET", "POST"]
)
@login_required
def novo():

    clientes = Cliente.query.all()
    personagens = Personagem.query.all()

    if request.method == "POST":

        evento = Evento(

            cliente_id=int(
                request.form["cliente_id"]
            ),

            personagem_id=int(
                request.form["personagem_id"]
            ),

            data=datetime.strptime(
                request.form["data"],
                "%Y-%m-%d"
            ).date(),

            horario=datetime.strptime(
                request.form["horario"],
                "%H:%M"
            ).time(),

            endereco=request.form["endereco"],

            valor=float(
                request.form["valor"]
            ),

            pagamento=request.form["pagamento"],

            status=request.form["status"]

        )

        db.session.add(evento)

        # Gera o ID do evento antes de criar
        # o registro financeiro.
        db.session.flush()


        # =====================================================
        # FINANCEIRO
        # =====================================================

        financeiro = Financeiro(

            evento_id=evento.id,

            descricao=(
                f"Evento - "
                f"{evento.cliente.nome}"
            ),

            tipo="Entrada",

            valor=evento.valor,

            data=evento.data,

            status=evento.status

        )

        db.session.add(financeiro)


        # =====================================================
        # GOOGLE CALENDAR
        # =====================================================

        titulo = (
            f"🤖 LedPartner - "
            f"{evento.cliente.nome}"
        )

        descricao = (
            f"Cliente: {evento.cliente.nome}\n"
            f"Personagem: {evento.personagem.nome}\n"
            f"Telefone: "
            f"{evento.cliente.telefone or 'Não informado'}\n"
            f"Pagamento: "
            f"{evento.pagamento or 'Não informado'}\n"
            f"Valor: R$ {evento.valor:.2f}\n"
            f"Status: {evento.status}"
        )


        try:

            resultado_google = criar_evento_calendar(

                titulo=titulo,

                descricao=descricao,

                data=evento.data,

                horario=evento.horario,

                endereco=evento.endereco

            )

            evento.google_calendar_event_id = (
                resultado_google.get("id")
            )

            print(
                "Google Calendar:",
                evento.google_calendar_event_id
            )


        except Exception as erro:

            print(
                "Erro ao criar evento "
                "no Google Calendar:"
            )

            print(erro)


        db.session.commit()


        return redirect(
            url_for("eventos.listar")
        )


    return render_template(
        "eventos/cadastro.html",
        clientes=clientes,
        personagens=personagens
    )


# =========================================================
# EDITAR EVENTO
# =========================================================

@eventos_bp.route(
    "/<int:id>/editar",
    methods=["GET", "POST"]
)
@login_required
def editar(id):

    evento = Evento.query.get_or_404(id)

    clientes = Cliente.query.all()
    personagens = Personagem.query.all()


    if request.method == "POST":

        evento.cliente_id = int(
            request.form["cliente_id"]
        )

        evento.personagem_id = int(
            request.form["personagem_id"]
        )

        evento.data = datetime.strptime(
            request.form["data"],
            "%Y-%m-%d"
        ).date()

        evento.horario = datetime.strptime(
            request.form["horario"],
            "%H:%M"
        ).time()

        evento.endereco = request.form["endereco"]

        evento.valor = float(
            request.form["valor"]
        )

        evento.pagamento = request.form["pagamento"]

        evento.status = request.form["status"]


        # =====================================================
        # FINANCEIRO
        # =====================================================

        financeiro = Financeiro.query.filter_by(
            evento_id=evento.id
        ).first()


        if financeiro:

            financeiro.descricao = (
                f"Evento - "
                f"{evento.cliente.nome}"
            )

            financeiro.valor = evento.valor

            financeiro.data = evento.data

            financeiro.status = evento.status


        else:

            financeiro = Financeiro(

                evento_id=evento.id,

                descricao=(
                    f"Evento - "
                    f"{evento.cliente.nome}"
                ),

                tipo="Entrada",

                valor=evento.valor,

                data=evento.data,

                status=evento.status

            )

            db.session.add(financeiro)


        # =====================================================
        # GOOGLE CALENDAR
        # =====================================================

        if evento.google_calendar_event_id:

            titulo = (
                f"🤖 LedPartner - "
                f"{evento.cliente.nome}"
            )

            descricao = (
                f"Cliente: {evento.cliente.nome}\n"
                f"Personagem: {evento.personagem.nome}\n"
                f"Telefone: "
                f"{evento.cliente.telefone or 'Não informado'}\n"
                f"Pagamento: "
                f"{evento.pagamento or 'Não informado'}\n"
                f"Valor: R$ {evento.valor:.2f}\n"
                f"Status: {evento.status}"
            )


            try:

                resultado_google = (
                    atualizar_evento_calendar(

                        google_event_id=(
                            evento.google_calendar_event_id
                        ),

                        titulo=titulo,

                        descricao=descricao,

                        data=evento.data,

                        horario=evento.horario,

                        endereco=evento.endereco

                    )
                )


                print(
                    "Google Calendar atualizado:",
                    resultado_google.get("id")
                )


            except Exception as erro:

                print(
                    "Erro ao atualizar evento "
                    "no Google Calendar:"
                )

                print(erro)


        db.session.commit()


        return redirect(
            url_for("eventos.listar")
        )


    return render_template(
        "eventos/editar.html",
        evento=evento,
        clientes=clientes,
        personagens=personagens
    )


# =========================================================
# EXCLUIR EVENTO
# =========================================================

@eventos_bp.route(
    "/<int:id>/excluir",
    methods=["POST"]
)
@login_required
def excluir(id):

    evento = Evento.query.get_or_404(id)


    # =====================================================
    # GOOGLE CALENDAR
    # =====================================================

    if evento.google_calendar_event_id:

        try:

            excluir_evento_calendar(
                evento.google_calendar_event_id
            )


        except Exception as erro:

            print(
                "Erro ao excluir evento "
                "do Google Calendar:"
            )

            print(erro)


    # =====================================================
    # FINANCEIRO
    # =====================================================

    financeiro = Financeiro.query.filter_by(
        evento_id=evento.id
    ).first()


    if financeiro:

        db.session.delete(
            financeiro
        )


    # =====================================================
    # EVENTO
    # =====================================================

    db.session.delete(
        evento
    )

    db.session.commit()


    return redirect(
        url_for("eventos.listar")
    )

