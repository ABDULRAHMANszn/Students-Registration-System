from PyQt5.QtWidgets import QWidget, QLabel, QPushButton, QTableWidget, QTableWidgetItem, QHeaderView , QMessageBox
from PyQt5.QtGui import QFont
from AdminActor.AddStudent import AddStudents
from AdminActor.EditStudent import EditStudents

class ManageStudents(QWidget):
    def __init__(self):
        super().__init__()

        self.title = QLabel("Manage Students" , self)  
        self.title.setFont(QFont("Arial",24,QFont.Bold))
        self.title.setStyleSheet("color :#0B3C5D;")
        self.title.setGeometry(40, 20, 400, 50)

        self.table = QTableWidget(self)
        self.table.setGeometry(40, 100, 820, 450)
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels(["Student Id","Name","Emai","Major Id","User Id","Password","Advisor Id"])

        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)

        button_style = """
                QPushButton {
                    background-color: #0B3C5D;
                    color: white;
                    font-size: 18px;
                    border-radius: 6px;
                    padding: 5px;
                }

                QPushButton:hover {
                     background-color: #0d4f7d;
                }
            """

        self.AddBtn = QPushButton("Add",self)
        self.AddBtn.setGeometry(250,600,120,40)
        self.AddBtn.setStyleSheet(button_style)
        self.AddBtn.clicked.connect(self.OpenAdd)

        self.EditBtn = QPushButton("Edit",self)
        self.EditBtn.setGeometry(400,600,120,40)
        self.EditBtn.setStyleSheet(button_style)
        self.EditBtn.clicked.connect(self.OpenEdit)

        self.DelBtn = QPushButton("Delete",self)
        self.DelBtn.setGeometry(550,600,120,40)
        self.DelBtn.setStyleSheet(button_style)
        self.DelBtn.clicked.connect(self.OpenDel)

    def OpenAdd(self):
        form = AddStudents()
        form.exec_()

    def OpenEdit(self):
        SelectedRow = self.table.currentRow()

        if SelectedRow == -1:
            QMessageBox.warning(self,"Error","No row selected!")
            return 
        IdValue = self.table.item(SelectedRow,0).text()
        NameValue = self.table.item(SelectedRow,1).text()  
        EmailValue = self.table.item(SelectedRow,2).text()
        MajorId = self.table.item(SelectedRow,3).text()
        UseridValue = self.table.item(SelectedRow,4).text()
        PasswrdValue = self.table.item(SelectedRow,5).text()
        AdvisoridValue = self.table.item(SelectedRow,6).text()


        form = EditStudents(IdValue,NameValue,EmailValue,MajorId,UseridValue,PasswrdValue,AdvisoridValue)    
        if form.exec_():
            self.table.setItem(SelectedRow,0,QTableWidget(form.Idtxt.text()))
            self.table.setItem(SelectedRow,1,QTableWidget(form.Nametxt.text()))
            self.table.setItem(SelectedRow,2,QTableWidget(form.Emailtxt.text()))
            self.table.setItem(SelectedRow,3,QTableWidget(form.Majortxt.text()))
            self.table.setItem(SelectedRow,4,QTableWidget(form.Usertxt.text()))
            self.table.setItem(SelectedRow,5,QTableWidget(form.Passtxt.text()))
            self.table.setItem(SelectedRow,6,QTableWidget(form.Instxt.text()))



    def OpenDel(self):
        SelectedRow = self.table.currentRow()

        if SelectedRow == -1:
            QMessageBox.warning(self,"Error","No row selected!")
            return 
        
        confirm = QMessageBox.question(self,"Confirm Delete" , " Are you sure? ", QMessageBox.Yes,QMessageBox.No)
        if confirm == QMessageBox.Yes:
            self.table.removeRow(SelectedRow)

        
               


        


