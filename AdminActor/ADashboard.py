from PyQt5.QtWidgets import (
    QWidget, QLabel, QLineEdit, QComboBox, QTextEdit, QSpinBox,
    QFrame, QPushButton, QVBoxLayout, QMainWindow, QStackedWidget, QCheckBox, QApplication
)
from PyQt5.QtGui import QFont, QPixmap, QIcon
from PyQt5.QtCore import Qt, QSize
#from ALogin import MainWindow
import sys


class Main(QWidget):
    def __init__(self):
        super().__init__()
    

class Dashboard(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setFixedSize(1244, 700)
        self.setWindowTitle("Dashboard")
        self.setWindowIcon(QIcon("assets/icon.png"))

        self.c = QFrame(self)
        self.setCentralWidget(self.c)
        self.setup_form()

    def setup_form(self):
        self.right_frame = QFrame(self.c)
        self.right_frame.setGeometry(300, 0, 900, 680)
        self.right_frame.setStyleSheet("background-color: #f1f2f6;")

        self.left_frame = QFrame(self.c)
        self.left_frame.setGeometry(0, 0, 300, 700)
        self.left_frame.setStyleSheet("background-color: #0B3C5D;")

        self.label = QLabel(self.left_frame)
        pixmap = QPixmap("assets/image.png").scaled(220, 220, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        self.label.setPixmap(pixmap)
        self.label.setGeometry(40, 30, pixmap.width(), pixmap.height())


        button_style = """
            QPushButton {
                background-color: transparent;
                color: white;
                border: none;
                font-size: 25px;
                text-align: left;
                padding-left: 60px;
            }
            QPushButton:checked {
                background-color: rgba(255, 255, 255, 0.15);
                color: white;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 0.08);
            }
        """

        self.btn_main = QPushButton(" Add Students ", self.left_frame)
        self.btn_main.setGeometry(0, 250, 350, 50)
        self.btn_main.setCheckable(True)
        self.btn_main.setStyleSheet(button_style)
        self.btn_main.setIcon(QIcon("assets/student.png"))
        self.btn_main.setIconSize(QSize(22, 22))

        self.btn_Subsc = QPushButton(" Add Instructor ", self.left_frame)
        self.btn_Subsc.setGeometry(0, 300, 350, 50)
        self.btn_Subsc.setCheckable(True)
        self.btn_Subsc.setStyleSheet(button_style)
        self.btn_Subsc.setIcon(QIcon("assets/professor.png"))
        self.btn_Subsc.setIconSize(QSize(22, 22))

        self.btn_service = QPushButton(" Add Course ", self.left_frame)
        self.btn_service.setGeometry(0, 350, 350, 50)
        self.btn_service.setCheckable(True)
        self.btn_service.setStyleSheet(button_style)
        self.btn_service.setIcon(QIcon("assets/course.png"))
        self.btn_service.setIconSize(QSize(22, 22))


        self.btn_signout = QPushButton(" Sign out", self.left_frame)
        self.btn_signout.setGeometry(0, 600, 350, 50)
        self.btn_signout.setCheckable(True)
        self.btn_signout.setStyleSheet(button_style)
        self.btn_signout.setIcon(QIcon("assets/signout.png"))
        self.btn_signout.setIconSize(QSize(22, 22))

        #self.btn_signout.clicked.connect(self.open_login)

        self.stack = QStackedWidget(self.right_frame)
        self.stack.setGeometry(0, 0, 900, 680)



      
       



    #def open_login(self):
       # self.login_window = MainWindow()
       # self.login_window.show()
       # self.close()

#
# if __name__ == "__main__":
#     create_tables()
#     app = QApplication(sys.argv)
#     window = Dashboard(self.username)
#     window.show()
#     sys.exit(app.exec_())
