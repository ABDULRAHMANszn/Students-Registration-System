from PyQt5.QtWidgets import QDialog , QLabel , QLineEdit , QPushButton,QMessageBox

class AddStaff(QDialog):
    def __init__(self,dp,model):
        super().__init__()
        self.dp=dp
        self.model = model

        self.setWindowTitle("Add Instructor")
        self.setGeometry(450, 250, 400, 600)

        self.Namelbl = QLabel("Instructor Name" , self)
        self.Namelbl.setGeometry(20 , 90 , 200 , 30)

        self.Nametxt = QLineEdit(self)
        self.Nametxt.setGeometry(20,120,350,30)

        self.Emaillbl = QLabel("Instructor Email" , self)
        self.Emaillbl.setGeometry(20 , 160 , 200 , 30)

        self.Emailtxt = QLineEdit(self)
        self.Emailtxt.setGeometry(20,190,350,30)

        self.Didlbl = QLabel("Department Id" , self)
        self.Didlbl.setGeometry(20 , 230 , 200 , 30)

        self.Didtext = QLineEdit(self)
        self.Didtext.setGeometry(20,260,350,30)

        self.Uidlbl = QLabel("User Id" , self)
        self.Uidlbl.setGeometry(20 , 300 , 200 , 30)

        self.Uidtxt = QLineEdit(self)
        self.Uidtxt.setGeometry(20,330,350,30)

      


        self.Savebtn = QPushButton("Add", self)
        self.Savebtn.setGeometry(120,530,150,40)
        self.Savebtn.setStyleSheet("background-color:#0B3C5D; color:white; font-size:18px;")
        self.Savebtn.clicked.connect(self.register_action)

    def register_action(self):
        

        if  not self.Nametxt.text()or not self.Emailtxt.text()or not self.Didtext.text()or not self.Uidtxt.text() :
            QMessageBox.warning(self, "Warning", "Please fill all fields")
            return

        try:
              name = self.Nametxt.text()
              email = self.Emailtxt.text()
              did = self.Didtext.text()
              uid = self.Uidtxt.text()

              sql = f"""
              INSERT INTO INSTRUCTORS (Instructor_Name, Instructor_Email, Department_Id,User_Id)
              VALUES ('{name}', '{email}', '{did}','{uid}')
              """

              self.dp._exec(sql)

              self.model.select() 

              QMessageBox.information(self, "Success", "New Instructor registered successfully!")
              self.close()

        except Exception as e:
              QMessageBox.critical(self, "Error", f"An error occurred: {str(e)}")

    