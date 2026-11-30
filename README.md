# Team Cook - Surface Code Quantum Visualizer

A MIT iQuHACK 2026 project focused on visualizing quantum error correction using surface codes. This repository demonstrates how stabilizers detect and correct bit-flip and phase-flip errors in a simple, pedagogical way through a Manim animation.

## Overview

Our team built a visual explanation of a surface-code-based quantum error correction process. The animation walks through:

- data qubits storing quantum information
- Z and X stabilizers acting as syndrome detectors
- syndrome extraction and parity checks
- bit-flip and phase-flip errors
- correction operations that restore the logical state

The goal is to make the underlying ideas of quantum error correction more intuitive and easier to communicate to both technical and non-technical audiences.

## Why this project matters

Quantum computers are vulnerable to noise and decoherence. Surface codes are a leading quantum error correction architecture because they localize errors and allow them to be detected using nearby stabilizers. This project turns that concept into a clear, visual story that shows how repeated parity measurements reveal where an error occurred and how to repair it.

## Features

- Manim-based animated visualization of a surface-code lattice
- Distinct visual encoding for data qubits and stabilizers
- Bit-flip detection and correction explained with Z-stabilizers
- Phase-flip detection and correction explained with X-stabilizers
- Clear summary of the error-correction workflow
- Supporting media, slide deck, and rendered assets

## Project structure

```text
MIT-iQuHACK/
├── README.md
├── team_solutions/
│   ├── documentation.pdf
│   ├── media/
│   │   ├── Tex/
│   │   └── videos/
│   └── quantum_visualizers/
│       └── src/
│           ├── main.py
│           └── pyproject.toml
└── .git/
```

## Main implementation

The animation logic lives in:

- `team_solutions/quantum_visualizers/src/main.py`

This file defines the surface-code scene, stabilizers, syndrome extraction process, and the demonstrations for bit-flip and phase-flip corrections.

## Setup

### Prerequisites

- Python 3.13+
- pip
- a compatible system for Manim rendering

### Install dependencies

From the project root:

```bash
cd team_solutions/quantum_visualizers/src
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e .
```

If you prefer to install dependencies directly:

```bash
cd team_solutions/quantum_visualizers/src
python -m pip install manim numpy scipy pillow pycairo
```

## Run the animation

From the source directory:

```bash
cd team_solutions/quantum_visualizers/src
manim -pql main.py SurfaceCodeCombined
```

This renders the main surface-code animation. The generated output is stored under the media directory used by Manim.

## Presentation and media

The project also includes:

- a presentation deck in `team_solutions/documentation.pdf`
- supporting animation assets in `team_solutions/media/`
- a video summary and concept explanation linked below

### Video

- https://drive.google.com/file/d/1dsfywm6VoCp8yZpP8P8lwQRNcT1muC6G/view

### Presentation

- https://www.canva.com/design/DAHADN8g4NY/XYzDtfHPalMyD4U5YqFbOA/edit?utm_content=DAHADN8g4NY&utm_campaign=designshare&utm_medium=link2&utm_source=sharebutton

## Technical summary

The project models a small surface code lattice where:

- data qubits encode logical information
- Z-stabilizers detect bit-flip errors by measuring parity across neighboring data qubits
- X-stabilizers detect phase-flip errors by checking phase relationships
- the intersection of stabilizers with syndrome value -1 identifies the likely error location
- a corrective X or Z gate restores the system to a valid state

This allows the animation to explain a core quantum error correction concept in a visual and memorable way.

## Team

Team Cook

## Notes

The original project notes were consolidated into this README to keep the repository cleaner and make the main project summary easier to discover from the root.
