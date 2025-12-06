from PyQt5.QtWidgets import QDialog , QLabel , QLineEdit , QPushButton

class EditCourses(QDialog):
    def __init__(self , IdValue , NameValue, CdtValue,CodeValue):
        super().__init__()

        self.setWindowTitle("Edit Course")
        self.setGeometry(450, 250, 400, 450)

        self.Idlbl = QLabel("Course Id" , self)
        self.Idlbl.setGeometry(20 , 20 , 200 , 30)

        self.Idtxt = QLineEdit(self)
        self.Idtxt.setGeometry(20, 55, 350, 30)

        self.Namelbl = QLabel("Course Name" , self)
        self.Namelbl.setGeometry(20, 100, 200, 30)

        self.Nametxt = QLineEdit(self)
        self.Nametxt.setGeometry(20, 135, 350, 30)

        self.Cdtlbl = QLabel("Credits" , self)
        self.Cdtlbl.setGeometry(20, 180, 200, 30)

        self.Cdttxt = QLineEdit(self)
        self.Cdttxt.setGeometry(20, 215, 350, 30)

        self.Inslbl = QLabel("Course Code" , self)
        self.Inslbl.setGeometry(20, 260, 200, 30)

        self.Instxt = QLineEdit(self)
        self.Instxt.setGeometry(20, 295, 350, 30)

        self.Savebtn = QPushButton("Edit", self)
        self.Savebtn.setGeometry(120, 350, 150, 40)
        self.Savebtn.setStyleSheet("background-color:#0B3C5D; color:white; font-size:18px;")

        