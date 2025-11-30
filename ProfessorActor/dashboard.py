from PyQt5.QtWidgets import (
    QWidget, QLabel, QFrame, QPushButton, QVBoxLayout,
    QMainWindow, QApplication, QHBoxLayout, QTableWidget, 
    QTableWidgetItem, QHeaderView, QGraphicsDropShadowEffect
)
from PyQt5.QtGui import QFont, QPixmap, QIcon, QColor
from PyQt5.QtCore import Qt, QSize
import sys

    
    #HP CLASS
class HomePage(QWidget):
    def __init__(self, prof_id):
        super().__init__()
        self.prof_id = prof_id 

        
        # Main Layout
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(30, 30, 30, 30)
        self.main_layout.setSpacing(30)

        #Welcom (ziinah)
        welcome = QLabel(f"Welcome back, {prof_id}")
        welcome.setFont(QFont("Arial", 24, QFont.Bold))
        welcome.setStyleSheet("color: #0B3C5D;")
        self.main_layout.addWidget(welcome)

        #metric card (ru7 ib7ath 3anhum ya battikh 7aj tesal ktir)
        cards_layout = QHBoxLayout()
        cards_layout.setSpacing(20)

        #c1
        self.card1 = self.create_card("Pending Approvals", "12", "#E74C3C") 
        cards_layout.addWidget(self.card1)

       #c2
        self.card2 = self.create_card("Active Courses", "3", "#27AE60")
        cards_layout.addWidget(self.card2)

        #c3
        self.card3 = self.create_card("Total Students", "84", "#F39C12")
        cards_layout.addWidget(self.card3)

        self.main_layout.addLayout(cards_layout)

        #taqwim
        lbl_schedule = QLabel("Today's Schedule")
        lbl_schedule.setFont(QFont("Arial", 18, QFont.Bold))
        lbl_schedule.setStyleSheet("color: #0B3C5D; margin-top: 20px;")
        self.main_layout.addWidget(lbl_schedule)

        #taqwil table
        self.schedule_table = QTableWidget()
        self.schedule_table.setColumnCount(3)
        self.schedule_table.setHorizontalHeaderLabels(["Time", "Course", "Room"])
        self.schedule_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.schedule_table.verticalHeader().setVisible(False)
        self.schedule_table.setStyleSheet("""
            QTableWidget {
                border: 1px solid #dcdcdc;
                background-color: white;
                font-size: 14px;
            }
            QHeaderView::section {
                background-color: #f1f2f6;
                padding: 10px;
                border: none;
                font-weight: bold;
            }
        """)
        
        #random ma3lumat for tasting (dummy info)
        data = [
            ("09:00 - 10:50", "Database Systems", "B204"),
            ("13:00 - 14:50","Intro to CS", "A101"),]
        
        self.schedule_table.setRowCount(len(data))
        for row, (time, course, room) in enumerate(data):
            self.schedule_table.setItem(row, 0, QTableWidgetItem(time))
            self.schedule_table.setItem(row, 1, QTableWidgetItem(course))
            self.schedule_table.setItem(row, 2, QTableWidgetItem(room))

        self.main_layout.addWidget(self.schedule_table)

    def create_card(self, title, value, color):
        card = QFrame()
        card.setStyleSheet(f"""
            QFrame {{
                background-color: white;
                border-radius: 10px;
                border-left: 5px solid {color};
            }}
        """)
        card.setFixedSize(250, 120)
        
        #slight shadow for card (# if needed)
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        shadow.setColor(QColor(0, 0, 0, 30))
        shadow.setOffset(0, 2)
        card.setGraphicsEffect(shadow)

        layout = QVBoxLayout(card)
        
        lbl_value = QLabel(value)
        lbl_value.setFont(QFont("Arial", 30, QFont.Bold))
        lbl_value.setStyleSheet(f"color: {color}; border: none;")
        
        lbl_title = QLabel(title)
        lbl_title.setFont(QFont("Arial", 12))
        lbl_title.setStyleSheet("color: gray; border: none;")
        
        layout.addWidget(lbl_value)
        layout.addWidget(lbl_title)
        
        return card
    



    

        #OTHER PAGES

class ApproveCoursesPage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        title = QLabel("Approve Course Selections")
        title.setFont(QFont("Arial", 22))
        title.setStyleSheet("color: #196297; margin-bottom: 20px;")
        layout.addWidget(title)
        layout.addStretch()

