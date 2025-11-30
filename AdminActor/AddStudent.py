from PyQt5.QtWidgets import QDialog , QLabel , QLineEdit , QPushButton

class AddStudents(QDialog):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Add Student")
        self.setGeometry(500,300,350,300)

        self.Idlbl = QLabel("Student Id" , self)
        self.Idlbl.setGeometry(20 , 20 , 150 , 30)

        self.Idtxt = QLineEdit(self)
        self.Idtxt.setGeometry(20,50,300,30)

        self.Namelbl = QLabel("Student Name" , self)
        self.Namelbl.setGeometry(20 , 90 , 150 , 30)

        self.Nametxt = QLineEdit(self)
        self.Nametxt.setGeometry(20,120,300,30)

        self.Emaillbl = QLabel("Student Email" , self)
        self.Emaillbl.setGeometry(20 , 160 , 150 , 30)

        self.Emailtxt = QLineEdit(self)
        self.Emailtxt.setGeometry(20,190,300,30)

        self.Savebtn = QPushButton("Save", self)
        self.Savebtn.setGeometry(100,240,150,35)
        self.Savebtn.setStyleSheet("background-color:#0B3C5D; color:white; font-size:18px;")

        