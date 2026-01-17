
import numpy as np
import config

class GestureRecognizer:
	def __init__(self):
		pass

	def recognize(self, landmarks):
		if not landmarks or len(landmarks) != 21:
			return "NO_HAND"
		fingers = self.count_fingers(landmarks)
		if fingers == config.FINGER_COUNT_OPEN:
			return "OPEN_HAND"
		elif fingers == config.FINGER_COUNT_FIST:
			return "FIST"
		else:
			return "NO_HAND"

	def count_fingers(self, lm):
		# Thumb
		count = 0
		if lm[4][0] > lm[3][0]:
			count += 1
		# Fingers
		tips = [8, 12, 16, 20]
		for tip in tips:
			if lm[tip][1] < lm[tip-2][1]:
				count += 1
		return count