class MyCoursesPage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        title = QLabel("My Courses")
        title.setFont(QFont("Arial", 22))
        title.setStyleSheet("color: #196297; margin-bottom: 20px;")
        layout.addWidget(title)
        layout.addStretch()

class MarksPage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        title = QLabel("Students & Marks")
        title.setFont(QFont("Arial", 22))
        title.setStyleSheet("color: #196297; margin-bottom: 20px;")
        layout.addWidget(title)
        layout.addStretch()

class ProfilePage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        title = QLabel("My Profile")
        title.setFont(QFont("Arial", 22))
        title.setStyleSheet("color: #196297; margin-bottom: 20px;")
        layout.addWidget(title)
        layout.addStretch()

        
        
        
        
        
        
        #MAIN DASHBOARD

class ProfessorDashboard(QMainWindow):
    def __init__(self, prof_name="Professor"):
        super().__init__()

        self.prof_name = prof_name
        self.setFixedSize(1244, 700)
        self.setWindowTitle("Professor Dashboard")
        self.setWindowIcon(QIcon("assets/icon.png"))

        self.buildUI()
        
        #default load hp
        self.loadPage(HomePage(self.prof_name))

    def buildUI(self):
        #right
        self.right_frame = QFrame(self)
        self.right_frame.setGeometry(300, 0, 944, 700)
        self.right_frame.setStyleSheet("background-color: #f1f2f6;")

        #left
        self.left_frame = QFrame(self)
        self.left_frame.setGeometry(0, 0, 300, 700)
        self.left_frame.setStyleSheet("background-color: #0B3C5D;")

        #Uni logo
        logo = QLabel(self.left_frame)
        pixmap = QPixmap("assets/image.png").scaled(
            200, 200, Qt.KeepAspectRatio, Qt.SmoothTransformation
        )
        logo.setPixmap(pixmap)
        logo.setGeometry(50, 30, pixmap.width(), pixmap.height())

        
        #Prof label name
        # name_label = QLabel(self.prof_name, self.left_frame)
        # name_label.setFont(QFont("Arial", 20))
        # name_label.setStyleSheet("color: white;")
        # name_label.setGeometry(60, 210, 200, 50)

        
        #button custom
        self.menu_style = """
            QPushButton {
                background-color: transparent;
                color: white;
                border: none;
                font-size: 18px;
                font-weight: bold;
                text-align: left;
                padding-left: 40px;
            }
            QPushButton:hover {
                background-color: rgba(255,255,255,0.12);
                border-left: 5px solid #F39C12;
            }
        """

        
        #prof menu button
        self.btn_home = self.create_menu_button("Main", 280)
        self.btn_approve = self.create_menu_button("Approve Courses", 340)
        self.btn_courses = self.create_menu_button("My Courses", 400)
        self.btn_marks = self.create_menu_button("Students & Marks", 460)
        self.btn_profile = self.create_menu_button("Profile", 520)

        
        #SIGNOUT
        self.btn_signout = QPushButton(" Sign Out", self.left_frame)
        self.btn_signout.setGeometry(0, 600, 300, 50)
        self.btn_signout.setStyleSheet(self.menu_style)
        self.btn_signout.setIcon(QIcon("assets/signout.png"))
        self.btn_signout.setIconSize(QSize(22, 22))

        
        #SWITCH PAGE
        self.btn_home.clicked.connect(lambda: self.loadPage(HomePage(self.prof_name)))
        self.btn_approve.clicked.connect(lambda: self.loadPage(ApproveCoursesPage()))
        self.btn_courses.clicked.connect(lambda: self.loadPage(MyCoursesPage()))
        self.btn_marks.clicked.connect(lambda: self.loadPage(MarksPage()))
        self.btn_profile.clicked.connect(lambda: self.loadPage(ProfilePage()))
        
        
        #signout conn
        self.btn_signout.clicked.connect(self.sign_out)

    def create_menu_button(self, text, y):
        btn = QPushButton(text, self.left_frame)
        btn.setGeometry(0, y, 300, 50)
        btn.setStyleSheet(self.menu_style)
        return btn

    def loadPage(self, widget):
        for child in self.right_frame.findChildren(QWidget):
            child.deleteLater()
        
        widget.setParent(self.right_frame)
        widget.resize(944, 700)
        widget.show()

    def sign_out(self):
        # Import inside the function to avoid circular import error with PLogin.py
        from PLogin import MainWindow
        
        self.login_window = MainWindow()
        self.login_window.show()
        self.close()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ProfessorDashboard("Dr. Salman")
    window.show()
    sys.exit(app.exec_())