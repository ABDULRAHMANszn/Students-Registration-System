from PyQt5.QtWidgets import QDialog , QLabel , QLineEdit , QPushButton

class EditStudents(QDialog):
    def __init__(self , IdValue , NameValue,EmailValue , MajorValue,UseridValuve,PasswordValur,AdvisoridValue):
        super().__init__()

        self.setWindowTitle("Edit Student")
        self.setGeometry(450, 250, 400, 600)

        self.Idlbl = QLabel("Student Id" , self)
        self.Idlbl.setGeometry(20 , 20 , 200 , 30)

        self.Idtxt = QLineEdit(self)
        self.Idtxt.setGeometry(20,50,350,30)

        self.Namelbl = QLabel("Student Name" , self)
        self.Namelbl.setGeometry(20 , 90 , 200 , 30)

        self.Nametxt = QLineEdit(self)
        self.Nametxt.setGeometry(20,120,350,30)

        self.Emailtlbl = QLabel("Student Email" , self)
        self.Emaillbl.setGeometry(20 , 160 , 200 , 30)

        self.Emailtxt = QLineEdit(self)
        self.Emailtxt.setGeometry(20,190,350,30)

        self.Majorlbl = QLabel("Major Id" , self)
        self.Majorlbl.setGeometry(20 , 230 , 200 , 30)

        self.Majortxt = QLineEdit(self)
        self.Majortxt.setGeometry(20,260,350,30)

        self.Userlbl = QLabel("User Id" , self)
        self.Userlbl.setGeometry(20 , 300 , 200 , 30)

        self.Usertxt = QLineEdit(self)
        self.Usertxt.setGeometry(20,330,350,30)

        self.Passlbl = QLabel("Password" , self)
        self.Passlbl.setGeometry(20 , 370 , 200 , 30)

        self.Passtxt = QLineEdit(self)
        self.Passtxt.setGeometry(20,400,350,30)

        self.Inslbl = QLabel("Instructor Id" , self)
        self.Inslbl.setGeometry(20 , 440 , 200 , 30)

        self.Instxt = QLineEdit(self)
        self.Instxt.setGeometry(20,470,350,30)

        self.Savebtn = QPushButton("Edit", self)
        self.Savebtn.setGeometry(120,530,150,40)
        self.Savebtn.setStyleSheet("background-color:#0B3C5D; color:white; font-size:18px;")

        