
from manim import *

class BusquedaLineal(Scene):
    def construct(self):
        numeros = VGroup()

        for i in range(1, 101):
            numero = Text(str(i), font_size=25)
            numeros.add(numero)

        numeros.arrange_in_grid(
            rows=10,
            cols=10,
            buff=0.25
        )

        self.play(FadeIn(numeros), run_time=1)

        objetivo = 61

        for i in range(objetivo):
            self.play(
                numeros[i].animate.set_color(RED),
                run_time=0.035
            )

        self.play(
            numeros[objetivo - 1].animate.set_color(GREEN),
            run_time=0.5
        )

        self.wait(1)
