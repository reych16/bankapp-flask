class TarjetaCredito:
    def __init__(self, numero, limite):
        self.numero = numero
        self.limite = limite
        self.deuda = 0

    def consumir(self, monto):
        if self.deuda + monto <= self.limite:
            self.deuda += monto
            return True
        return False
