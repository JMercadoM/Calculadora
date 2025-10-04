import customtkinter as ctk
from .observer import Observador

class InterfazCalculadora(ctk.CTk, Observador):
    def __init__(self, controlador):
        super().__init__()
        self.controlador = controlador
        self.title("Calculadora")
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")

        self.display = ctk.CTkLabel(self, text="0", font=("Arial", 24))
        self.display.pack(pady=10)

        # Marco para botones
        self.marco_botones = ctk.CTkFrame(self)
        self.marco_botones.pack(pady=10)

        botones = [
            ['C', 'borrar', 'x^y', '/'],
            ['7', '8', '9', '*'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['π', '0', '.', '=']
        ]

        for fila in botones:
            marco_fila = ctk.CTkFrame(self.marco_botones)
            marco_fila.pack()
            for btn in fila:
                ctk.CTkButton(marco_fila, text=btn, command=lambda b=btn: self.presionar_boton(b)).pack(side="left", padx=5, pady=5)



        # Historial
        self.marco_historial = ctk.CTkScrollableFrame(self, width=500, height=200)
        self.marco_historial.pack(pady=10)
        self.etiqueta_historial = ctk.CTkLabel(self.marco_historial, text="Historial:")
        self.etiqueta_historial.pack()

        # Botón limpiar historial
        ctk.CTkButton(self, text="Limpiar Historial", command=self.limpiar_historial).pack(pady=5)

        # Botón alternar modo
        ctk.CTkButton(self, text="Alternar Modo", command=self.alternar_modo).pack(pady=5)

    def presionar_boton(self, boton):
        if boton == 'x^y':
            self.controlador.manejar_entrada('^')
        else:
            self.controlador.manejar_entrada(boton)

    def limpiar(self):
        self.controlador.limpiar_display()

    def limpiar_historial(self):
        self.controlador.limpiar_historial()

    def restaurar_historial(self, valor: str):
        self.controlador.restaurar_historial(valor)

    def alternar_modo(self):
        self.controlador.alternar_modo()

    def actualizar(self):
        self.display.configure(text=self.controlador.obtener_display())
        # Actualizar historial
        for widget in self.marco_historial.winfo_children():
            if widget != self.etiqueta_historial:
                widget.destroy()
        historial = self.controlador.obtener_historial()
        for item in historial:
            btn = ctk.CTkButton(self.marco_historial, text=item, command=lambda i=item: self.restaurar_historial(i))
            btn.pack()
