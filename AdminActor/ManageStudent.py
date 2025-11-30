from PyQt5.QtWidgets import QWidget, QLabel, QPushButton, QTableWidget, QTableWidgetItem, QHeaderView
from PyQt5.QtGui import QFont
from AddStudent import AddStudents

class ManageStudents(QWidget):
    def __init__(self):
        super().__init__()

        self.title = QLabel("Manage Students" , self)  
        self.title.setFont(QFont("Arial",24,QFont.Bold))
        self.title.setStyleSheet("color :#0B3C5D;")
        self.title.setGeometry(40, 20, 400, 50)

        self.table = QTableWidget(self)
        self.table.setGeometry(40, 100, 820, 450)
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["Id","Name","Email"])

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

        self.DelBtn = QPushButton("Delete",self)
        self.DelBtn.setGeometry(550,600,120,40)
        self.DelBtn.setStyleSheet(button_style)

    def OpenAdd(self):
        form = AddStudents()
        form.exec_()    

        


