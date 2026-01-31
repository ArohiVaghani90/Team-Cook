from manimlib import *

class SimpleTest(Scene):
    def construct(self):
        circle = Circle(color=BLUE)
        self.play(ShowCreation(circle))  # ManimGL uses ShowCreation, not Create
        self.wait()
