
import cv2
import time
from camera import Camera
from hand_tracking import HandTracker
from gesture_recognition import GestureRecognizer
from game_controller import GameController
from utils import FPS, draw_text, GestureSmoother
import config

def main():
	cam = Camera()
	tracker = HandTracker()
	recognizer = GestureRecognizer()
	controller = GameController()
	fps_counter = FPS()
	smoother = GestureSmoother(window_size=config.SMOOTHING_WINDOW)

	try:
		while True:
			frame = cam.read_frame()
			frame, hands = tracker.find_hands(frame, draw=True)
			gesture = "NO_HAND"
			if hands:
				gesture = recognizer.recognize(hands[0])
			gesture = smoother.smooth(gesture)

			# Map gesture to game action

			# Ensure only one key is pressed at a time
			if gesture == "OPEN_HAND":
				controller.release_keys()  # Release brake if pressed
				controller.accelerate()
			elif gesture == "FIST":
				controller.release_keys()  # Release forward if pressed
				controller.brake()
			else:
				controller.release_keys()

			# Limit frame rate
			elapsed = 1.0 / config.MAX_FPS
			time.sleep(max(config.ACTION_DELAY, elapsed))

			# Draw gesture and FPS
			draw_text(frame, f"Gesture: {gesture}", (10, 40))
			fps = fps_counter.update()
			draw_text(frame, f"FPS: {int(fps)}", (10, 80))

			cv2.imshow("Hand Gesture Hill Climb Racing", frame)
			if cv2.waitKey(1) & 0xFF == 27:  # ESC to exit
				break
	finally:
		cam.release()
		cv2.destroyAllWindows()
		controller.release_keys()

if __name__ == "__main__":
	main()
