from abc import ABC, abstractmethod

class Operacion(ABC):
    @abstractmethod
    def ejecutar(self, a: float, b: float) -> float:
        pass

class Suma(Operacion):
    def ejecutar(self, a: float, b: float) -> float:
        return a + b

class Resta(Operacion):
    def ejecutar(self, a: float, b: float) -> float:
        return a - b

class Multiplicacion(Operacion):
    def ejecutar(self, a: float, b: float) -> float:
        return a * b

class Division(Operacion):
    def ejecutar(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError("No se puede dividir por cero")
        return a / b

class Potencia(Operacion):
    def ejecutar(self, a: float, b: float) -> float:
        return a ** b

class FabricaOperaciones:
    @staticmethod
    def crear_operacion(tipo_operacion: str) -> Operacion:
        if tipo_operacion == '+':
            return Suma()
        elif tipo_operacion == '-':
            return Resta()
        elif tipo_operacion == '*':
            return Multiplicacion()
        elif tipo_operacion == '/':
            return Division()
        elif tipo_operacion == '^':
            return Potencia()
        else:
            raise ValueError(f"Operación no soportada: {tipo_operacion}")
