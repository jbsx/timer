from PyQt5.QtWidgets import QApplication, QLabel
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QFont
import sys

class Pomodoro(QLabel):
    def __init__(self, minutes=50):
        super().__init__()
        self.init_time = minutes * 60
        self.time_left = minutes * 60 + 1
        self.setFont(QFont("Helvetica", 18, QFont.Bold))
        self.setStyleSheet("color: yellow; background: transparent;")
        self.running = True
        self.countdown = True

        # Window flags: always on top, frameless, transparent
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool)
        self.setAttribute(Qt.WA_TranslucentBackground)

        # Timer
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_timer)
        self.timer.start(1000)
        self.update_timer()

        self.running = False

        self.show()

    def update_timer(self):
        if self.running:
            if self.time_left == 0:
                self.setStyleSheet("color: pink; background: transparent;")
                self.countdown = False

            if self.time_left > 0 and self.countdown:
                self.time_left -= 1
                mins, secs = divmod(self.time_left, 60)
                self.setText(f"{mins:02d}:{secs:02d}")
            if not self.countdown:
                self.time_left += 1
                mins, secs = divmod(self.time_left, 60)
                self.setText(f"-{mins:02d}:{secs:02d}")

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            if self.running:
                self.setStyleSheet("color: yellow")
                self.running = False
            else:
                if self.countdown:
                    self.setStyleSheet(f"color: white")
                else:
                    self.setStyleSheet(f"color: pink")
                self.running = True
            self.update_timer()
        elif event.button() == Qt.RightButton:
            self.running = False
            self.time_left = self.init_time
            self.countdown = True
            self.setStyleSheet("color: yellow")
            mins, secs = divmod(self.time_left, 60)
            self.setText(f"{mins:02d}:{secs:02d}")

def main():
    app = QApplication(sys.argv)
    app.setDesktopFileName("pomodoro")
    pip = Pomodoro()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
