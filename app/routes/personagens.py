from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required

from app.extensions import db
from app.models.personagem import Personagem


personagens_bp = Blueprint(
    "personagens",
    __name__,
    url_prefix="/personagens"
)


@personagens_bp.route("/")
@login_required
def listar():

    personagens = Personagem.query.all()

    return render_template(
        "personagens/lista.html",
        personagens=personagens
    )


@personagens_bp.route("/novo", methods=["GET", "POST"])
@login_required
def novo():

    if request.method == "POST":

        personagem = Personagem(
            nome=request.form["nome"],
            status=request.form["status"],
            valor=float(request.form["valor"])
        )

        db.session.add(personagem)
        db.session.commit()

        return redirect(
            url_for("personagens.listar")
        )

    return render_template(
        "personagens/cadastro.html"
    )


@personagens_bp.route("/<int:id>/editar", methods=["GET", "POST"])
@login_required
def editar(id):

    personagem = Personagem.query.get_or_404(id)

    if request.method == "POST":

        personagem.nome = request.form["nome"]
        personagem.status = request.form["status"]
        personagem.valor = float(request.form["valor"])

        db.session.commit()

        return redirect(
            url_for("personagens.listar")
        )


    return render_template(
        "personagens/editar.html",
        personagem=personagem
    )



@personagens_bp.route("/<int:id>/excluir", methods=["POST"])
@login_required
def excluir(id):

    personagem = Personagem.query.get_or_404(id)

    db.session.delete(personagem)
    db.session.commit()

    return redirect(
        url_for("personagens.listar")
    )