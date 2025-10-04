from abc import ABC, abstractmethod
from .operation_factory import FabricaOperaciones, Operacion

class Comando(ABC):
    @abstractmethod
    def ejecutar(self) -> str:
        pass

    @abstractmethod
    def deshacer(self) -> None:
        pass

class ComandoCalculo(Comando):
    def __init__(self, a: float, b: float, tipo_operacion: str, historial, estrategia):
        self.a = a
        self.b = b
        self.tipo_operacion = tipo_operacion
        self.historial = historial
        self.estrategia = estrategia
        self.resultado = None

    def ejecutar(self) -> str:
        self.resultado = self.estrategia.calcular(self.a, self.b, self.tipo_operacion)
        expresion = f"{self.a} {self.tipo_operacion} {self.b} = {self.resultado}"
        self.historial.agregar(expresion)
        return str(self.resultado)

    def deshacer(self) -> None:
        if self.historial.historial:
            self.historial.historial.pop()
