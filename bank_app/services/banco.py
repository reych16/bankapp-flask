from bank_app.models.usuario import Usuario
from bank_app.models.cuenta import CuentaAhorros
from bank_app.models.tarjeta_credito import TarjetaCredito


class Banco:
    def __init__(self):
        self.usuarios = {}
        self.telefonos = {}

    def crear_usuario(self, cedula, nombre, password):
        self.usuarios[cedula] = {
            "usuario": Usuario(cedula, nombre),
            "password": password
        }

    def validar_login(self, cedula, password):
        if cedula in self.usuarios:
            return self.usuarios[cedula]["password"] == password
        return False

    def abrir_cuenta(self, cedula):
        usuario = self.usuarios[cedula]["usuario"]
        cuenta = CuentaAhorros(len(usuario.cuentas) + 1)
        usuario.cuentas.append(cuenta)
        return cuenta

    def transferir(self, cuenta_origen, cuenta_destino, monto):
        if cuenta_origen.retirar(monto, "Transferencia enviada"):
            cuenta_destino.depositar(monto, "Transferencia recibida")
            return True
        return False

    def pagar_servicio(self, cuenta, servicio, monto):
        if monto <= 0:
            raise ValueError("Monto invalido")

        if cuenta.saldo < monto:
            raise ValueError("Saldo insuficiente")

        cuenta.saldo -= monto
        cuenta.transacciones.append(
            f"Pago de {servicio} por ₡{monto}"
        )

    def asociar_telefono(self, cedula, telefono):
        self.telefonos[telefono] = cedula



