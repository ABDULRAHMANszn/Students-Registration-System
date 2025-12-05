import sys
from PyQt5.QtWidgets import (QWidget, QApplication, QVBoxLayout, QLabel, QLineEdit, 
                             QTableView, QPushButton, QFormLayout, QFrame, QMessageBox)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
from PyQt5.QtSql import QSqlDatabase, QSqlTableModel,QSqlQuery

class Course(QWidget):
    def __init__(self):
        super().__init__()

        db = QSqlDatabase.addDatabase("QODBC")

        connection_string = (
            "Driver={ODBC Driver 17 for SQL Server};"
            "Server=13.48.138.23,1433;"
            "Database=STUDENT_Managment;"
            "Uid=abood;"
            "Pwd=Fsmvu1453!;"
            "Encrypt=no;"
            "TrustServerCertificate=yes;"
        )

        db.setDatabaseName(connection_string)

        if not db.open():
            print("Failed to connect:", db.lastError().text())
        else:
            print("Connected Successfully!")

        



        self.model = QSqlTableModel()
        self.model.setTable("Courses")  
        self.model.setEditStrategy(QSqlTableModel.OnFieldChange)
        self.model.select()

        self.view = QTableView()
        self.view.setModel(self.model)
        self.view.setShowGrid(True)   # إظهار الخطوط بين الخلايا
        self.view.setGridStyle(Qt.DashLine)  # خط متصل
        self.view.clicked.connect(self.on_cell_clicked)
        self.view.resizeColumnsToContents()
        self.view.setSortingEnabled(True)
        self.view.horizontalHeader().setStretchLastSection(True)


        self.model2 = QSqlTableModel()
        self.model2.setTable("Selected_Course")  
        self.model2.setEditStrategy(QSqlTableModel.OnFieldChange)
        self.model2.select()

        self.view2 = QTableView()
        self.view2.setModel(self.model2)
        self.view2.setShowGrid(True)   # إظهار الخطوط بين الخلايا
        self.view2.setGridStyle(Qt.DashLine)  # خط متصل
        self.view2.clicked.connect(self.on_cell_clicked)
        self.view2.resizeColumnsToContents()
        self.view2.setSortingEnabled(True)
        self.view2.horizontalHeader().setStretchLastSection(True)
        self.setup_ui()
    def on_cell_clicked(self, index):
      row = self.model2.rowCount()

      self.row = index.row()
      self.model2.insertRow(row)
      
      for col in range(self.model.columnCount()):
        data = self.model.data(self.model.index(self.row, col))
        self.model2.setData(self.model2.index(self.row, col), data)
      if self.model2.submitAll():
                QMessageBox.information(self, "Success", "Course registered successfully!")
                self.clear_form()
                self.refresh_table()
      else:
                QMessageBox.critical(self, "Error", "Failed to register course: " + self.model.lastError().text())

    def setup_ui(self):
        self.setStyleSheet("background-color: #ffffff;")
        
        self.main_layout = QVBoxLayout()
        self.main_layout.setContentsMargins(50, 50, 50, 50)
        self.main_layout.setSpacing(20)
        
        self.lbl_title = QLabel("Course Registration")
        self.lbl_title.setStyleSheet("color: #0B3C5D; font-size: 30px; font-weight: bold;")
        self.lbl_title.setAlignment(Qt.AlignLeft)
        self.main_layout.addWidget(self.lbl_title)
        
        self.line = QFrame()
        self.line.setFrameShape(QFrame.HLine)
        self.line.setFrameShadow(QFrame.Sunken)
        self.line.setStyleSheet("background-color: #dcdde1;")
        self.main_layout.addWidget(self.line)

        self.form_layout = QFormLayout()
        self.form_layout.setSpacing(15)

        
        self.lbl_name = QLabel("Course Name:")
        self.lbl_name.setStyleSheet("font-size: 16px; color: #555;")
        self.txt_name = QLineEdit()  # كان ناقصًا في الكود الأصلي
        self.txt_name.setPlaceholderText("e.g. Mathematics")
        self.txt_name.setStyleSheet(self.input_style())
        self.form_layout.addRow(self.lbl_name, self.txt_name)

        self.lbl_code = QLabel("Course Code:")
        self.lbl_code.setStyleSheet("font-size: 16px; color: #555;")
        self.txt_code = QLineEdit()
        self.txt_code.setPlaceholderText("e.g. MATH101")
        self.txt_code.setStyleSheet(self.input_style())
        self.form_layout.addRow(self.lbl_code, self.txt_code)

        self.lbl_credits = QLabel("Credit Hours:")
        self.lbl_credits.setStyleSheet("font-size: 16px; color: #555;")
        
        self.form_layout.addRow(self.lbl_credits, self.view2)

        self.main_layout.addLayout(self.form_layout)

        self.main_layout.addWidget(QLabel("Existing Courses:"))
        self.main_layout.addWidget(self.view)

        self.btn_submit = QPushButton("Register Course")
        self.btn_submit.setCursor(Qt.PointingHandCursor)
        self.btn_submit.setStyleSheet("""
            QPushButton {
                background-color: #0B3C5D;
                color: white;
                font-size: 18px;
                font-weight: bold;
                padding: 12px;
                border-radius: 5px;
                margin-top: 20px;
            }
            QPushButton:hover {
                background-color: #1e5a85;
            }
        """)
        self.btn_submit.clicked.connect(self.register_action)
        self.main_layout.addWidget(self.btn_submit)

        self.btn_refresh = QPushButton("Refresh Table")
        self.btn_refresh.setCursor(Qt.PointingHandCursor)
        self.btn_refresh.setStyleSheet("""
            QPushButton {
                background-color: #2E8B57;
                color: white;
                font-size: 16px;
                font-weight: bold;
                padding: 10px;
                border-radius: 5px;
                margin-top: 10px;
            }
            QPushButton:hover {
                background-color: #3CB371;
            }
        """)
        self.btn_refresh.clicked.connect(self.refresh_table)
        self.main_layout.addWidget(self.btn_refresh)

        self.setLayout(self.main_layout)

    def input_style(self):
        return """
            QLineEdit {
                border: 2px solid #dcdde1;
                border-radius: 5px;
                padding: 8px;
                font-size: 16px;
                background-color: #fcfcfc;
            }
            QLineEdit:focus {
                border: 2px solid #0B3C5D;
            }
        """

    def register_action(self):
        # التحقق من الحقول المطلوبة
        if not self.txt_name.text() or not self.txt_code.text() :
            QMessageBox.warning(self, "Warning", "Please fill all fields")
            return

        try:
            # إضافة سجل جديد
            row = self.model.rowCount()
            self.model.insertRow(row)
            self.model.setData(self.model.index(row, 1), self.txt_name.text())  # العمود 1 للاسم
            self.model.setData(self.model.index(row, 0), self.txt_code.text())  # العمود 2 للكود
            # self.model.setData(self.model.index(row, 3), self.txt_credits.text())  # العمود 3 للساعات
            
            # حفظ التغييرات
            if self.model.submitAll():
                QMessageBox.information(self, "Success", "Course registered successfully!")
                self.clear_form()
                self.refresh_table()
            else:
                QMessageBox.critical(self, "Error", "Failed to register course: " + self.model.lastError().text())
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"An error occurred: {str(e)}")

    def clear_form(self):
        self.txt_name.clear()
        self.txt_code.clear()

    def refresh_table(self):
        self.model.select()
        self.view.resizeColumnsToContents()
        self.model2.select()
        self.view2.resizeColumnsToContents()

# اختبار الواجهة
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Course()
    window.setWindowTitle("Course Management System")
    window.resize(900, 700)
    window.show()
    sys.exit(app.exec_())