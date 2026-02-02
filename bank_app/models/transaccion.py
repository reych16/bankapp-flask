from datetime import datetime

class Transaccion:
    def __init__(self, tipo, monto, descripcion):
        self.tipo = tipo                  # DEPÓSITO, RETIRO, TRANSFERENCIA, PAGO
        self.monto = monto
        self.descripcion = descripcion
        self.fecha = datetime.now()

    def __str__(self):
        return f"[{self.fecha.strftime('%d/%m/%Y %H:%M')}] {self.tipo}: ₡{self.monto} - {self.descripcion}"
