class Cuenta:
    def __init__(self, numero, titular, saldo=0):
        self.numero = numero
        self.titular = titular
        self.saldo = saldo

    def depositar(self, monto):
        if monto <= 0:
            return False
        self.saldo += monto
        return True

    def retirar(self, monto):
        if monto <= 0 or monto > self.saldo:
            return False
        self.saldo -= monto
        return True

    def to_dict(self):
        return {
            "numero": self.numero,
            "titular": self.titular,
            "saldo": self.saldo
        }
