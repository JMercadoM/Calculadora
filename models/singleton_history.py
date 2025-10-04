class GestorHistorial:
    _instancia = None

    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
            cls._instancia.historial = []
        return cls._instancia

    def agregar(self, expresion: str) -> None:
        self.historial.append(expresion)

    def limpiar(self) -> None:
        self.historial.clear()

    def obtener_historial(self) -> list[str]:
        return self.historial.copy()
