from abc import ABC, abstractmethod

class EstrategiaCalculo(ABC):
    @abstractmethod
    def calcular(self, a: float, b: float, tipo_operacion: str) -> str:
        pass

class EstrategiaBasica(EstrategiaCalculo):
    def calcular(self, a: float, b: float, tipo_operacion: str) -> str:
        from .operation_factory import FabricaOperaciones
        operacion = FabricaOperaciones.crear_operacion(tipo_operacion)
        resultado = operacion.ejecutar(a, b)
        return f"{resultado:.2f}"

class EstrategiaCientifica(EstrategiaCalculo):
    def calcular(self, a: float, b: float, tipo_operacion: str) -> str:
        from .operation_factory import FabricaOperaciones
        operacion = FabricaOperaciones.crear_operacion(tipo_operacion)
        resultado = operacion.ejecutar(a, b)
        return f"{resultado:.10f}"
