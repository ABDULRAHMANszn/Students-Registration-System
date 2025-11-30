from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QHBoxLayout, QComboBox, QTableWidget, QPushButton, QHeaderView, QTableWidgetItem
from PyQt5.QtGui import QFont

class MarksPage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)

        title = QLabel("Student Marks Management")
        title.setFont(QFont("Arial", 22, QFont.Bold))
        title.setStyleSheet("color: #196297;")
        layout.addWidget(title)

        # Selector
        selector_layout = QHBoxLayout()
        lbl_select = QLabel("Select Course:")
        lbl_select.setFont(QFont("Arial", 12))
        
        self.course_combo = QComboBox()
        self.course_combo.addItems(["Select Course...", "CSE 305 - Database Systems", "CSE 101 - Intro to CS"])
        self.course_combo.setFixedSize(300, 35)
        self.course_combo.currentIndexChanged.connect(self.load_students)

        selector_layout.addWidget(lbl_select)
        selector_layout.addWidget(self.course_combo)
        selector_layout.addStretch()
        
        layout.addLayout(selector_layout)

        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(["ID", "Name", "Midterm", "Project", "Final", "Total", "Grade"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.verticalHeader().setVisible(False)
        self.table.setStyleSheet("background-color: white; font-size: 14px;")
        
        layout.addWidget(self.table)

        # Save Button
        self.btn_save = QPushButton("Save Grades")
        self.btn_save.setStyleSheet("""
            QPushButton {
                background-color: #0B3C5D; color: white; 
                font-size: 16px; padding: 10px; border-radius: 5px;
            }
            QPushButton:hover { background-color: #196297; }
        """)
        layout.addWidget(self.btn_save)

    def load_students(self):
        course = self.course_combo.currentText()
        if "Select" in course:
            self.table.setRowCount(0)
            return

        students = [
            ("2021001", "Ali Yilmaz", "80", "90", ""),
            ("2021045", "Ayse Demir", "45", "70", ""),
            ("2022102", "John Smith", "100", "95", "98"),
        ]

        self.table.setRowCount(len(students))
        for row, (stu_id, name, mid, proj, fin) in enumerate(students):
            self.table.setItem(row, 0, QTableWidgetItem(stu_id))
            self.table.setItem(row, 1, QTableWidgetItem(name))
            self.table.setItem(row, 2, QTableWidgetItem(mid))
            self.table.setItem(row, 3, QTableWidgetItem(proj))
            self.table.setItem(row, 4, QTableWidgetItem(fin))
            self.table.setItem(row, 5, QTableWidgetItem("--")) 
            self.table.setItem(row, 6, QTableWidgetItem("--"))