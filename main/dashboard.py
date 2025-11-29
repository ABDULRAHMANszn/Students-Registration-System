from PyQt5.QtWidgets import (
    QWidget, QMainWindow, QLabel, QPushButton, QVBoxLayout,
    QHBoxLayout, QFrame, QStackedWidget, QTableWidget,
    QTableWidgetItem
)
from PyQt5.QtGui import QFont, QPixmap
from PyQt5.QtCore import Qt


class DashboardWindow(QMainWindow):
    def __init__(self, prof_name="Professor"):
        super().__init__()

        self.setWindowTitle("Professor Dashboard")
        self.setGeometry(300, 150, 1200, 680)

        # Main container widget
        main_widget = QWidget()
        self.setCentralWidget(main_widget)

        #MAIN LAYOUT 
        main_layout = QHBoxLayout(main_widget)

        # 1) SIDEBAR

        sidebar = QFrame()
        sidebar.setFixedWidth(260)
        sidebar.setStyleSheet("background-color: #0B3C5D; color: white;")

        side_layout = QVBoxLayout(sidebar)
        side_layout.setAlignment(Qt.AlignTop)

        # Profile picture
        profile_pic = QLabel()
        profile_pic.setPixmap(QPixmap("assets/profile.png"))
        profile_pic.setScaledContents(True)
        profile_pic.setFixedSize(120, 120)

        # Professor name
        prof_label = QLabel(prof_name)
        prof_label.setFont(QFont("Arial", 16))
        prof_label.setAlignment(Qt.AlignCenter)

        side_layout.addWidget(profile_pic, alignment=Qt.AlignCenter)
        side_layout.addWidget(prof_label, alignment=Qt.AlignCenter)

        # Sidebar buttons
        buttons = [
            "Main Overview",
            "Approve Courses",
            "Courses",
            "Marks",
            "Profile",
            "Logout"
        ]

        self.sidebar_buttons = []
        for index, text in enumerate(buttons):
            btn = QPushButton(text)
            btn.setStyleSheet("""
                QPushButton {
                    color: white;
                    background-color: transparent;
                    text-align: left;
                    padding: 15px;
                    border: none;
                    font-size: 16px;
                }
                QPushButton:hover {
                    background-color: #145374;
                }
            """)

            btn.clicked.connect(lambda _, i=index: self.pages.setCurrentIndex(i))

            self.sidebar_buttons.append(btn)
            side_layout.addWidget(btn)

        # 2) MAIN CONTENT AREA

        content = QFrame()
        content_layout = QVBoxLayout(content)

        self.pages = QStackedWidget()
        content_layout.addWidget(self.pages)

        # Create pages
        self.page_overview = self.createOverviewPage()
        self.page_approve = self.createApprovePage()
        self.page_courses = self.createCoursesPage()
        self.page_marks = self.createMarksPage()
        self.page_profile = self.createProfilePage()

        # Add to stacked widget
        self.pages.addWidget(self.page_overview)  # index 0
        self.pages.addWidget(self.page_approve)   # index 1
        self.pages.addWidget(self.page_courses)   # index 2
        self.pages.addWidget(self.page_marks)     # index 3
        self.pages.addWidget(self.page_profile)   # index 4

        # Add all to main layout
        main_layout.addWidget(sidebar)
        main_layout.addWidget(content)

    # OVERVIEW PAGE

    def createOverviewPage(self):
        page = QWidget()
        layout = QVBoxLayout(page)

        title = QLabel("Professor Dashboard Overview")
        title.setFont(QFont("Arial", 24))
        title.setStyleSheet("color: #145374; margin-bottom: 20px;")

        # Example dashboard cards
        card1 = self.createCard("Total Courses", "5")
        card2 = self.createCard("Pending Approvals", "12")
        card3 = self.createCard("Total Students", "120")

        card_row = QHBoxLayout()
        card_row.addWidget(card1)
        card_row.addWidget(card2)
        card_row.addWidget(card3)

        layout.addWidget(title)
        layout.addLayout(card_row)
        layout.addStretch()

        return page

    # APPROVE COURSES PAGE

    def createApprovePage(self):
        page = QWidget()
        layout = QVBoxLayout(page)

        title = QLabel("Approve Course Selections")
        title.setFont(QFont("Arial", 22))
        title.setStyleSheet("color: #196297; margin-bottom: 20px;")
        layout.addWidget(title)

        # Table
        self.approve_table = QTableWidget()
        self.approve_table.setColumnCount(4)
        self.approve_table.setHorizontalHeaderLabels(["Student Name", "Course", "Section", "Status"])
        self.approve_table.setRowCount(5)  # Placeholder

        example_data = [
            ("Salman", "Database", "DS101", "Pending"),
            ("abood", "Calculus I", "MA101", "Pending"),
            ("saed", "Algorithms", "CS201", "Pending")
        ]

        for row, (student, course, section, status) in enumerate(example_data):
            self.approve_table.setItem(row, 0, QTableWidgetItem(student))
            self.approve_table.setItem(row, 1, QTableWidgetItem(course))
            self.approve_table.setItem(row, 2, QTableWidgetItem(section))
            self.approve_table.setItem(row, 3, QTableWidgetItem(status))

        self.approve_table.setStyleSheet("font-size: 16px;")
        self.approve_table.horizontalHeader().setStretchLastSection(True)

        layout.addWidget(self.approve_table)

        # Buttons
        btn_layout = QHBoxLayout()

        approve_btn = QPushButton("Approve")
        reject_btn = QPushButton("Reject")

        approve_btn.setStyleSheet(self.buttonStyle())
        reject_btn.setStyleSheet(self.buttonStyle())

        btn_layout.addWidget(approve_btn)
        btn_layout.addWidget(reject_btn)

        layout.addLayout(btn_layout)
        return page

    # OTHER PAGES

    def createCoursesPage(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.addWidget(QLabel("Courses Page"))
        return page

    def createMarksPage(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.addWidget(QLabel("Marks Page"))
        return page

    def createProfilePage(self):
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.addWidget(QLabel("Profile Page"))
        return page

    # CARD WIDGET

    def createCard(self, title, value):
        card = QFrame()
        card.setStyleSheet("""
            background: white;
            border-radius: 12px;
            padding: 20px;
            font-size: 18px;
        """)
        card.setFixedSize(250, 150)

        layout = QVBoxLayout(card)
        t = QLabel(title)
        t.setFont(QFont("Arial", 14))
        v = QLabel(value)
        v.setFont(QFont("Arial", 28))
        v.setStyleSheet("color: #0B3C5D;")

        layout.addWidget(t)
        layout.addWidget(v)
        layout.setAlignment(Qt.AlignCenter)
        return card

    # BUTTON STYLE

    def buttonStyle(self):
        return """
            QPushButton {
                background-color: #196297;
                color: white;
                padding: 10px 20px;
                font-size: 16px;
                border-radius: 10px;
            }
            QPushButton:hover {
                background-color: #145374;
            }
        """
