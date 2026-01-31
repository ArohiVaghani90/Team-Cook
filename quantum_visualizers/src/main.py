from manimlib import *
import numpy as np

QUERA_PURPLE = "#6B2E9E"
QUERA_BLUE = "#00A3E0"
QUERA_CYAN = "#00CED1"
QUERA_RED = "#E63946"
QUERA_GREEN = "#06D6A0"
QUERA_GOLD = "#FFD700"
QUERA_LGRAY = "#D3D3D3"
QUERA_MGRAY = "#808080"
QUERA_DKPURPLE = "#2D1B3D"
QUERA_ORANGE = "#FF6B35"

class SimpleQubit(VGroup):
    def __init__(self, position=ORIGIN, radius=0.15, color=WHITE):
        super().__init__()
        self.radius = radius
        self.original_color = color
        
        self.dot = Dot(
            point=position,
            radius=radius,
            color=color,
            fill_opacity=1
        )
        
        self.glow = Dot(
            point=position,
            radius=radius * 2,
            color=color,
            fill_opacity=0.2
        )
        
        self.add(self.glow, self.dot)
        
    def get_center(self):
        return self.dot.get_center()
    
    def move_to(self, point):
        self.dot.move_to(point)
        self.glow.move_to(point)
        return self


class SurfaceCodeAnimation(Scene):
    def construct(self):
        self.camera.background_color = QUERA_DKPURPLE
        
        self.introduction()
        self.setup_lattice()
        self.initialize_qubits()
        self.syndrome_measurement_demo()
        self.error_injection()
        self.error_correction()
        self.conclusion()
    
    def introduction(self):
        title = Text(
            "Surface Code Error Correction",
            font_size=60,
            color=WHITE
        )
        
        subtitle = Text(
            "on Neutral-Atom Quantum Hardware",
            font_size=40,
            color=QUERA_LGRAY
        ).next_to(title, DOWN, buff=0.4)
        
        team_name = Text(
            "Team: Quantum Visualizers",
            font_size=30,
            color=QUERA_GOLD
        ).next_to(subtitle, DOWN, buff=0.8)
        
        self.play(Write(title), run_time=1)
        self.play(FadeIn(subtitle), FadeIn(team_name), run_time=1)
        self.wait(2)
        
        self.play(FadeOut(title), FadeOut(subtitle), FadeOut(team_name), run_time=0.5)
        self.wait(0.5)
    
    def setup_lattice(self):
        self.data_positions = [
            (-2, 2, 0), (0, 2, 0), (2, 2, 0),
            (-2, 0, 0), (0, 0, 0), (2, 0, 0),
            (-2, -2, 0), (0, -2, 0), (2, -2, 0)
        ]
        
        self.z_ancilla_positions = [
            (-1, 1, 0), (1, 1, 0),
            (-1, -1, 0), (1, -1, 0)
        ]
        
        self.data_qubits = VGroup()
        for pos in self.data_positions:
            qubit = SimpleQubit(
                position=np.array(pos),
                radius=0.2,
                color=QUERA_PURPLE
            )
            self.data_qubits.add(qubit)
        
        self.z_ancillas = VGroup()
        for pos in self.z_ancilla_positions:
            qubit = SimpleQubit(
                position=np.array(pos),
                radius=0.15,
                color=QUERA_BLUE
            )
            self.z_ancillas.add(qubit)
        
        legend = self.create_legend()
        
        self.play(
            LaggedStart(*[FadeIn(q) for q in self.data_qubits], lag_ratio=0.1),
            FadeIn(legend),
            run_time=2
        )
        self.wait(0.5)
        
        self.play(
            LaggedStart(*[FadeIn(q) for q in self.z_ancillas], lag_ratio=0.15),
            run_time=1.5
        )
        
        self.draw_lattice_edges()
        
        self.wait(2)
        self.play(FadeOut(legend), run_time=0.5)
    
    def create_legend(self):
        data_dot = Dot(radius=0.1, color=QUERA_PURPLE)
        data_text = Text("Data Qubit", font_size=20, color=WHITE).next_to(data_dot, RIGHT, buff=0.2)
        data_item = VGroup(data_dot, data_text)
        
        anc_dot = Dot(radius=0.08, color=QUERA_BLUE)
        anc_text = Text("Z Ancilla", font_size=20, color=WHITE).next_to(anc_dot, RIGHT, buff=0.2)
        anc_item = VGroup(anc_dot, anc_text)
        
        legend = VGroup(data_item, anc_item).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        legend.scale(0.8).to_corner(UR, buff=0.5)
        
        return legend
    
    def draw_lattice_edges(self):
        edges = VGroup()
        
        connections = [
            ((-1, 1, 0), [(-2, 2, 0), (0, 2, 0), (-2, 0, 0), (0, 0, 0)]),
            ((1, 1, 0), [(0, 2, 0), (2, 2, 0), (0, 0, 0), (2, 0, 0)]),
            ((-1, -1, 0), [(-2, 0, 0), (0, 0, 0), (-2, -2, 0), (0, -2, 0)]),
            ((1, -1, 0), [(0, 0, 0), (2, 0, 0), (0, -2, 0), (2, -2, 0)]),
        ]
        
        for anc_pos, data_pos_list in connections:
            for data_pos in data_pos_list:
                line = Line(
                    np.array(anc_pos),
                    np.array(data_pos),
                    stroke_width=1,
                    stroke_color=QUERA_MGRAY,
                    stroke_opacity=0.3
                )
                edges.add(line)
        
        self.play(ShowCreation(edges), run_time=1.5)
        self.lattice_edges = edges
        self.wait(0.5)
    
    def initialize_qubits(self):
        init_text = Text(
            "Initializing: Data qubits → |+⟩",
            font_size=32,
            color=QUERA_LGRAY
        ).to_edge(UP)
        
        self.play(FadeIn(init_text))
        
        animations = []
        for qubit in self.data_qubits:
            animations.append(qubit.animate.scale(1.3).set_opacity(0.7))
        
        self.play(*animations, run_time=0.5)
        
        animations = []
        for qubit in self.data_qubits:
            animations.append(qubit.animate.scale(1/1.3).set_opacity(1))
        
        self.play(*animations, run_time=0.5)
        
        self.wait(1)
        self.play(FadeOut(init_text))
        self.wait(0.5)
    
    def syndrome_measurement_demo(self):
        syndrome_text = Text(
            "Syndrome Measurement Cycle",
            font_size=32,
            color=QUERA_GOLD
        ).to_edge(UP)
        
        self.play(FadeIn(syndrome_text))
        self.wait(0.5)
        
        z_anc = self.z_ancillas[0]
        original_pos = z_anc.get_center()
        
        tweezer = Circle(
            radius=0.25,
            stroke_color=QUERA_GOLD,
            stroke_width=3,
            fill_opacity=0.1,
            fill_color=QUERA_GOLD
        ).move_to(z_anc.get_center())
        
        self.play(FadeIn(tweezer, scale=0.5), run_time=0.3)
        
        target_data = self.data_qubits[0]
        target_pos = target_data.get_center() + np.array([0, 0.6, 0])
        
        self.play(
            z_anc.animate.move_to(target_pos),
            tweezer.animate.move_to(target_pos),
            run_time=1
        )
        
        midpoint = (z_anc.get_center() + target_data.get_center()) / 2
        entangle_ellipse = Ellipse(
            width=0.6,
            height=0.3,
            color=QUERA_RED,
            fill_opacity=0.3
        ).move_to(midpoint).rotate(PI/2)
        
        self.play(
            FadeIn(entangle_ellipse),
            z_anc[1].animate.set_color(QUERA_RED),
            target_data[1].animate.set_color(QUERA_RED),
            run_time=0.4
        )
        
        self.wait(0.5)
        
        self.play(
            FadeOut(entangle_ellipse),
            z_anc[1].animate.set_color(QUERA_BLUE),
            target_data[1].animate.set_color(QUERA_PURPLE),
            run_time=0.4
        )
        
        self.play(
            z_anc.animate.move_to(original_pos),
            tweezer.animate.move_to(original_pos),
            run_time=1
        )
        
        self.play(FadeOut(tweezer), run_time=0.3)
        
        self.play(z_anc.animate.scale(1.5).set_opacity(0.5), run_time=0.3)
        self.play(z_anc.animate.scale(1/1.5).set_opacity(1), run_time=0.3)
        
        result = Text("0", font_size=40, color=QUERA_GREEN).next_to(z_anc, UP, buff=0.2)
        self.play(FadeIn(result))
        self.wait(1)
        
        self.play(FadeOut(result), FadeOut(syndrome_text))
    
    def error_injection(self):
        error_text = Text(
            "Error Injection: Bit Flip on Center Qubit",
            font_size=32,
            color=QUERA_RED
        ).to_edge(UP)
        
        self.play(FadeIn(error_text))
        
        error_qubit = self.data_qubits[4]
        
        lightning = Circle(
            radius=0.4,
            color=QUERA_RED,
            fill_opacity=0.8,
            stroke_width=4,
            stroke_color=YELLOW
        ).move_to(error_qubit.get_center())
        
        self.play(
            FadeIn(lightning, scale=0.5),
            error_qubit[1].animate.set_color(QUERA_RED),
            run_time=0.5
        )
        
        self.play(FadeOut(lightning), run_time=0.3)
        self.wait(1)
        
        detect_text = Text(
            "Error Detected in Syndrome",
            font_size=32,
            color=QUERA_GOLD
        ).to_edge(DOWN)
        
        self.play(FadeOut(error_text), FadeIn(detect_text))
        
        affected_ancillas = [self.z_ancillas[i] for i in [0, 1, 2, 3]]
        
        for anc in affected_ancillas:
            self.play(
                anc[1].animate.set_color(QUERA_ORANGE),
                anc.animate.scale(1.3),
                run_time=0.3
            )
            self.play(anc.animate.scale(1/1.3), run_time=0.3)
        
        self.wait(2)
        self.play(FadeOut(detect_text))
        
        self.error_qubit = error_qubit
        self.affected_ancillas = affected_ancillas
    
    def error_correction(self):
        correct_text = Text(
            "Applying Correction",
            font_size=32,
            color=QUERA_GREEN
        ).to_edge(UP)
        
        self.play(FadeIn(correct_text))
        self.wait(0.5)
        
        correction = Text(
            "X",
            font_size=64,
            color=QUERA_GREEN,
            weight=BOLD
        ).move_to(self.error_qubit.get_center())
        
        self.play(
            FadeIn(correction, scale=0.5),
            self.error_qubit.animate.scale(1.5),
            run_time=0.4
        )
        
        self.wait(0.3)
        
        self.play(
            FadeOut(correction),
            self.error_qubit[1].animate.set_color(QUERA_PURPLE),
            self.error_qubit.animate.scale(1/1.5),
            run_time=0.5
        )
        
        for anc in self.affected_ancillas:
            self.play(anc[1].animate.set_color(QUERA_BLUE), run_time=0.2)
        
        success_text = Text(
            "✓ Error Corrected Successfully",
            font_size=40,
            color=QUERA_GREEN
        ).move_to(ORIGIN)
        
        self.play(
            FadeOut(correct_text),
            FadeIn(success_text, scale=1.2),
            run_time=0.5
        )
        
        self.wait(2)
        self.play(FadeOut(success_text))
    
    def conclusion(self):
        self.play(
            FadeOut(self.data_qubits),
            FadeOut(self.z_ancillas),
            FadeOut(self.lattice_edges),
            run_time=1
        )
        
        conclusion_title = Text(
            "Fault-Tolerant Quantum Computing",
            font_size=50,
            color=WHITE
        ).shift(UP)
        
        conclusion_subtitle = Text(
            "Enabled by Surface Code Error Correction",
            font_size=35,
            color=QUERA_LGRAY
        ).next_to(conclusion_title, DOWN, buff=0.5)
        
        stats = VGroup(
            Text("✓ Real-time error detection", font_size=28, color=QUERA_GREEN),
            Text("✓ Efficient atom shuttling", font_size=28, color=QUERA_GREEN),
            Text("✓ Scalable architecture", font_size=28, color=QUERA_GREEN),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).next_to(conclusion_subtitle, DOWN, buff=0.8)
        
        self.play(
            Write(conclusion_title),
            FadeIn(conclusion_subtitle),
            run_time=1.5
        )
        
        self.wait(1)
        
        self.play(
            LaggedStart(*[FadeIn(stat) for stat in stats], lag_ratio=0.3),
            run_time=2
        )
        
        self.wait(3)
