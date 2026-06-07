from kivy.config import Config

# Ventana tipo teléfono
Config.set('graphics', 'width', '400')
Config.set('graphics', 'height', '700')
Config.set('graphics', 'resizable', False)

from kivy.app import App
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
import math


class Calculadora(GridLayout):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.cols = 1
        self.padding = 10
        self.spacing = 10

        # Pantalla principal
        self.pantalla = TextInput(
            text="0",
            multiline=False,
            readonly=True,
            font_size=56,
            halign="right",
            background_color=(0.08, 0.08, 0.08, 1),
            foreground_color=(1, 1, 1, 1),
            size_hint_y=None,
            height=150
        )

        self.add_widget(self.pantalla)

        # Grid de botones
        botones = GridLayout(
            cols=4,
            spacing=8
        )

        lista_botones = [
            "sin", "cos", "tan", "log",
            "√", "π", "x²", "^",
            "AC", "DEL", "(", ")",
            "7", "8", "9", "÷",
            "4", "5", "6", "×",
            "1", "2", "3", "-",
            "0", ".", "=", "+"
        ]

        operadores = {
            "÷", "×", "-", "+", "="
        }

        cientificos = {
            "sin", "cos", "tan", "log",
            "√", "π", "x²", "^"
        }

        especiales = {
            "AC", "DEL", "(", ")"
        }

        for texto in lista_botones:

            if texto in operadores:
                color = (1, 0.6, 0, 1)  # naranja

            elif texto in cientificos:
                color = (0.25, 0.25, 0.3, 1)

            elif texto in especiales:
                color = (0.4, 0.4, 0.4, 1)

            else:
                color = (0.15, 0.15, 0.18, 1)

            boton = Button(
                text=texto,
                font_size=28,
                background_normal='',
                background_color=color,
                color=(1, 1, 1, 1)
            )

            boton.bind(on_press=self.presionar)

            botones.add_widget(boton)

        self.add_widget(botones)

    def presionar(self, instancia):

        valor = instancia.text

        if self.pantalla.text == "0" and valor not in [
            "+", "-", "×", "÷", "^",
            "=", ".", ")", "AC", "DEL"
        ]:
            self.pantalla.text = ""

        if valor == "AC":
            self.pantalla.text = "0"

        elif valor == "DEL":

            if len(self.pantalla.text) > 1:
                self.pantalla.text = self.pantalla.text[:-1]
            else:
                self.pantalla.text = "0"

        elif valor == "π":
            self.pantalla.text += str(math.pi)

        elif valor == "^":
            self.pantalla.text += "**"

        elif valor == "x²":
            self.pantalla.text += "**2"

        elif valor == "√":
            self.pantalla.text += "sqrt("

        elif valor == "÷":
            self.pantalla.text += "/"

        elif valor == "×":
            self.pantalla.text += "*"

        elif valor == "=":

            try:

                expresion = self.pantalla.text

                expresion = expresion.replace("sin", "math.sin")
                expresion = expresion.replace("cos", "math.cos")
                expresion = expresion.replace("tan", "math.tan")
                expresion = expresion.replace("log", "math.log10")
                expresion = expresion.replace("sqrt", "math.sqrt")

                resultado = str(eval(expresion))

                self.pantalla.text = resultado

            except:
                self.pantalla.text = "Error"

        else:
            self.pantalla.text += valor


class CalculadoraApp(App):

    def build(self):
        self.title = "Calculadora Científica Pro"
        return Calculadora()


CalculadoraApp().run()