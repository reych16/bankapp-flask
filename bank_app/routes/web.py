from flask import Blueprint, render_template, request, redirect, session, flash
from datetime import datetime
from bank_app.services.banco import Banco

web_bp = Blueprint("web", __name__)

# ================== INSTANCIA PRINCIPAL ==================
banco = Banco()

COMPROBANTES = {}
SEQ = 0
SOLICITUDES_TC = []
CUENTAS_FAVORITAS = {}


# ================== UTILIDAD ==================
def crear_comprobante(cedula, tipo, detalle, monto):
    global SEQ
    SEQ += 1
    codigo = f"CB-{datetime.now().strftime('%Y%m%d')}-{SEQ:04d}"
    comprobante = {
        "codigo": codigo,
        "fecha": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "cedula": cedula,
        "tipo": tipo,
        "detalle": detalle,
        "monto": monto
    }
    COMPROBANTES[codigo] = comprobante
    return codigo


# ================== DATOS SIMULADOS ==================
banco.crear_usuario("101", "Priscila", "123")
banco.crear_usuario("202", "Carlos", "456")

banco.asociar_telefono("101", "8888-0001")
banco.asociar_telefono("202", "8888-0002")

c1 = banco.abrir_cuenta("101")
c2 = banco.abrir_cuenta("202")

c1.depositar(100000)
c2.depositar(50000)


# ================== RUTAS ==================

@web_bp.route("/", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        cedula = request.form["cedula"]
        password = request.form["password"]

        if banco.validar_login(cedula, password):
            session["cedula"] = cedula
            return redirect("/home")
        else:
            error = "Cédula o contraseña incorrecta."

    return render_template("login.html", error=error)


@web_bp.route("/home")
def home():
    if "cedula" not in session:
        return redirect("/")
    usuario = banco.usuarios[session["cedula"]]["usuario"]
    return render_template("home.html", usuario=usuario)


@web_bp.route("/transferir", methods=["GET", "POST"])
def transferir():
    if "cedula" not in session:
        return redirect("/")

    cedula = session["cedula"]
    usuario = banco.usuarios[cedula]["usuario"]
    error = None

    if request.method == "POST":
        destino = request.form["destino"]
        monto = int(request.form["monto"])

        if destino not in banco.usuarios:
            error = "La cédula destino no existe."
        else:
            cuenta_origen = usuario.cuentas[0]
            cuenta_destino = banco.usuarios[destino]["usuario"].cuentas[0]

            if cuenta_origen.saldo < monto:
                error = "Saldo insuficiente."
            else:
                banco.transferir(cuenta_origen, cuenta_destino, monto)
                codigo = crear_comprobante(cedula, "Transferencia", f"A {destino}", monto)
                flash("Transferencia exitosa", "success")
                return redirect(f"/comprobante/{codigo}")

    return render_template("transferir.html", error=error)


@web_bp.route("/historial")
def historial():
    if "cedula" not in session:
        return redirect("/")
    cuenta = banco.usuarios[session["cedula"]]["usuario"].cuentas[0]
    return render_template("historial.html", transacciones=cuenta.transacciones)


@web_bp.route("/pagar", methods=["GET", "POST"])
def pagar():
    if "cedula" not in session:
        return redirect("/")

    cuenta = banco.usuarios[session["cedula"]]["usuario"].cuentas[0]
    error = None

    if request.method == "POST":
        servicio = request.form["servicio"]
        monto = int(request.form["monto"])

        if cuenta.saldo < monto:
            error = "Saldo insuficiente."
        else:
            banco.pagar_servicio(cuenta, servicio, monto)
            codigo = crear_comprobante(session["cedula"], "Pago", servicio, monto)
            flash("Pago realizado", "success")
            return redirect(f"/comprobante/{codigo}")

    return render_template("pagar.html", error=error)


@web_bp.route("/resumen")
def resumen():
    if "cedula" not in session:
        return redirect("/")
    usuario = banco.usuarios[session["cedula"]]["usuario"]
    cuenta = usuario.cuentas[0]
    return render_template(
        "resumen.html",
        usuario=usuario,
        saldo=cuenta.saldo,
        transacciones=cuenta.transacciones[-5:][::-1]
    )


@web_bp.route("/comprobante/<codigo>")
def comprobante(codigo):
    comp = COMPROBANTES.get(codigo)
    if not comp:
        return "Comprobante no encontrado", 404
    return render_template("comprobante.html", comp=comp)


@web_bp.route("/abrir_cuenta", methods=["GET", "POST"])
def abrir_cuenta():
    if "cedula" not in session:
        return redirect("/")
    if request.method == "POST":
        nueva = banco.abrir_cuenta(session["cedula"])
        codigo = crear_comprobante(session["cedula"], "Apertura", f"Cuenta {nueva.numero}", 0)
        flash("Cuenta creada", "success")
        return redirect(f"/comprobante/{codigo}")
    return render_template("abrir_cuenta.html")


@web_bp.route("/logout")
def logout():
    session.clear()
    return redirect("/")
