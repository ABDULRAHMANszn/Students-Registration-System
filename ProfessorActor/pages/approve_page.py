from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QTableWidget, QHeaderView, QHBoxLayout, QPushButton, QTableWidgetItem
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt

# Approval class
class ApproveCoursesPage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        
        # kalam albidayah
        title = QLabel("Approve Student Course Enrollment")
        title.setFont(QFont("Arial", 22, QFont.Bold))
        title.setStyleSheet("color: #196297; margin-bottom: 10px;")
        layout.addWidget(title)

        # tables
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Select", "Student ID", "Student Name", "Course Requested"])
        
        # table شكل
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents) # Make checkbox column small
        self.table.verticalHeader().setVisible(False)
        self.table.setStyleSheet("""
            QTableWidget {
                border: 1px solid #dcdcdc;
                font-size: 14px;
                background-color: white;
            }
            QHeaderView::section {
                background-color: #f1f2f6;
                padding: 8px;
                border: none;
                font-weight: bold;
                color: #0B3C5D;
            }
        """)

        layout.addWidget(self.table)

        # test data for 
        self.dummyData()

        # buttons
        btn_layout = QHBoxLayout()
        
        self.btn_reject = QPushButton("Reject Selected")
        self.btn_reject.setStyleSheet("""
            QPushButton {
                background-color: #E74C3C; 
                color: white; 
                font-size: 16px; 
                padding: 10px; 
                border-radius: 5px;
            }
            QPushButton:hover { background-color: #C0392B; }
        """)

        self.btn_approve = QPushButton("Approve Selected")
        self.btn_approve.setStyleSheet("""
            QPushButton {
                background-color: #27AE60; 
                color: white; 
                font-size: 16px; 
                padding: 10px; 
                border-radius: 5px;
            }
            QPushButton:hover { background-color: #219150; }
        """)

        btn_layout.addStretch() # Push buttons to the right
        btn_layout.addWidget(self.btn_reject)
        btn_layout.addWidget(self.btn_approve)
        
        layout.addLayout(btn_layout)

    def dummyData(self): # can # if needed
        req = [
            ("3213124", "ali nizam", "MAT 332"),
            ("4325151", "fashakhna", "CSE 305"),
            ("2022102", "fii", "CS2 101"),
            ("2053269", "alimtihan", "CSE 305"),
        ]

        self.table.setRowCount(len(req))

        for row, (stu_id, name, course) in enumerate(req):
            # checkboxes 
            checkbox_item = QTableWidgetItem()
            checkbox_item.setFlags(Qt.ItemIsUserCheckable | Qt.ItemIsEnabled)
            checkbox_item.setCheckState(Qt.Unchecked)
            self.table.setItem(row, 0, checkbox_item)

            # c1
            self.table.setItem(row, 1, QTableWidgetItem(stu_id))
            # c2
            self.table.setItem(row, 2, QTableWidgetItem(name))
            # c3
            self.table.setItem(row, 3, QTableWidgetItem(course))