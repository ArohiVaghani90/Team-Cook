from manim import *
import quantum_animation_toolbox as qat


class AtomShuttling(Scene):
    def construct(self):
        # Create a grid of 4 Qubits (atoms)
        array = qat.QubitArray(layout="bigrid", rows=4, cols=4, qubit_spacing=1.0)
        self.add(array)

        # Wait a moment before moving atoms
        self.wait(0.5)

        # Create a DotLaserTweezer to pick up and move atoms
        tweezer = qat.DotLaserTweezer(position=ORIGIN, radius=0.3, color=BLUE)
        self.add(tweezer)

        # Move the first atom (qubit) with the tweezer
        self.play(tweezer.move_to(array.get_qubit(0).get_center()))
        self.play(tweezer.pick_up(array.get_qubit(0), show=True), run_time=0.5)

        # Move the atom to another location
        self.play(tweezer.animate.move_to(array.get_vacancy(3).get_center()), run_time=1.0)

        # Drop the atom (release the tweezer)
        self.play(tweezer.release(), run_time=0.3)
        self.wait(1)
