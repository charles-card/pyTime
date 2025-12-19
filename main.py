#!/usr/bin/python3
import datetime, threading, time

from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel


class MainWindow(QMainWindow):
	def __init__(self):
		super().__init__()
		self.time_thread = None

		self.setWindowTitle("pyTime")
		self.time_label = QLabel("")
		self.update_time_label("")
		self.setCentralWidget(self.time_label)

	def update_time_label(self, t):
		self.time_label.setText(t)

	def update_time(self):
		thread = threading.current_thread()
		while getattr(thread, "is_alive", True):
			self.update_time_label(datetime.datetime.now().strftime("%H:%M"))
			time.sleep(1)

	def close_time_thread(self):
		self.time_thread.is_alive = False

	def show(self):
		super(MainWindow, self).show()

		self.time_thread = threading.Thread(target=self.update_time)
		self.time_thread.start()

	def closeEvent(self, *args, **kwargs):
		self.close_time_thread() # Close time_thread before closing the application
		super(QMainWindow, self).closeEvent(*args, **kwargs)


class PyTime:
	def __init__(self):
		self.threads = []

		self.app = QApplication([])
		self.window = MainWindow()
		self.window.show()

	def start(self):
		self.app.exec()


if __name__ == '__main__':
	py_time = PyTime()
	py_time.start()
