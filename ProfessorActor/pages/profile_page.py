from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt5.QtGui import QFont

class ProfilePage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        title = QLabel("My Profile")
        title.setFont(QFont("Arial", 22))
        title.setStyleSheet("color: #196297; margin-bottom: 20px;")
        layout.addWidget(title)
        layout.addStretch()