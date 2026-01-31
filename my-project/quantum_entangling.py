from manim import *
import quantum_animation_toolbox as qat

class EntanglingAtoms(Scene):
    def construct(self):
        # Create 4 Qubits (atoms) arranged in a grid
        qubits = qat.QubitArray(layout="grid", rows=2, cols=2, qubit_spacing=1.5)
        self.add(qubits)  # Add the array of qubits to the scene

        # Apply Hadamard gate to each qubit to create superposition
        self.play(*[qat.Hadamard(qubits.get_qubit(i)) for i in range(4)])
        self.wait(1)

        # Apply CNOT gates between pairs of qubits for entanglement
        self.play(
            qat.CNOT(qubits.get_qubit(0), qubits.get_qubit(1)), 
            qat.CNOT(qubits.get_qubit(2), qubits.get_qubit(3))
        )
        self.wait(1)
