import json
from cuenta import Cuenta

class Banco:
    def __init__(self, archivo_datos="datos.json"):
        self.archivo = archivo_datos
        self.cuentas = self.cargar()

    def cargar(self):
        try:
            with open(self.archivo, "r") as f:
                data = json.load(f)
                cuentas = {}
                for numero, info in data.items():
                    cuentas[numero] = Cuenta(info["numero"], info["titular"], info["saldo"])
                return cuentas
        except FileNotFoundError:
            return {}

    def guardar(self):
        data = {num: c.to_dict() for num, c in self.cuentas.items()}
        with open(self.archivo, "w") as f:
            json.dump(data, f, indent=4)

    def crear_cuenta(self, numero, titular, saldo_inicial=0):
        if numero in self.cuentas:
            return False
        self.cuentas[numero] = Cuenta(numero, titular, saldo_inicial)
        self.guardar()
        return True

    def obtener_cuenta(self, numero):
        return self.cuentas.get(numero)
