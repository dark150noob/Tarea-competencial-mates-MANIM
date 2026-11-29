from manim import *

class BusquedaBinaria(Scene):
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
        izquierda = 1
        derecha = 100

        while izquierda <= derecha:
            medio = (izquierda + derecha) // 2

            self.play(
                numeros[medio - 1].animate.set_color(YELLOW),
                run_time=0.35
            )

            if medio == objetivo:
                self.play(
                    numeros[medio - 1].animate.set_color(GREEN),
                    run_time=0.5
                )
                break

            elif medio < objetivo:
                descartados = [
                    numeros[i - 1]
                    for i in range(izquierda, medio + 1)
                ]

                self.play(
                    *[n.animate.set_color(RED) for n in descartados],
                    run_time=0.4
                )

                izquierda = medio + 1

            else:
                descartados = [
                    numeros[i - 1]
                    for i in range(medio, derecha + 1)
                ]

                self.play(
                    *[n.animate.set_color(RED) for n in descartados],
                    run_time=0.4
                )

                derecha = medio - 1

        self.wait(1)
