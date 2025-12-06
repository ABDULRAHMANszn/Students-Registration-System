from PyQt5.QtWidgets import QDialog , QLabel , QLineEdit , QPushButton

class EditStaff(QDialog):
    def __init__(self , IdValue , NameValue,EmailValue,DeptValue,UseridValue,PasswordValue,OfficeValue):
        super().__init__()

        self.setWindowTitle("Edit Staff")
        self.setGeometry(450, 250, 400, 600)

        self.Idlbl = QLabel("Instructor Id" , self)
        self.Idlbl.setGeometry(20 , 20 , 200 , 30)

        self.Idtxt = QLineEdit(self)
        self.Idtxt.setGeometry(20,50,350,30)

        self.Namelbl = QLabel("Instructor Name" , self)
        self.Namelbl.setGeometry(20 , 90 , 200 , 30)

        self.Nametxt = QLineEdit(self)
        self.Nametxt.setGeometry(20,120,350,30)

        self.Passwordlbl = QLabel("Instructor Email" , self)
        self.Passwordlbl.setGeometry(20 , 160 , 200 , 30)

        self.Passwordtxt = QLineEdit(self)
        self.Passwordtxt.setGeometry(20,190,350,30)

        self.Passwordlbl = QLabel("Department Id" , self)
        self.Passwordlbl.setGeometry(20 , 230 , 200 , 30)

        self.Passwordtxt = QLineEdit(self)
        self.Passwordtxt.setGeometry(20,260,350,30)

        self.Officelbl = QLabel("User Id" , self)
        self.Officelbl.setGeometry(20 , 300 , 200 , 30)

        self.Officetxt = QLineEdit(self)
        self.Officetxt.setGeometry(20,330,350,30)

        self.Salarylbl = QLabel("Password" , self)
        self.Salarylbl.setGeometry(20 , 370 , 200 , 30)

        self.Salarytxt = QLineEdit(self)
        self.Salarytxt.setGeometry(20,400,350,30)

        self.Deptlbl = QLabel("Office Number" , self)
        self.Deptlbl.setGeometry(20 , 440 , 200 , 30)

        self.Depttxt = QLineEdit(self)
        self.Depttxt.setGeometry(20,470,350,30)


        self.Savebtn = QPushButton("Edit", self)
        self.Savebtn.setGeometry(120,530,150,40)
        self.Savebtn.setStyleSheet("background-color:#0B3C5D; color:white; font-size:18px;")

        