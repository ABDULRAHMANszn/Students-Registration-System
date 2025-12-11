from PyQt5.QtWidgets import (
    QWidget, QLabel, QFrame, QVBoxLayout, QHBoxLayout,
    QApplication, QTableWidget, QTableWidgetItem
)
from PyQt5.QtGui import QPixmap, QFont
from PyQt5.QtCore import Qt
import sys


class TranscriptGUI(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Transcript")
        self.setGeometry(350, 0, 894, 700)
        self.setFixedSize(894, 700)

        self.build_ui()

    def build_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(8)

       

        header_widget = QWidget()
        header_layout = QHBoxLayout(header_widget)
        header_layout.setContentsMargins(0, 0, 0, 0)
        header_layout.setSpacing(0)

        logo = QLabel()
        pix = QPixmap("assets/image.png").scaled(
            110, 110, Qt.KeepAspectRatio, Qt.SmoothTransformation
        )
        logo.setPixmap(pix)
        

        center_widget = QWidget()
        center_layout = QVBoxLayout(center_widget)
        center_layout.setContentsMargins(0, 0, 0, 0)

        title1 = QLabel("FATİH SULTAN MEHMET VAKIF ÜNİVERSİTESİ")
        title1.setFont(QFont("Arial", 15, QFont.Bold))
        title1.setAlignment(Qt.AlignCenter)

        title2 = QLabel("Database Systems Course Project")
        title2.setFont(QFont("Arial", 12))
        title2.setAlignment(Qt.AlignCenter)

        center_layout.addWidget(title1)
        center_layout.addWidget(title2)

        header_layout.addWidget(logo, alignment=Qt.AlignLeft | Qt.AlignTop)
        header_layout.addWidget(center_widget, alignment=Qt.AlignCenter)
        header_layout.addWidget(QLabel()) 

        layout.addWidget(header_widget)

        line = QFrame()
        line.setFrameShape(QFrame.HLine)
        line.setStyleSheet("color: black; margin-top: 4px; margin-bottom: 4px;")
        layout.addWidget(line)

        doc_title = QLabel("STUDENT TRANSCRIPT")
        doc_title.setFont(QFont("Arial", 14, QFont.Bold))
        doc_title.setAlignment(Qt.AlignCenter)
        doc_title.setStyleSheet("background-color: #E5E5E5; padding: 4px;")
        layout.addWidget(doc_title)

        
        info_frame = QFrame()
        info_frame.setStyleSheet("border: 1px solid #888; padding: 4px;")
        info_frame.setFixedHeight(150)

        info_layout = QHBoxLayout(info_frame)
        info_layout.setSpacing(10)

        # LEFT INFO
        left_info = QVBoxLayout()
        left_info.setSpacing(2)

        left_info.addLayout(self.make_info_row("Student Name:", "Abdulrahman Zeineeden"))
        left_info.addLayout(self.make_info_row("TC Kimlik No:", "99615614210"))
        left_info.addLayout(self.make_info_row("DepStudent No:", "2321051355"))
        left_info.addLayout(self.make_info_row("Department:", "Software Eng"))
        left_info.addLayout(self.make_info_row("Class:", "2"))

        # RIGHT INFO
        right_info = QVBoxLayout()
        right_info.setSpacing(2)

        right_info.addLayout(self.make_info_row("GPA:", "3.50"))
        right_info.addLayout(self.make_info_row("Student State:", "Active"))
        right_info.addLayout(self.make_info_row("Program Type:", "Bachelor's"))
        right_info.addLayout(self.make_info_row("Preparatory Success Status:", "Sucess"))

        photo = QLabel()
        pp = QPixmap("assets/abood.jpg").scaled(
            70, 90, Qt.KeepAspectRatio, Qt.SmoothTransformation
        )
        photo.setPixmap(pp)

        info_layout.addLayout(left_info)
        info_layout.addLayout(right_info)
        info_layout.addWidget(photo)

        layout.addWidget(info_frame)

       
        table = QTableWidget()
        table.setRowCount(3)
        table.setColumnCount(7)
        table.setHorizontalHeaderLabels([ "Course Code", "Course Name", "T", "C/E", "ECTS", "Credit", "Grade"])

        table.setFixedHeight(380)

        table.setColumnWidth(0, 110)
        table.setColumnWidth(1, 260)
        table.setColumnWidth(2, 40)
        table.setColumnWidth(3, 50)
        table.setColumnWidth(4, 60)
        table.setColumnWidth(5, 60)
        table.setColumnWidth(6, 60)

        table.verticalHeader().setDefaultSectionSize(24)

        data = [
            ["ING22012E", "Advanced English II", "Z", "3", "3", "2", "AA"],
            ["USA19102E", "Turkish Language II", "Z", "2", "2", "2", "BB"],
            ["MAT22126E", "Linear Algebra", "Z", "5", "3", "3", "BB"]
        ]

        for r in range(3):
            for c in range(7):
                item = QTableWidgetItem(data[r][c])
                table.setItem(r, c, item)

        layout.addWidget(table)

        
        summary = QVBoxLayout()
        summary.setSpacing(2)

        s1 = QLabel("Dönem AKTS / Kredi : 31 / 19")
        s1.setFont(QFont("Arial", 11))

        s2 = QLabel("D.N.O : 3.55")
        s2.setFont(QFont("Arial", 11))

        s3 = QLabel("A.G.N.O : 3.55")
        s3.setFont(QFont("Arial", 11))

        summary.addWidget(s1)
        summary.addWidget(s2)
        summary.addWidget(s3)

        layout.addLayout(summary)

    def make_info_row(self, label, value):
        row = QHBoxLayout()

        lbl = QLabel(label)
        lbl.setFont(QFont("Arial", 10, QFont.Bold))
        lbl.setFixedWidth(150)

        val = QLabel(value)
        val.setFont(QFont("Arial", 10))

        row.addWidget(lbl)
        row.addWidget(val)
        row.addStretch()

        return row


if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = TranscriptGUI()
    w.show()
    sys.exit(app.exec_())
