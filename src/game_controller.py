

import ctypes
import time
import config

# Windows API constants
KEYEVENTF_KEYUP = 0x0002
VK_CODE = {
	'up': 0x26,
	'down': 0x28,
	'left': 0x25,
	'right': 0x27
}

user32 = ctypes.WinDLL('user32', use_last_error=True)

def press_key(hexKeyCode):
	user32.keybd_event(hexKeyCode, 0, 0, 0)

def release_key(hexKeyCode):
	user32.keybd_event(hexKeyCode, 0, KEYEVENTF_KEYUP, 0)

class GameController:
	def __init__(self):
		self.last_action = None

	def accelerate(self):
		if self.last_action != 'ACCELERATE':
			self.release_keys()
			press_key(VK_CODE[config.KEY_ACCELERATE])
			self.last_action = 'ACCELERATE'

	def brake(self):
		if self.last_action != 'BRAKE':
			self.release_keys()
			press_key(VK_CODE[config.KEY_BRAKE])
			self.last_action = 'BRAKE'

	def release_keys(self):
		release_key(VK_CODE['up'])
		release_key(VK_CODE['down'])
		self.last_action = None
