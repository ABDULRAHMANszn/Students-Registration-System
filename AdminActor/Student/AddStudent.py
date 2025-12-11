from PyQt5.QtWidgets import QDialog, QLabel, QLineEdit, QPushButton, QMessageBox, QComboBox


class AddStu(QDialog):
    def __init__(self, dp, model):
        super().__init__()
        self.dp = dp
        self.model = model 

        self.setWindowTitle("Add STUDENTS")
        self.setGeometry(450, 250, 400, 650)

        self.Namelbl = QLabel("Student Name", self)
        self.Namelbl.setGeometry(20, 20, 200, 30)
        self.Nametxt = QLineEdit(self)
        self.Nametxt.setGeometry(20, 55, 350, 30)
        
        self.Emaillbl = QLabel("Student Email", self)
        self.Emaillbl.setGeometry(20, 100, 200, 30)
        self.Emailtxt = QLineEdit(self)
        self.Emailtxt.setGeometry(20, 135, 350, 30)
        
        self.GPAlbl = QLabel("GPA", self)
        self.GPAlbl.setGeometry(20, 180, 200, 30)
        self.GPAtxt = QLineEdit(self)
        self.GPAtxt.setGeometry(20, 215, 350, 30)
        
        # User_Id
        self.Userlbl = QLabel("User_Id", self)
        self.Userlbl.setGeometry(20, 260, 200, 30)
        self.Usercombo = QComboBox(self)
        self.Usercombo.setGeometry(20, 295, 350, 30)
        
        sql = "SELECT User_Id, Username FROM USERS WHERE Role = 'Student'"
        query = self.dp._exec(sql)

        while query.next():
            uid = query.value(0)
            uname = query.value(1)
            self.Usercombo.addItem(uname, uid)
        
        # Major_Id
        self.Majorlbl = QLabel("Major_Id", self)
        self.Majorlbl.setGeometry(20, 340, 200, 30)
        self.Majorcombo = QComboBox(self)
        self.Majorcombo.setGeometry(20, 375, 350, 30)
        
        sql = "SELECT Major_Id, Major_Name FROM MAJORS"
        query = self.dp._exec(sql)

        while query.next():
            mid = query.value(0)
            mname = query.value(1)
            self.Majorcombo.addItem(mname, mid)
        
        # Advisor_Id
        self.Advisorlbl = QLabel("Advisor_Id", self)
        self.Advisorlbl.setGeometry(20, 420, 200, 30)
        self.Advisorcombo = QComboBox(self)
        self.Advisorcombo.setGeometry(20, 455, 350, 30)
        
        sql = "SELECT Instructor_Id, Instructor_Name FROM INSTRUCTORS "
        query = self.dp._exec(sql)

        while query.next():
            sid = query.value(0)
            sname = query.value(1)
            self.Advisorcombo.addItem(sname, sid)

        
        self.Savebtn = QPushButton("Add", self)
        self.Savebtn.setGeometry(120, 550, 150, 40)
        self.Savebtn.setStyleSheet("background-color:#0B3C5D; color:white; font-size:18px;")
        self.Savebtn.clicked.connect(self.register_action)

    def register_action(self):
        if not self.Nametxt.text() or not self.Emailtxt.text() or not self.GPAtxt.text():
            QMessageBox.warning(self, "Warning", "Please fill all fields")
            return

        try:
            name = self.Nametxt.text()
            email = self.Emailtxt.text()
            gpa = self.GPAtxt.text()
            user_id = self.Usercombo.currentData()
            major_id = self.Majorcombo.currentData()
            advisor_id = self.Advisorcombo.currentData()

            sql = f"""
            INSERT INTO STUDENTS (Student_Name, Student_Email, GPA, User_Id, Major_Id, Advisor_Id)
            VALUES ('{name}', '{email}', '{gpa}', '{user_id}', '{major_id}', '{advisor_id}')
            """

            self.dp._exec(sql)
            self.model.select() 

            QMessageBox.information(self, "Success", "New Student registered successfully!")
            self.close()

        except Exception as e:
            QMessageBox.critical(self, "Error", f"An error occurred: {str(e)}")