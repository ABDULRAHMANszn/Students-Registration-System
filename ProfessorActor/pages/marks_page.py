from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QHBoxLayout, QComboBox, 
    QTableWidget, QPushButton, QHeaderView, QTableWidgetItem,
    QLineEdit, QMessageBox
)
from PyQt5.QtGui import QFont, QColor
from PyQt5.QtCore import Qt
from PyQt5.QtSql import QSqlQuery, QSqlDatabase

class MarksPage(QWidget):
    def __init__(self, prof_id):
        super().__init__()
        self.prof_id = prof_id
        self.current_section_id = None
        
        layout = QVBoxLayout(self)

        title = QLabel("Student Marks Management")
        title.setFont(QFont("Arial", 22, QFont.Bold))
        title.setStyleSheet("color: #196297;")
        layout.addWidget(title)

        subtitle = QLabel("Select a course section to view and manage student grades")
        subtitle.setFont(QFont("Arial", 12))
        subtitle.setStyleSheet("color: gray; margin-bottom: 10px;")
        layout.addWidget(subtitle)

        # Course Selector
        selector_layout = QHBoxLayout()
        lbl_select = QLabel("Select Course Section:")
        lbl_select.setFont(QFont("Arial", 12, QFont.Bold))
        
        self.course_combo = QComboBox()
        self.course_combo.setFixedSize(400, 35)
        self.course_combo.setStyleSheet("""
            QComboBox {
                padding: 5px;
                border: 2px solid #dcdcdc;
                border-radius: 5px;
                font-size: 14px;
            }
        """)
        self.course_combo.currentIndexChanged.connect(self.load_students)

        selector_layout.addWidget(lbl_select)
        selector_layout.addWidget(self.course_combo)
        selector_layout.addStretch()
        
        layout.addLayout(selector_layout)

        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(8)
        self.table.setHorizontalHeaderLabels([
            "Student ID", "Student Name", "Quiz (10%)", "Midterm (30%)", 
            "Final (40%)", "Project (20%)", "Total", "Grade"
        ])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.verticalHeader().setVisible(False)
        self.table.setStyleSheet("""
            QTableWidget {
                background-color: white; 
                font-size: 14px;
                border: 1px solid #dcdcdc;
            }
            QHeaderView::section {
                background-color: #f1f2f6;
                padding: 10px;
                border: none;
                font-weight: bold;
                color: #0B3C5D;
            }
        """)
        
        layout.addWidget(self.table)

        # Save Button
        self.btn_save = QPushButton("💾 Save All Grades")
        self.btn_save.setStyleSheet("""
            QPushButton {
                background-color: #0B3C5D; 
                color: white; 
                font-size: 16px; 
                padding: 12px; 
                border-radius: 5px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #196297; }
        """)
        self.btn_save.clicked.connect(self.save_grades)
        layout.addWidget(self.btn_save)

        # Load courses
        self.load_courses()

    def load_courses(self):
        """Load all sections taught by this professor."""
        db = QSqlDatabase.database("main_connection")
        query = QSqlQuery(db)
        
        query.prepare("""
            SELECT 
                sec.Section_Id,
                c.Course_Code + ' - ' + c.Course_Name + ' (' + sem.Term + ' ' + CAST(sem.Year AS VARCHAR) + ')' AS CourseInfo
            FROM SECTIONS sec
            JOIN COURSES c ON sec.Course_Id = c.Course_Id
            JOIN SEMESTERS sem ON sec.Sem_Id = sem.Sem_Id
            WHERE sec.Instructor_Id = ?
            ORDER BY sem.Year DESC, sem.Term, c.Course_Code
        """)
        query.addBindValue(self.prof_id)
        
        if not query.exec_():
            print("Error loading courses:", query.lastError().text())
            return
        
        self.course_combo.clear()
        self.course_combo.addItem("-- Select a Course Section --", None)
        
        while query.next():
            section_id = query.value(0)
            course_info = query.value(1)
            self.course_combo.addItem(course_info, section_id)

    def load_students(self):
        """Load students enrolled in selected section with their grades."""
        index = self.course_combo.currentIndex()
        if index <= 0:
            self.table.setRowCount(0)
            return
        
        self.current_section_id = self.course_combo.currentData()
        
        db = QSqlDatabase.database("main_connection")
        query = QSqlQuery(db)
        
        query.prepare("""
            SELECT 
                s.Student_Id,
                s.Student_Name,
                sr.Reg_Id,
                -- Get individual assessment grades
                (SELECT Grade FROM ASSESSMENTS WHERE Reg_Id = sr.Reg_Id AND Type = 'Quiz') AS Quiz,
                (SELECT Grade FROM ASSESSMENTS WHERE Reg_Id = sr.Reg_Id AND Type = 'Midterm') AS Midterm,
                (SELECT Grade FROM ASSESSMENTS WHERE Reg_Id = sr.Reg_Id AND Type = 'Final') AS Final,
                (SELECT Grade FROM ASSESSMENTS WHERE Reg_Id = sr.Reg_Id AND Type = 'Project') AS Project,
                g.Final_Total,
                g.Grade_Letter
            FROM STUDENTS_REGISTRATIONS sr
            JOIN STUDENTS s ON sr.Student_Id = s.Student_Id
            LEFT JOIN GRADES g ON sr.Reg_Id = g.Reg_Id
            WHERE sr.Section_Id = ? AND sr.Status = 'Approved'
            ORDER BY s.Student_Name
        """)
        query.addBindValue(self.current_section_id)
        
        if not query.exec_():
            print("Error loading students:", query.lastError().text())
            return
        
        # Clear table
        self.table.setRowCount(0)
        
        # Populate table
        row = 0
        while query.next():
            self.table.insertRow(row)
            
            student_id = query.value(0)
            student_name = query.value(1)
            reg_id = query.value(2)
            quiz = query.value(3) if query.value(3) else ""
            midterm = query.value(4) if query.value(4) else ""
            final = query.value(5) if query.value(5) else ""
            project = query.value(6) if query.value(6) else ""
            total = query.value(7) if query.value(7) else ""
            grade_letter = query.value(8) if query.value(8) else ""
            
            # Student ID (read-only)
            id_item = QTableWidgetItem(str(student_id))
            id_item.setFlags(id_item.flags() & ~Qt.ItemIsEditable)
            id_item.setBackground(QColor("#f9f9f9"))
            self.table.setItem(row, 0, id_item)
            
            # Student Name (read-only)
            name_item = QTableWidgetItem(student_name)
            name_item.setFlags(name_item.flags() & ~Qt.ItemIsEditable)
            name_item.setBackground(QColor("#f9f9f9"))
            name_item.setData(Qt.UserRole, reg_id)  # Store reg_id for saving
            self.table.setItem(row, 1, name_item)
            
            # Editable grade fields
            self.table.setItem(row, 2, QTableWidgetItem(str(quiz)))
            self.table.setItem(row, 3, QTableWidgetItem(str(midterm)))
            self.table.setItem(row, 4, QTableWidgetItem(str(final)))
            self.table.setItem(row, 5, QTableWidgetItem(str(project)))
            
            # Total and Grade (read-only, calculated)
            total_item = QTableWidgetItem(str(total))
            total_item.setFlags(total_item.flags() & ~Qt.ItemIsEditable)
            total_item.setBackground(QColor("#e8f5e9"))
            total_item.setTextAlignment(Qt.AlignCenter)
            self.table.setItem(row, 6, total_item)
            
            grade_item = QTableWidgetItem(grade_letter)
            grade_item.setFlags(grade_item.flags() & ~Qt.ItemIsEditable)
            grade_item.setBackground(QColor("#e3f2fd"))
            grade_item.setFont(QFont("Arial", 12, QFont.Bold))
            grade_item.setTextAlignment(Qt.AlignCenter)
            self.table.setItem(row, 7, grade_item)
            
            row += 1
        
        if row == 0:
            self.table.insertRow(0)
            item = QTableWidgetItem("No students enrolled in this section")
            item.setTextAlignment(Qt.AlignCenter)
            item.setForeground(QColor("gray"))
            self.table.setItem(0, 3, item)
            self.table.setSpan(0, 0, 1, 8)

    def calculate_total_and_grade(self, quiz, midterm, final, project):
      try:
          quiz_val = float(quiz) if quiz else 0.0
          midterm_val = float(midterm) if midterm else 0.0
          final_val = float(final) if final else 0.0
          project_val = float(project) if project else 0.0

          # Weighted total (FSMVU)
          total = (
              quiz_val * 0.10 +
              midterm_val * 0.30 +
              final_val * 0.40 +
              project_val * 0.20
          )

          # Letter grade (FSMVU)
          if total >= 90:
              grade = 'AA'
          elif total >= 85:
              grade = 'BA'
          elif total >= 80:
              grade = 'BB'
          elif total >= 70:
              grade = 'CB'
          elif total >= 60:
              grade = 'CC'
          elif total >= 55:
              grade = 'DC'
          elif total >= 50:
              grade = 'DD'
          elif total >= 40:
              grade = 'FD'
          else:
              grade = 'FF'

          grade_points_map = {
              'AA': 4.00,
              'BA': 3.50,
              'BB': 3.00,
              'CB': 2.50,
              'CC': 2.00,
              'DC': 1.50,
              'DD': 1.00,
              'FD': 0.50,
              'FF': 0.00
          }

          grade_points = grade_points_map[grade]

          return round(total, 2), grade, grade_points

      except Exception as e:
          print("Grade calculation error:", e)
          return None, None, None


    def save_grades(self):
        """Save all grades to database."""
        if not self.current_section_id:
            QMessageBox.warning(self, "No Selection", "Please select a course section first.")
            return
        
        db = QSqlDatabase.database("main_connection")
        success_count = 0
        error_count = 0
        
        for row in range(self.table.rowCount()):
            name_item = self.table.item(row, 1)
            if not name_item:
                continue
            
            reg_id = name_item.data(Qt.UserRole)
            
            # Get grades from table
            quiz = self.table.item(row, 2).text() if self.table.item(row, 2) else ""
            midterm = self.table.item(row, 3).text() if self.table.item(row, 3) else ""
            final = self.table.item(row, 4).text() if self.table.item(row, 4) else ""
            project = self.table.item(row, 5).text() if self.table.item(row, 5) else ""
            
            # Calculate total and grade
            total, grade_letter, grade_points = self.calculate_total_and_grade(quiz, midterm, final, project)
            
            if total is None:
                error_count += 1
                continue
            
            # Save assessments
            for assessment_type, grade_value, weight in [
                ('Quiz', quiz, 10.00),
                ('Midterm', midterm, 30.00),
                ('Final', final, 40.00),
                ('Project', project, 20.00)
            ]:
                if grade_value:
                    query = QSqlQuery(db)
                    # Check if assessment exists
                    query.prepare("""
                        SELECT Assessment_Id FROM ASSESSMENTS 
                        WHERE Reg_Id = ? AND Type = ?
                    """)
                    query.addBindValue(reg_id)
                    query.addBindValue(assessment_type)
                    query.exec_()
                    
                    if query.next():
                        # Update existing
                        update_query = QSqlQuery(db)
                        update_query.prepare("""
                            UPDATE ASSESSMENTS 
                            SET Grade = ?, Weight = ?
                            WHERE Reg_Id = ? AND Type = ?
                        """)
                        update_query.addBindValue(float(grade_value))
                        update_query.addBindValue(weight)
                        update_query.addBindValue(reg_id)
                        update_query.addBindValue(assessment_type)
                        update_query.exec_()
                    else:
                        # Insert new
                        insert_query = QSqlQuery(db)
                        insert_query.prepare("""
                            INSERT INTO ASSESSMENTS (Reg_Id, Type, Weight, Grade)
                            VALUES (?, ?, ?, ?)
                        """)
                        insert_query.addBindValue(reg_id)
                        insert_query.addBindValue(assessment_type)
                        insert_query.addBindValue(weight)
                        insert_query.addBindValue(float(grade_value))
                        insert_query.exec_()
            
            # Save final grade
            grade_query = QSqlQuery(db)
            grade_query.prepare("""
                SELECT Grade_Id FROM GRADES WHERE Reg_Id = ?
            """)
            grade_query.addBindValue(reg_id)
            grade_query.exec_()
            
            if grade_query.next():
                # Update
                update_grade = QSqlQuery(db)
                update_grade.prepare("""
                    UPDATE GRADES 
                    SET Final_Total = ?, Grade_Letter = ?, Grade_Points = ?
                    WHERE Reg_Id = ?
                """)
                update_grade.addBindValue(total)
                update_grade.addBindValue(grade_letter)
                update_grade.addBindValue(grade_points)
                update_grade.addBindValue(reg_id)
                if update_grade.exec_():
                    success_count += 1
            else:
                # Insert
                insert_grade = QSqlQuery(db)
                insert_grade.prepare("""
                    INSERT INTO GRADES (Reg_Id, Final_Total, Grade_Letter, Grade_Points)
                    VALUES (?, ?, ?, ?)
                """)
                insert_grade.addBindValue(reg_id)
                insert_grade.addBindValue(total)
                insert_grade.addBindValue(grade_letter)
                insert_grade.addBindValue(grade_points)
                if insert_grade.exec_():
                    success_count += 1
        
        QMessageBox.information(self, "Success", f"Grades saved successfully!\n{success_count} students updated.")
        self.load_students()  # Refresh