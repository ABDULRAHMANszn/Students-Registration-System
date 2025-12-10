from PyQt5.QtWidgets import (
    QWidget, QLabel, QVBoxLayout, QHBoxLayout, QApplication, QFrame
)
from PyQt5.QtGui import QPixmap, QFont
from PyQt5.QtCore import Qt
import sys

class StudentMain(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Student Dashboard")
        self.setGeometry(350, 0, 894, 700)
        self.setFixedSize(894, 700)

        self.build_ui()

    def make_card(self, icon, title, value):
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 1px solid #a8c1d8;
                border-radius: 8px;
            }
        """)
        card.setFixedSize(260, 110)

        layout = QHBoxLayout(card)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)

        ic = QLabel()
        ic_pic = QPixmap(f"assets/{icon}").scaled(
            32, 32, Qt.KeepAspectRatio, Qt.SmoothTransformation
        )
        ic.setPixmap(ic_pic)
        ic.setAlignment(Qt.AlignCenter)
        ic.setFixedWidth(50)

        txt = QVBoxLayout()
        txt.setSpacing(3)

        t_title = QLabel(title)
        t_title.setFont(QFont("Arial", 11))
        t_title.setStyleSheet("color: #1a4b73;")

        t_val = QLabel(value)
        t_val.setFont(QFont("Arial", 16, QFont.Bold))
        t_val.setStyleSheet("color: #0d3c75;")

        txt.addWidget(t_title)
        txt.addWidget(t_val)

        layout.addWidget(ic)
        layout.addLayout(txt)

        return card

    def build_ui(self):
        main = QHBoxLayout(self)
        left = QVBoxLayout()

        img = QLabel()
        pix = QPixmap("assets/abood.jpg").scaled(120, 120, Qt.KeepAspectRatio)
        img.setPixmap(pix)
        img.setAlignment(Qt.AlignCenter)
        left.addWidget(img)

        info_box = QFrame()
        info_box.setStyleSheet("""
            background-color: #f3f6fc;
            border: 1px solid #0B3C5D;
            border-radius: 4px;
        """)
        info_layout = QVBoxLayout(info_box)

        def make_row(label, value):
            row = QHBoxLayout()

            lbl = QLabel(label)
            lbl.setFont(QFont("Arial", 13, QFont.Bold))
            lbl.setStyleSheet("color: #0B3C5D;")

            val = QLabel(value)
            val.setFont(QFont("Arial", 13))
            val.setStyleSheet("color:#0B3C5D;")

            row.addWidget(lbl)
            row.addWidget(val)
            return row
        
        r1 = make_row("Student Name:", "Abdulrahman Zeineeden")
        info_layout.addLayout(r1)

        line1 = QFrame()
        line1.setFrameShape(QFrame.HLine)
        line1.setStyleSheet("color:#0B3C5D;")
        info_layout.addWidget(line1)

        r2 = make_row("TC Kimlik No:", "99615614210")
        info_layout.addLayout(r2)

        line2 = QFrame()
        line2.setFrameShape(QFrame.HLine)
        line2.setStyleSheet("color:#0B3C5D;")
        info_layout.addWidget(line2)

        r3 = make_row("Department:", "Software Eng")
        info_layout.addLayout(r3)

        line3 = QFrame()
        line3.setFrameShape(QFrame.HLine)
        line3.setStyleSheet("color:#0B3C5D;")
        info_layout.addWidget(line3)

        r4 = make_row("Student Number:", "2321051355")
        info_layout.addLayout(r4)

        line4 = QFrame()
        line4.setFrameShape(QFrame.HLine)
        line4.setStyleSheet("color:#0B3C5D;")
        info_layout.addWidget(line4)

        r5 = make_row("E-Posta:", "abood@gmail.com")
        info_layout.addLayout(r5)

        line5 = QFrame()
        line5.setFrameShape(QFrame.HLine)
        line5.setStyleSheet("color:#0B3C5D;")
        info_layout.addWidget(line5)

        r6 = make_row("Advisor Name:", "Burcu Biktas")
        info_layout.addLayout(r6)

        line6 = QFrame()
        line6.setFrameShape(QFrame.HLine)
        line6.setStyleSheet("color:#0B3C5D;")
        info_layout.addWidget(line6)

        r7 = make_row("Advisor E-Posta:", "bbbb@gmail.com")
        info_layout.addLayout(r7)

        left.addWidget(info_box)
        
        left.addSpacing(20)
        
        gpa_row = QHBoxLayout()
        
        gpa1 = self.make_card("gpa.png", "Term GPA", "3.50")
        gpa2 = self.make_card("tgpa.png", "Total GPA", "3.50")
        
        gpa1.setFixedSize(250, 110)
        gpa2.setFixedSize(250, 110)
        
        gpa_row.addWidget(gpa1)
        gpa_row.addSpacing(20)
        gpa_row.addWidget(gpa2)
        
        left.addLayout(gpa_row)
        
        left.addStretch(1)

        right = QVBoxLayout()
        right.setContentsMargins(0, 120, 0, 0)
        
        card1 = self.make_card("academic.png", "Year information", "1. Year")
        right.addWidget(card1)

        card2 = self.make_card("learn.png", "Term Credits", "37 / 45")
        right.addWidget(card2)

        card3 = self.make_card("totall.png", "Total Credits", "99/250")
        right.addWidget(card3)

        right.addStretch(1)

        main.addLayout(left)
        main.addLayout(right)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = StudentMain()
    w.show()
    sys.exit(app.exec_())