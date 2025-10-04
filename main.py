from models.calculator import Calculadora
from views.gui import InterfazCalculadora
from controllers.controller import ControladorCalculadora

if __name__ == "__main__":
    modelo = Calculadora()
    controlador = ControladorCalculadora(modelo)
    vista = InterfazCalculadora(controlador)
    modelo.agregar_observador(vista)
    vista.mainloop()
