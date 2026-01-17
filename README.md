# Hand Gesture Hill Climb Racing

## Overview
Control Hill Climb Racing using your hand gestures via webcam! This project uses computer vision and hand tracking to map gestures to game actions (accelerate, brake) for a touchless gaming experience.

## Features
- Real-time hand detection using MediaPipe
- Gesture recognition (Open Hand, Fist, No Hand)
- Maps gestures to keyboard controls for the game
- Easy configuration and modular code

## Installation
1. Clone this repository or copy the files to your system.
2. Install dependencies:
	```
	pip install -r requirements.txt
	```

## How to Run
- **Windows:** Double-click `run.bat` or run `python src/main.py`
- **Linux/Mac:** Run `sh run.sh` or `python3 src/main.py`

## Controls
| Gesture     | Action      |
|-------------|-------------|
| Open Hand   | Accelerate  |
| Fist        | Brake       |
| No Hand     | Release All |

## Project Structure
- `src/` : Source code (main, camera, hand tracking, gesture recognition, game controller, config, utils)
- `models/` : (Optional) ML model for advanced gesture recognition
- `assets/` : Images and icons for demo/UI
- `docs/` : Documentation, report, diagrams, PPT
- `tests/` : Unit tests
- `recordings/` : Demo video

## Viva/Presentation Points
- `main.py` integrates all modules and runs the system
- Modular, easy-to-extend code
- Mention `models/gesture_model.py` for future ML extension

## Requirements
- Webcam
- Hill Climb Racing game (PC)

## Acknowledgements
- Built with OpenCV, MediaPipe, PyAutoGUI, keyboard, numpy
