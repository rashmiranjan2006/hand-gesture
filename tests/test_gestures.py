import unittest
from src.gesture_recognition import GestureRecognizer

class TestGestureRecognition(unittest.TestCase):
	def setUp(self):
		self.recognizer = GestureRecognizer()

	def test_open_hand(self):
		# Simulate 5 fingers up (open hand)
		lm = [(0,0)]*21
		lm[4] = (10, 0)   # Thumb right
		lm[3] = (0, 0)
		for tip in [8, 12, 16, 20]:
			lm[tip] = (0, 0)
			lm[tip-2] = (0, 10)
		self.assertEqual(self.recognizer.recognize(lm), "OPEN_HAND")

	def test_close_hand(self):
		# Simulate 0 fingers up (fist)
		lm = [(0,0)]*21
		lm[4] = (0, 0)
		lm[3] = (10, 0)
		for tip in [8, 12, 16, 20]:
			lm[tip] = (0, 10)
			lm[tip-2] = (0, 0)
		self.assertEqual(self.recognizer.recognize(lm), "FIST")

	def test_no_hand(self):
		# Simulate no hand (empty or wrong landmarks)
		self.assertEqual(self.recognizer.recognize([]), "NO_HAND")
		self.assertEqual(self.recognizer.recognize([(0,0)]*10), "NO_HAND")

if __name__ == "__main__":
	unittest.main()
