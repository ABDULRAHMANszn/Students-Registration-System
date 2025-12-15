import sys
import os
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent))
from deb_con import DatabaseConnect

from PyQt5.QtWidgets import (QWidget, QApplication, QVBoxLayout, QLabel, QLineEdit, 
                             QTableView, QPushButton, QFormLayout, QFrame, QMessageBox, QHBoxLayout, QHeaderView, QComboBox)
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import Qt
from PyQt5.QtSql import QSqlDatabase, QSqlTableModel, QSqlQuery
from PyQt5.QtWidgets import QDateEdit
from PyQt5.QtCore import QDate



class ManagePay(QWidget):
    def __init__(self, dp):
        super().__init__()
        self.dp = dp
        self.SelectedRow = -1 
        
        self.model = QSqlTableModel(None, QSqlDatabase.database("main_connection"))
        self.model.setTable("PAYMENTS")  
        self.model.setEditStrategy(QSqlTableModel.OnFieldChange)
        self.model.select()
        

        self.view = QTableView()
        self.view.setModel(self.model) 
        self.view.setShowGrid(True)  
        self.view.setGridStyle(Qt.DashLine) 
        self.view.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.view.setSortingEnabled(True)
        self.view.horizontalHeader().setStretchLastSection(True)
        self.view.clicked.connect(self.select_row)
        self.view.doubleClicked.connect(self.delete_row)
        

        self.setup_ui()

    def setup_ui(self):
        
        self.main_layout = QVBoxLayout()
        self.main_layout.setContentsMargins(50, 10, 50, 10)
        self.main_layout.setSpacing(20)
        
        self.lbl_title = QLabel("Manage PAYMENTS")
        self.lbl_title.setStyleSheet("color: #0B3C5D; font-size: 30px; font-weight: bold;")
        self.lbl_title.setAlignment(Qt.AlignLeft)
        self.main_layout.addWidget(self.lbl_title)
        
        self.line = QFrame()
        self.line.setFrameShape(QFrame.HLine)
        self.line.setFrameShadow(QFrame.Sunken)
        self.line.setStyleSheet("background-color: #dcdde1;")
        self.main_layout.addWidget(self.line)

        self.cards_layout = QHBoxLayout()
        self.cards_layout.setContentsMargins(30, 10, 30, 10)
        self.cards_layout.setSpacing(30)

        self.form_layout = QFormLayout()
        self.form_layout.setSpacing(15)

        self.form_layout2 = QFormLayout()
        self.form_layout2.setSpacing(15)
        
        self.lbl_info = QLabel()
        self.lbl_info.setPixmap(QIcon("assets/note.png").pixmap(24, 24))
        self.lbl_info.setToolTip("Double-click on any row to delete it")
        self.lbl_info.setStyleSheet("font-size: 20px; color: #0B3C5D;")
        
        self.lbl_sta = QLabel("Status:")
        self.lbl_sta.setStyleSheet("font-size: 16px; color: #555;")
        self.combo_sta = QComboBox()
        self.combo_sta.addItems(["Paid" , "Unpaid"])
        self.combo_sta.setStyleSheet(self.input_style())

        self.lbl_sem = QLabel("Sem_Id:")
        self.lbl_sem.setStyleSheet("font-size: 16px; color: #555;")
        self.combo_sem = QComboBox()
        self.combo_sem.setStyleSheet(self.input_style())
        sql = "SELECT Sem_Id, Year,Term FROM SEMESTERS "
        query = self.dp._exec(sql)

        while query.next():
            id = query.value(0)
            year = query.value(1)
            term = query.value(2)
            self.combo_sem.addItem(f"{year} {term}", id)

        self.form_layout.addRow(self.lbl_sta, self.combo_sta)
        self.form_layout2.addRow(self.lbl_sem, self.combo_sem)
        
        self.lbl_stu = QLabel("Student_Id:")
        self.lbl_stu.setStyleSheet("font-size: 16px; color: #555;")
        self.combo_stu = QComboBox()
        self.combo_stu.setStyleSheet(self.input_style())
        sql = "SELECT Student_Id, Student_Name FROM STUDENTS "
        query = self.dp._exec(sql)

        while query.next():
            id = query.value(0)
            name = query.value(1)
            self.combo_stu.addItem(name, id)

        self.lbl_date = QLabel("Date:")
        self.lbl_date.setStyleSheet("font-size: 16px; color: #555;")
        self.txt_date = QDateEdit()
        self.txt_date.setCalendarPopup(True)
        self.txt_date.setDisplayFormat("yyyy-MM-dd")
        self.txt_date.setDate(QDate.currentDate())
        
        self.lbl_amou = QLabel("Amount:")
        self.lbl_amou.setStyleSheet("font-size: 16px; color: #555;")
        self.txt_amoun = QLineEdit()
        self.txt_amoun.setStyleSheet(self.input_style())

        
        self.form_layout.addRow(self.lbl_stu, self.combo_stu)
        self.form_layout2.addRow(self.lbl_date, self.txt_date)
        self.form_layout2.addRow(self.lbl_amou, self.txt_amoun)

        self.form_layout.addRow(QLabel("Current Payments:"),self.lbl_info)
        
        
        self.cards_layout.addLayout(self.form_layout)
        self.cards_layout.addLayout(self.form_layout2)

        self.main_layout.addLayout(self.cards_layout)
        
       
        self.main_layout.addWidget(self.view)

        self.btn_submit = QPushButton("Add Payment")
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
        
        
        self.btn_edit = QPushButton("Edit ")
        self.btn_edit.setCursor(Qt.PointingHandCursor)
        self.btn_edit.setStyleSheet("""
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
        self.btn_edit.clicked.connect(self.update)
        self.main_layout.addWidget(self.btn_edit)

      

        self.setLayout(self.main_layout)

    def input_style(self):
        return """
            QLineEdit, QComboBox {
                border: 2px solid #dcdde1;
                border-radius: 5px;
                padding: 8px;
                font-size: 16px;
                background-color: #fcfcfc;
            }
            QLineEdit:focus, QComboBox:focus {
                border: 2px solid #0B3C5D;
            }
        """

    def register_action(self):
        if not self.txt_amoun.text() or not  self.combo_sta.currentText():
            QMessageBox.warning(self, "Warning", "Please fill all fields")
            return

        try:
            statu = self.combo_sta.currentText()
            semster = self.combo_sem.currentData()
            student = self.combo_stu.currentData()
            amount = self.txt_amoun.text()
            date = self.txt_date.date().toString("yyyy-MM-dd")

            
            # Insert new classroom
            sql = f"""
            INSERT INTO PAYMENTS (Status, Sem_Id, Student_Id, Date,Amount)
            VALUES ('{statu}', '{semster}', '{student}', '{date}', '{amount}')
            """

            self.dp._exec(sql)
            self.model.select()  # Refresh table
            QMessageBox.information(self, "Success", " Payment registered successfully!")
            self.clear_form()

        except Exception as e:
            QMessageBox.critical(self, "Error", f"An error occurred: {str(e)}")

    def delete_row(self, index):
        self.SelectedRow = index.row()
        record_id = self.model.index(self.SelectedRow, 0).data()

        confirm = QMessageBox.question(
            self,
            "Delete Payment",
            f"Are you sure you want to delete Payment ID: {record_id}?",
            QMessageBox.Yes | QMessageBox.No
        )

        if confirm == QMessageBox.Yes:
            query = QSqlQuery()
            ok = query.exec_(f"DELETE FROM PAYMENTS WHERE Payment_Id = {record_id}")

            if not ok:
                QMessageBox.warning(
                    self,
                    "Delete Error",
                    "Cannot delete this payment.\nIt may be linked to a student or semester."
                )
            else:
                QMessageBox.information(
                    self,
                    "Success",
                    "Payment deleted successfully."
                )
                self.model.select()
                self.clear_form()
                self.SelectedRow = -1


    def clear_form(self):
        
        self.txt_amoun.clear()
        self.combo_sta.setCurrentIndex(0)
        self.combo_sem.setCurrentIndex(0)
        self.combo_stu.setCurrentIndex(0)
    def select_row(self, index):
        self.SelectedRow = index.row()
        if self.SelectedRow == -1:
            return 
        
        self.id = self.model.index(self.SelectedRow, 0).data()
        sql = f"SELECT Status,Sem_Id,Student_Id , Date , Amount  FROM PAYMENTS WHERE Payment_Id = {self.id}"
        query = self.dp._exec(sql)
        
        if query.next():
            self.combo_sta.setCurrentText(query.value(0))

            idx = self.combo_sem.findData(query.value(1))
            if idx >= 0:
                self.combo_sem.setCurrentIndex(idx)

            idx = self.combo_stu.findData(query.value(2))
            if idx >= 0:
                self.combo_stu.setCurrentIndex(idx)

            # self.txt_date.setDate(query.value(3))
            self.txt_amoun.setText(str(query.value(4)))

            
        



    def update(self):
        if self.SelectedRow == -1:
            QMessageBox.warning(self, "Error", "No row selected! Please select a row from the table first.")
            return
        
        statu = self.combo_sta.currentText()
        semster = self.combo_sem.currentData()
        student = self.combo_stu.currentData()
        date = self.txt_date.date().toString("yyyy-MM-dd")
        amount = self.txt_amoun.text()

        
    
        

        sql = f"""
            UPDATE PAYMENTS
            SET Status = '{statu}', 
                Sem_Id = '{semster}', 
                Student_Id = '{student}', 
                Date = '{date}'   ,
                Amount= '{amount}'   
            WHERE Payment_Id = {self.id}
            """

        self.dp._exec(sql)
    
        self.model.select()  
        QMessageBox.information(self, "Success", "updated successfully!")
            
        self.clear_form()
        self.SelectedRow = -1    

  


