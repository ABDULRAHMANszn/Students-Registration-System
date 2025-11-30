from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QHBoxLayout, QFrame, QTableWidget, QHeaderView, QTableWidgetItem, QGraphicsDropShadowEffect
from PyQt5.QtGui import QFont, QColor

# HP CLASS
class HomePage(QWidget):
    def __init__(self, prof_id):
        super().__init__()
        self.prof_id = prof_id 

        # Main Layout
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(30, 30, 30, 30)
        self.main_layout.setSpacing(30)

        # Welcom (ziinah)
        welcome = QLabel(f"Welcome back, {prof_id}")
        welcome.setFont(QFont("Arial", 24, QFont.Bold))
        welcome.setStyleSheet("color: #0B3C5D;")
        self.main_layout.addWidget(welcome)

        # metric card (ru7 ib7ath 3anhum ya battikh 7aj tesal ktir)
        cards_layout = QHBoxLayout()
        cards_layout.setSpacing(20)

        # c1
        self.card1 = self.create_card("Pending Approvals", "12", "#E74C3C") 
        cards_layout.addWidget(self.card1)

        # c2
        self.card2 = self.create_card("Active Courses", "3", "#27AE60")
        cards_layout.addWidget(self.card2)

        # c3
        self.card3 = self.create_card("Total Students", "84", "#F39C12")
        cards_layout.addWidget(self.card3)

        self.main_layout.addLayout(cards_layout)

        # taqwim
        lbl_schedule = QLabel("Today's Schedule")
        lbl_schedule.setFont(QFont("Arial", 18, QFont.Bold))
        lbl_schedule.setStyleSheet("color: #0B3C5D; margin-top: 20px;")
        self.main_layout.addWidget(lbl_schedule)

        # taqwil table
        self.schedule_table = QTableWidget()
        self.schedule_table.setColumnCount(3)
        self.schedule_table.setHorizontalHeaderLabels(["Time", "Course", "Room"])
        self.schedule_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.schedule_table.verticalHeader().setVisible(False)
        self.schedule_table.setStyleSheet("""
            QTableWidget {
                border: 1px solid #dcdcdc;
                background-color: white;
                font-size: 14px;
            }
            QHeaderView::section {
                background-color: #f1f2f6;
                padding: 10px;
                border: none;
                font-weight: bold;
            }
        """)
        
        # random ma3lumat for tasting (dummy info)
        data = [
            ("09:00 - 10:50", "Database Systems", "B204"),
            ("13:00 - 14:50", "Intro to CS", "A101"),
        ]
        
        self.schedule_table.setRowCount(len(data))
        for row, (time, course, room) in enumerate(data):
            self.schedule_table.setItem(row, 0, QTableWidgetItem(time))
            self.schedule_table.setItem(row, 1, QTableWidgetItem(course))
            self.schedule_table.setItem(row, 2, QTableWidgetItem(room))

        self.main_layout.addWidget(self.schedule_table)

    def create_card(self, title, value, color):
        card = QFrame()
        card.setStyleSheet(f"""
            QFrame {{
                background-color: white;
                border-radius: 10px;
                border-left: 5px solid {color};
            }}
        """)
        card.setFixedSize(250, 120)
        
        # slight shadow for card (# if needed)
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        shadow.setColor(QColor(0, 0, 0, 30))
        shadow.setOffset(0, 2)
        card.setGraphicsEffect(shadow)

        layout = QVBoxLayout(card)
        
        lbl_value = QLabel(value)
        lbl_value.setFont(QFont("Arial", 30, QFont.Bold))
        lbl_value.setStyleSheet(f"color: {color}; border: none;")
        
        lbl_title = QLabel(title)
        lbl_title.setFont(QFont("Arial", 12))
        lbl_title.setStyleSheet("color: gray; border: none;")
        
        layout.addWidget(lbl_value)
        layout.addWidget(lbl_title)
        
        return card