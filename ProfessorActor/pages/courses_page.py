from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QTableWidget, QHeaderView, QTableWidgetItem
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt

class MyCoursesPage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        
        title = QLabel("My Courses")
        title.setFont(QFont("Arial", 22, QFont.Bold))
        title.setStyleSheet("color: #196297; margin-bottom: 20px;")
        layout.addWidget(title)

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["Code", "Course Name", "Schedule", "Room", "Capacity"])
        
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.verticalHeader().setVisible(False)
        self.table.setAlternatingRowColors(True)
        self.table.setStyleSheet("""
            QTableWidget {
                border: 1px solid #dcdcdc;
                font-size: 14px;
                background-color: white;
                alternate-background-color: #f9f9f9;
            }
            QHeaderView::section {
                background-color: #f1f2f6;
                padding: 12px;
                border: none;
                font-weight: bold;
                color: #0B3C5D;
            }
        """)

        layout.addWidget(self.table)
        self.load_data()

    def load_data(self):
        courses = [
            ("CSE 305", "Database", "Mon 09:00 - 11:50", "B204", "28 / 30"),
            ("CSE 101", "Intro", "Tue 13:00 - 15:50", "A101", "45 / 50"),
            ("CSE 401", "Project", "Jum3a 10:00 - 12:00", "Lab3", "12 / 15"),
        ]
        
        self.table.setRowCount(len(courses))
        for row, data in enumerate(courses):
            for col, value in enumerate(data):
                item = QTableWidgetItem(value)
                item.setTextAlignment(Qt.AlignCenter)
                self.table.setItem(row, col, item)