import math
from models.calculator import Calculadora
from models.command import ComandoCalculo
from models.singleton_history import GestorHistorial

class ControladorCalculadora:
    def __init__(self, modelo: Calculadora):
        self.modelo = modelo
        self.expresion = ""
        self.primero = None
        self.operacion = None
        self.esperando_segundo = False

    def manejar_entrada(self, entrada: str):
        if entrada.isdigit() or entrada == '.':
            if self.esperando_segundo:
                self.expresion += entrada
                self.esperando_segundo = False
            else:
                if self.expresion == "" or self.expresion == "0":
                    self.expresion = entrada
                else:
                    self.expresion += entrada
            self.modelo.set_display(self.expresion)
            self.modelo.notificar_observadores()
        elif entrada in ['+', '-', '*', '/', '^']:
            if self.expresion:
                self.primero = float(self.expresion)
                self.operacion = entrada
                self.expresion += f" {entrada} "
                self.modelo.set_display(self.expresion)
                self.esperando_segundo = True
                self.modelo.notificar_observadores()
        elif entrada == 'borrar':
            if self.expresion:
                self.expresion = self.expresion[:-1]
                if not self.expresion:
                    self.expresion = "0"
                self.modelo.set_display(self.expresion)
                self.modelo.notificar_observadores()
        elif entrada == 'π':
            if self.esperando_segundo:
                self.expresion += str(math.pi)
            else:
                self.expresion = str(math.pi)
            self.modelo.set_display(self.expresion)
            self.modelo.notificar_observadores()
        elif entrada == 'C':
            self.limpiar_display()
        elif entrada == '=':
            if self.primero is not None and self.operacion is not None and self.expresion:
                partes = self.expresion.split()
                if len(partes) == 3:
                    segundo = float(partes[2])
                    comando = ComandoCalculo(self.primero, segundo, self.operacion, self.modelo.historial, self.modelo.estrategia)
                    resultado = comando.ejecutar()
                    self.expresion = resultado
                    self.modelo.set_display(resultado)
                    self.primero = None
                    self.operacion = None
                    self.esperando_segundo = False
                    self.modelo.notificar_observadores()

    def limpiar_display(self):
        self.expresion = ""
        self.modelo.set_display("0")
        self.primero = None
        self.operacion = None
        self.esperando_segundo = False
        self.modelo.notificar_observadores()

    def limpiar_historial(self):
        self.modelo.historial.limpiar()
        self.modelo.notificar_observadores()

    def obtener_display(self) -> str:
        return self.modelo.obtener_display()

    def obtener_historial(self) -> list[str]:
        return self.modelo.historial.obtener_historial()

    def restaurar_historial(self, valor: str):
        # Extraer solo el resultado (después de '=')
        if ' = ' in valor:
            resultado = valor.split(' = ')[-1]
        else:
            resultado = valor
        if self.esperando_segundo:
            self.expresion += resultado
            self.esperando_segundo = False
        else:
            self.expresion = resultado
            self.primero = None
            self.operacion = None
            self.esperando_segundo = False
        self.modelo.set_display(self.expresion)
        self.modelo.notificar_observadores()

    def alternar_modo(self):
        self.modelo.alternar_modo()
