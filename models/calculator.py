from .strategy import EstrategiaBasica
from .singleton_history import GestorHistorial

class Calculadora:
    def __init__(self):
        self.estrategia = EstrategiaBasica()
        self.display = "0"
        self.historial = GestorHistorial()
        self.observadores = []
        self.modo_cientifico = False

    def agregar_observador(self, observador):
        self.observadores.append(observador)

    def notificar_observadores(self):
        for obs in self.observadores:
            obs.actualizar()

    def calcular(self, a: float, b: float, tipo_operacion: str) -> str:
        resultado = self.estrategia.calcular(a, b, tipo_operacion)
        self.display = resultado
        self.notificar_observadores()
        return resultado

    def obtener_display(self) -> str:
        return self.display

    def set_display(self, valor: str):
        self.display = valor

    def alternar_modo(self):
        from .strategy import EstrategiaCientifica
        if self.modo_cientifico:
            self.estrategia = EstrategiaBasica()
            self.modo_cientifico = False
        else:
            self.estrategia = EstrategiaCientifica()
            self.modo_cientifico = True
        self.notificar_observadores()
