from flask import Blueprint, render_template, request, redirect, url_for

from flask_login import login_required

from app.extensions import db
from app.models.cliente import Cliente


clientes_bp = Blueprint(
    "clientes",
    __name__,
    url_prefix="/clientes"
)



@clientes_bp.route("/")
@login_required
def listar():

    clientes = Cliente.query.all()

    return render_template(
        "clientes/lista.html",
        clientes=clientes
    )



@clientes_bp.route("/novo", methods=["GET", "POST"])
@login_required
def novo():

    if request.method == "POST":

        cliente = Cliente(

            nome=request.form["nome"],

            telefone=request.form["telefone"],

            email=request.form["email"],

            endereco=request.form["endereco"]

        )


        db.session.add(cliente)

        db.session.commit()


        return redirect(
            url_for("clientes.listar")
        )



    return render_template(
        "clientes/cadastro.html"
    )



@clientes_bp.route("/<int:id>/editar", methods=["GET", "POST"])
@login_required
def editar(id):

    cliente = Cliente.query.get_or_404(id)



    if request.method == "POST":


        cliente.nome = request.form["nome"]

        cliente.telefone = request.form["telefone"]

        cliente.email = request.form["email"]

        cliente.endereco = request.form["endereco"]



        db.session.commit()



        return redirect(
            url_for("clientes.listar")
        )



    return render_template(
        "clientes/editar.html",
        cliente=cliente
    )



@clientes_bp.route("/<int:id>/excluir", methods=["POST"])
@login_required
def excluir(id):

    cliente = Cliente.query.get_or_404(id)


    db.session.delete(cliente)

    db.session.commit()



    return redirect(
        url_for("clientes.listar")
    )