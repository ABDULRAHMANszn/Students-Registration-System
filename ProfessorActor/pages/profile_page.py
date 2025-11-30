from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QLineEdit, QPushButton, QFormLayout, QFrame, QTextEdit
)
from PyQt5.QtGui import QFont, QPixmap
from PyQt5.QtCore import Qt
import os

class ProfilePage(QWidget):
    def __init__(self):
        super().__init__()
        # Main Layout
        self.main_layout = QVBoxLayout(self)
        
        #title
        
        title = QLabel("My Profile Settings")
        title.setFont(QFont("Arial", 22, QFont.Bold))
        title.setStyleSheet("color: #196297; margin-bottom: 20px;")
        self.main_layout.addWidget(title)

        #اللي بيفقس بالنص
        content_layout = QHBoxLayout()
        
        #id card
        self.left_panel = QFrame()
        self.left_panel.setStyleSheet("background-color: white; border-radius: 10px; border: 1px solid #dcdcdc;")
        self.left_panel.setFixedSize(300, 500)
        
        left_layout = QVBoxLayout(self.left_panel)
        left_layout.setContentsMargins(20, 30, 20, 30)

        #pfp
        self.lbl_pic = QLabel()
        image_path = "assets/profile.png"
        
        # Check if file exists if not use square or text
        # if os.path.exists(image_path):
        #     pixmap = QPixmap(image_path).scaled(120, 120, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        #     self.lbl_pic.setPixmap(pixmap)
        # else:
        #     self.lbl_pic.setText("No Photo")
        #     self.lbl_pic.setStyleSheet("border: 2px dashed gray; color: gray; font-size: 14px;")
        #     self.lbl_pic.setFixedSize(120, 120)
            
        self.lbl_pic.setAlignment(Qt.AlignCenter)
        left_layout.addWidget(self.lbl_pic, alignment=Qt.AlignCenter) # Center the widget in layout

        # Name & Title
        self.lbl_name = QLabel("Dr. Salman")
        self.lbl_name.setAlignment(Qt.AlignCenter)
        self.lbl_name.setFont(QFont("Arial", 18, QFont.Bold))
        self.lbl_name.setStyleSheet("color: #0B3C5D; border: none; margin-top: 10px;")
        
        self.lbl_title = QLabel("Associate Professor")
        self.lbl_title.setAlignment(Qt.AlignCenter)
        self.lbl_title.setFont(QFont("Arial", 12))
        self.lbl_title.setStyleSheet("color: gray; border: none;")

        self.lbl_dept = QLabel("Department of Computer Engineering")
        self.lbl_dept.setAlignment(Qt.AlignCenter)
        self.lbl_dept.setWordWrap(True)
        self.lbl_dept.setFont(QFont("Arial", 12, QFont.Bold))
        self.lbl_dept.setStyleSheet("color: #196297; border: none; margin-top: 5px;")

        left_layout.addWidget(self.lbl_name)
        left_layout.addWidget(self.lbl_title)
        left_layout.addWidget(self.lbl_dept)
        left_layout.addStretch() #stretch up 

        content_layout.addWidget(self.left_panel)

        #can edit
        self.right_panel = QFrame()
        self.right_panel.setStyleSheet("background-color: white; border-radius: 10px; border: 1px solid #dcdcdc;")
        
        right_layout = QVBoxLayout(self.right_panel)
        right_layout.setContentsMargins(40, 40, 40, 40)

        # Form Layout for Inputs
        form_layout = QFormLayout()
        form_layout.setSpacing(20)
        lbl_style = "font-size: 14px; font-weight: bold; color: #555;"
        input_style = "padding: 8px; border: 1px solid #ccc; border-radius: 4px; font-size: 14px;"

        #1st official email (read only)
        lbl_email = QLabel("Official Email:")
        lbl_email.setStyleSheet(lbl_style)
        self.txt_email = QLineEdit("salman@uni.edu.tr")
        self.txt_email.setReadOnly(True) 
        self.txt_email.setStyleSheet("padding: 8px; border: 1px solid #eee; background-color: #f9f9f9; color: gray; border-radius: 4px;")
        form_layout.addRow(lbl_email, self.txt_email)

        #2nd phone ext
        lbl_phone = QLabel("Phone Extension:")
        lbl_phone.setStyleSheet(lbl_style)
        self.txt_phone = QLineEdit("x4092")
        self.txt_phone.setPlaceholderText("e.g. 4092")
        self.txt_phone.setStyleSheet(input_style)
        form_layout.addRow(lbl_phone, self.txt_phone)

        #3rd office location
        lbl_office = QLabel("Office Location:")
        lbl_office.setStyleSheet(lbl_style)
        self.txt_office = QLineEdit("Building A, Room 301")
        self.txt_office.setStyleSheet(input_style)
        form_layout.addRow(lbl_office, self.txt_office)

        #4th office hours
        lbl_hours = QLabel("Office Hours:")
        lbl_hours.setStyleSheet(lbl_style)
        self.txt_hours = QTextEdit()
        self.txt_hours.setPlaceholderText("e.g. Mon 10:00-12:00, Wed 14:00-16:00")
        self.txt_hours.setFixedHeight(100) 

        
        self.txt_hours.setText("Monday: 13:00 - 15:00\nWednesday: 10:00 - 12:00")
        self.txt_hours.setStyleSheet("padding: 8px; border: 1px solid #ccc; border-radius: 4px; font-size: 14px;")
        form_layout.addRow(lbl_hours, self.txt_hours)

        right_layout.addLayout(form_layout)
        right_layout.addStretch()

        #save
        self.btn_save = QPushButton("Update Profile")
        self.btn_save.setCursor(Qt.PointingHandCursor)
        self.btn_save.setStyleSheet("""
            QPushButton {
                background-color: #0B3C5D; 
                color: white; 
                font-size: 16px; 
                font-weight: bold;
                padding: 12px; 
                border-radius: 5px;
            }
            QPushButton:hover { background-color: #196297; }
        """)
        
        right_layout.addWidget(self.btn_save)

        content_layout.addWidget(self.right_panel)

        # Add content layout to main
        self.main_layout.addLayout(content_layout)