from PyQt5.QtWidgets import QDialog , QLabel , QLineEdit , QPushButton

class EditStudents(QDialog):
    def __init__(self , IdValue , NameValue,EmailValue):
        super().__init__()

        self.setWindowTitle("Edit Student")
        self.setGeometry(500,300,350,300)

        self.Idlbl = QLabel("Student Id" , self)
        self.Idlbl.setGeometry(20 , 20 , 150 , 30)

        self.Idtxt = QLineEdit(self)
        self.Idtxt.setGeometry(20,50,300,30)
        self.Idtxt.setText(IdValue)

        self.Emaillbl = QLabel("Student Email" , self)
        self.Emaillbl.setGeometry(20 , 90 , 150 , 30)

        self.Emailtxt = QLineEdit(self)
        self.Emailtxt.setGeometry(20,120,300,30)
        self.Emailtxt.setText(NameValue)

        self.Passwordlbl = QLabel("Student Password" , self)
        self.Passwordlbl.setGeometry(20 , 160 , 150 , 30)

        self.Passwordtxt = QLineEdit(self)
        self.Passwordtxt.setGeometry(20,190,300,30)
        self.Passwordtxt.setTText(EmailValue)

        self.Savebtn = QPushButton("Edit", self)
        self.Savebtn.setGeometry(100,240,150,35)
        self.Savebtn.setStyleSheet("background-color:#0B3C5D; color:white; font-size:18px;")

        