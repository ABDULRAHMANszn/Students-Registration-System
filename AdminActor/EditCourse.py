from PyQt5.QtWidgets import QDialog , QLabel , QLineEdit , QPushButton

class EditCourses(QDialog):
    def __init__(self , IdValue , NameValue, HourValue):
        super().__init__()

        self.setWindowTitle("Edit Course")
        self.setGeometry(500,300,350,300)

        self.Idlbl = QLabel("Course Id" , self)
        self.Idlbl.setGeometry(20 , 20 , 150 , 30)

        self.Idtxt = QLineEdit(self)
        self.Idtxt.setGeometry(20,50,300,30)
        self.Idtxt.setText(IdValue)

        self.Namelbl = QLabel("Course Name" , self)
        self.Namelbl.setGeometry(20 , 90 , 150 , 30)

        self.Nametxt = QLineEdit(self)
        self.Nametxt.setGeometry(20,120,300,30)
        self.Nametxt.setText(NameValue)

        self.Emaillbl = QLabel("Course Hours" , self)
        self.Emaillbl.setGeometry(20 , 160 , 150 , 30)

        self.Hourstxt = QLineEdit(self)
        self.Hourstxt.setGeometry(20,190,300,30)
        self.Hourstxt.setTText(HourValue)

        self.Savebtn = QPushButton("Edit", self)
        self.Savebtn.setGeometry(100,240,150,35)
        self.Savebtn.setStyleSheet("background-color:#0B3C5D; color:white; font-size:18px;")

        