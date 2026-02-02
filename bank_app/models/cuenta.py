# -*- coding: utf-8 -*-

from bank_app.models.transaccion import Transaccion

class CuentaAhorros:
    def __init__(self, numero):
        self.numero = numero
        self.saldo = 0
        self.transacciones = []

    def depositar(self, monto, descripcion="Deposito"):
        self.saldo += monto
        self.transacciones.append(
            Transaccion("DEPOSITO", monto, descripcion)
        )

    def retirar(self, monto, descripcion="Retiro"):
        if monto <= self.saldo:
            self.saldo -= monto
            self.transacciones.append(
                Transaccion("RETIRO", monto, descripcion)
            )
            return True
        return False
