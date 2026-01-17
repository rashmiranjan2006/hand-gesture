
import cv2
import time
import numpy as np

class FPS:
	def __init__(self):
		self.prev_time = time.time()
		self.fps = 0

	def update(self):
		curr_time = time.time()
		self.fps = 1 / (curr_time - self.prev_time)
		self.prev_time = curr_time
		return self.fps

def draw_text(img, text, pos=(10, 30), color=(0, 255, 0), scale=1, thickness=2):
	cv2.putText(img, str(text), pos, cv2.FONT_HERSHEY_SIMPLEX, scale, color, thickness, cv2.LINE_AA)
	return img

class GestureSmoother:
	def __init__(self, window_size=5):
		self.window_size = window_size
		self.gesture_queue = []

	def smooth(self, gesture):
		self.gesture_queue.append(gesture)
		if len(self.gesture_queue) > self.window_size:
			self.gesture_queue.pop(0)
		# Return the most frequent gesture in the window
		return max(set(self.gesture_queue), key=self.gesture_queue.count)
