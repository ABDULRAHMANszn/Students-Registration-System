from PyQt5.QtWidgets import QDialog , QLabel , QLineEdit , QPushButton,QMessageBox

class EditCourses(QDialog):
    def __init__(self ,dp,model,row):
        super().__init__()
        self.dp=dp
        self.model = model 
        self.row=row
        self.id = self.model.index(self.row, 0).data()
        print("Selected ID =", self.id)



        self.setWindowTitle("Edit Course")
        self.setGeometry(450, 250, 400, 450)

        
        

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
        self.Savebtn.clicked.connect(self.register_action)
        self.load_course_data()
        
    def load_course_data(self):
      
        sql = f"SELECT Course_Code, Course_Name, Course_Credits FROM COURSES WHERE Course_Id = {self.id}"
        query = self.dp._exec(sql)
        print(query)
        if query.next():
          self.Instxt.setText(query.value(0))
          self.Nametxt.setText(query.value(1))
          self.Cdttxt.setText(str(query.value(2)))
    

    def register_action(self):
      
        code = self.Instxt.text()
        name = self.Nametxt.text()
        credit = self.Cdttxt.text()
        if not code or not name or not credit:
          QMessageBox.warning(self, "Warning", "Please fill all fields")
          return



        
        try:
              

              sql = f"""
              UPDATE COURSES SET Course_Code = '{code}', Course_Name='{name}',Course_Credits= '{credit}' WHERE Course_Id = {self.id}; 
              """

              self.dp._exec(sql)

              self.model.select() 

              QMessageBox.information(self, "Success", "Course editde successfully!")
              self.close()


        except Exception as e:
              QMessageBox.critical(self, "Error", f"An error occurred: {str(e)}")

  