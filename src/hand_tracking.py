

import cv2
import numpy as np
from mediapipe.tasks.python.vision.hand_landmarker import HandLandmarker, HandLandmarkerOptions, HandLandmarkerResult
from mediapipe.tasks.python.vision.core.image import Image, ImageFormat
from mediapipe.tasks.python.core.base_options import BaseOptions

class HandTracker:
	def __init__(self, max_num_hands=1, detection_confidence=0.7, tracking_confidence=0.7):
		# Download the hand landmark model if not present
		model_path = "hand_landmarker.task"
		import os
		if not os.path.exists(model_path):
			import urllib.request
			url = "https://storage.googleapis.com/mediapipe-assets/hand_landmarker.task"
			urllib.request.urlretrieve(url, model_path)

		self.options = HandLandmarkerOptions(
			base_options=BaseOptions(model_asset_path=model_path),
			num_hands=max_num_hands,
			min_hand_detection_confidence=detection_confidence,
			min_hand_presence_confidence=tracking_confidence,
			min_tracking_confidence=tracking_confidence
		)
		self.detector = HandLandmarker.create_from_options(self.options)

	def find_hands(self, img, draw=True):
		# Convert OpenCV image (BGR) to MediaPipe Image (RGB)
		img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
		mp_image = Image(image_format=ImageFormat.SRGB, data=img_rgb)
		result: HandLandmarkerResult = self.detector.detect(mp_image)
		hand_landmarks = []
		if result.hand_landmarks:
			for handLms in result.hand_landmarks:
				lm_list = []
				for lm in handLms:
					h, w, c = img.shape
					cx, cy = int(lm.x * w), int(lm.y * h)
					lm_list.append((cx, cy))
				hand_landmarks.append(lm_list)
				if draw:
					for point in lm_list:
						cv2.circle(img, point, 5, (0,255,0), -1)
		return img, hand_landmarks
