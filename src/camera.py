
import cv2
import config

class Camera:
	def __init__(self, index=config.CAMERA_INDEX, width=config.FRAME_WIDTH, height=config.FRAME_HEIGHT):
		self.cap = cv2.VideoCapture(index)
		self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
		self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
		if not self.cap.isOpened():
			raise RuntimeError("Cannot open webcam")

	def read_frame(self):
		ret, frame = self.cap.read()
		if not ret:
			raise RuntimeError("Failed to read frame from camera")
		return frame

	def release(self):
		if self.cap:
			self.cap.release()
