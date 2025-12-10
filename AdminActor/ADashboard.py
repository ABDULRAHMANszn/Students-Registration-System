import sys

from PyQt5.QtWidgets import (
    QWidget, QLabel, QLineEdit, QComboBox, QTextEdit, QSpinBox,
    QFrame, QPushButton, QVBoxLayout, QMainWindow, QStackedWidget, QCheckBox, QApplication, QHBoxLayout
)
from PyQt5.QtGui import QFont, QPixmap, QIcon
from PyQt5.QtCore import Qt, QSize
from AdminActor.ManageStudent import ManageStudents
from AdminActor.ManageStaff import ManageStaff
from AdminActor.ManageCourse import ManageCourses
from PyQt5.QtSql import QSqlDatabase






class Main(QWidget):
    def __init__(self):
        super().__init__()


class Dashboard(QMainWindow):
    def __init__(self, db):
        super().__init__()
        self.setFixedSize(1244, 700)
        self.setWindowTitle("Dashboard")
        self.setWindowIcon(QIcon("assets/icon.png"))

        self.setup_form()

        db = QSqlDatabase.addDatabase("QODBC")

        connection_string = (
            "Driver={ODBC Driver 17 for SQL Server};"
            "Server=13.48.138.23,1433;"
            "Database=STUDENT_Managment;"
            "Uid=abood;"
            "Pwd=Fsmvu1453!;"
            "Encrypt=no;"
            "TrustServerCertificate=yes;"
        )

        db.setDatabaseName(connection_string)

        if not db.open():
            print("Failed to connect:", db.lastError().text())
        else:
            print("Connected Successfully!")

       

    def setup_form(self):
        self.right_frame = QFrame(self)
        self.right_frame.setGeometry(300, 0, 944, 700)
        self.right_frame.setStyleSheet("background-color: #f1f2f6;")

        self.left_frame = QFrame(self)
        self.left_frame.setGeometry(0, 0, 300, 700)
        self.left_frame.setStyleSheet("background-color: #0B3C5D;")

        self.label = QLabel(self.left_frame)
        pixmap = QPixmap("assets/image.png").scaled(180, 180, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        self.label.setPixmap(pixmap)
        self.label.setGeometry(55, 40, pixmap.width(), pixmap.height())

        button_style = """
            QPushButton {
                background-color: transparent;
                color: white;
                border: none;
                font-size: 25px;
                text-align: left;
                padding-left: 60px;
            }

            QPushButton:hover {
                background-color: rgba(255, 255, 255, 0.08);
                
            }
        """

        self.create_card("Manage Students", 250)
        self.create_card("Manage Staff", 325)
        self.create_card("Manage Course", 400)

        self.btn_signout = QPushButton(" Sign out", self.left_frame)
        self.btn_signout.setGeometry(0, 600, 350, 50)
        self.btn_signout.setStyleSheet(button_style)
        self.btn_signout.setIcon(QIcon("assets/signout.png"))
        self.btn_signout.setIconSize(QSize(22, 22))

        self.loadPage(ManageStudents())

    def create_card(self, title, y):
        card = QFrame(self.left_frame)
        card.setGeometry(0, y, 300, 55)

        layout = QHBoxLayout(card)
        layout.setContentsMargins(0, 5, 10, 5)
        layout.setAlignment(Qt.AlignLeft)

        btn = QPushButton(title, card)
        btn.setFixedSize(300, 50)
        btn.setStyleSheet("""
            QPushButton {
                text-align: left;
                color: #ffffff;
                font-size: 22px;
                font-weight: bold;
                background-color: #0B3C5D;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: rgba(255,255,255,0.15);

            }
        """)

        layout.addWidget(btn)
        btn.clicked.connect(lambda: self.handle_card(btn))

    def handle_card(self, btn):
       

        if btn.text() == "Manage Course":
            self.loadPage(ManageCourses())

        elif btn.text() == "Manage Students":
            self.loadPage(ManageStudents())
            
        elif btn.text() == "Manage Staff":
            self.loadPage(ManageStaff())

    def loadPage(self, widget):
        for child in self.right_frame.findChildren(QWidget):
            child.deleteLater()

        widget.setParent(self.right_frame)
        widget.setGeometry(0, 0, 900, 680)
        widget.show()


#if __name__ == "__main__":
   # app = QApplication(sys.argv)
  #  window = Dashboard()
  #  window.show()
  #  sys.exit(app.exec_())
