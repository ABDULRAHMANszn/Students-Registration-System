import sys, os
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(project_root)
from deb_con import DatabaseConnect
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QLabel, QWidget,
    QHBoxLayout, QFrame, QLineEdit, QPushButton )
from PyQt5.QtWidgets import QApplication , QMainWindow ,QLabel ,QWidget, QHBoxLayout,QFrame,QLineEdit,QPushButton
from PyQt5.QtGui import QIcon,QFont,QPixmap
from PyQt5.QtCore import Qt


class MainWindow(QMainWindow) :
  def __init__(self):
    super().__init__()

    self.setWindowTitle("Log in page")
    self.setGeometry(350, 200,1200 , 680)
    self.setWindowIcon(QIcon("assets/icon.png"))


    self.lblimage = QLabel(self)
    self.lblimage.setGeometry(450, 50,280,120)
    self.image=QPixmap("assets/image.png")
    self.lblimage.setPixmap(self.image)
    self.lblimage.setScaledContents(True)

    self.createDivider("Professor", 100, 200, 1000)
    self.lblsn = QLabel("Professor Number",self)
    self.lesn = QLineEdit(self)
    self.lblp = QLabel("Password",self)    
    self.lep = QLineEdit(self)    
    self.blogin = QPushButton("Log in",self)
    
    self.blogin.clicked.connect(self.login)
    self.initUI()


  
  def login(self):

    from dashboard import ProfessorDashboard 

    self.dashboard = ProfessorDashboard(prof_name=self.lesn.text())
    self.dashboard.show()
    
    self.hide()





       




  def initUI(self):
    self.lblp.setFont(QFont("Arial", 20, QFont.Bold)) 
    self.lblsn.setFont(QFont("Arial", 20, QFont.Bold))

    self.lblsn.setGeometry(350, 250,500,100)
    self.lesn.setGeometry(350, 350 ,500,40)
    self.lblp.setGeometry(350, 400,500,100)
    self.lep.setGeometry(350, 500 ,500,40)
    self.blogin.setGeometry(1000, 550,150,100)


    self.lblsn.setStyleSheet("color: #196297; font-size: 30px; font-weight: bold;")
    self.lesn.setStyleSheet("font-size: 25px;")
    self.lblp.setStyleSheet("color: #196297; font-size: 30px; font-weight: bold;")
    self.lep.setStyleSheet("font-size: 25px;")
    self.blogin.setStyleSheet(
    "font-size: 30px;"
    "font-family: Arial;"
    "padding: 5px 20px;"
    "margin: 10px;"
    "border: 3px solid #196297;"
    "border-radius: 15px;"
)
from PyQt5.QtGui import QIcon, QFont, QPixmap
from PyQt5.QtCore import Qt
from PyQt5.QtSql import QSqlQuery, QSqlDatabase


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Log in page")
        self.setGeometry(350, 200, 1200, 680)
        self.setWindowIcon(QIcon("assets/icon.png"))

        # Logo
        self.lblimage = QLabel(self)
        self.lblimage.setGeometry(450, 50, 280, 120)
        pix = QPixmap("assets/image.png")
        self.lblimage.setPixmap(pix)
        self.lblimage.setScaledContents(True)

        self.createDivider("Professor", 100, 200, 1000)

        # Username + password fields
        self.lblsn = QLabel("Professor Username", self)
        self.lesn = QLineEdit(self)

        self.lblp = QLabel("Password", self)
        self.lep = QLineEdit(self)
        self.lep.setEchoMode(QLineEdit.Password)

        self.blogin = QPushButton("Log in", self)
        self.blogin.clicked.connect(self.login)

        self.initUI()


    # ------------ LOGIN FUNCTION ------------
    def login(self):
        username = self.lesn.text().strip()
        password = self.lep.text().strip()

        print(f"DEBUG: Username = '{username}', Password = '{password}'")  # Debug line

        if not username or not password:  # FIXED THIS LINE
            print("Please enter username and password.")
            return

        db = QSqlDatabase.database("main_connection")
        if not db.isOpen():
            print("Database connection is NOT open.")
            return

        query = QSqlQuery(db)
        query.prepare("""
            SELECT User_Id, Role
            FROM USERS
            WHERE Username = ? AND Password = ?
        """)
        query.addBindValue(username)
        query.addBindValue(password)

        if not query.exec_():
            print("SQL Error during login:", query.lastError().text())
            return

        if not query.next():
            print("Invalid username or password.")
            return

        user_id = query.value(0)
        role = query.value(1)

        print(f"DEBUG: Found user - ID={user_id}, Role={role}")  # Debug line

        if role != "Instructor":
            print("Access denied - not an Instructor account.")
            return

        prof_query = QSqlQuery(db)
        prof_query.prepare("SELECT Instructor_Id FROM INSTRUCTORS WHERE User_Id = ?")
        prof_query.addBindValue(user_id)

        if not prof_query.exec_():
            print("SQL Error (Instructor Lookup):", prof_query.lastError().text())
            return

        if not prof_query.next():
            print("Instructor record not found.")
            return

        instructor_id = prof_query.value(0)
        print(f"LOGIN SUCCESS - Instructor ID = {instructor_id}")

        try:
            from dashboard import ProfessorDashboard
            self.dashboard = ProfessorDashboard(instructor_id)
            self.dashboard.show()
            self.hide()
        except Exception as e:
            print(f"ERROR opening dashboard: {e}")
            import traceback
            traceback.print_exc()



    # ------------ GUI LAYOUT ------------
    def initUI(self):
        self.lblsn.setFont(QFont("Arial", 20, QFont.Bold))
        self.lblp.setFont(QFont("Arial", 20, QFont.Bold))

        self.lblsn.setGeometry(350, 250, 500, 100)
        self.lesn.setGeometry(350, 350, 500, 40)

        self.lblp.setGeometry(350, 400, 500, 100)
        self.lep.setGeometry(350, 500, 500, 40)

        self.blogin.setGeometry(1000, 550, 150, 100)

        self.lblsn.setStyleSheet("color: #196297; font-size: 30px; font-weight: bold;")
        self.lesn.setStyleSheet("font-size: 25px;")
        self.lblp.setStyleSheet("color: #196297; font-size: 30px; font-weight: bold;")
        self.lep.setStyleSheet("font-size: 25px;")
        self.blogin.setStyleSheet(
            "font-size: 30px;"
            "font-family: Arial;"
            "padding: 5px 20px;"
            "margin: 10px;"
            "border: 3px solid #196297;"
            "border-radius: 15px;"
        )

    def mousePressEvent(self, event):
        print("Clicked at:", event.x(), event.y())

    def createDivider(self, text, x, y, width):
        container = QWidget(self)
        container.setGeometry(x, y, width, 40)

        layout = QHBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)

        lineLeft = QFrame()
        lineLeft.setFrameShape(QFrame.HLine)
        lineLeft.setStyleSheet("color: lightgray;")

        lbl = QLabel(text)
        lbl.setFont(QFont("Segoe UI", 14))
        lbl.setStyleSheet("color: #196297; padding: 150px;")

        lineRight = QFrame()
        lineRight.setFrameShape(QFrame.HLine)
        lineRight.setStyleSheet("color: lightgray;")

        layout.addWidget(lineLeft)
        layout.addWidget(lbl)
        layout.addWidget(lineRight)

        return container


# ------------ PROGRAM ENTRY POINT ------------
def main():
    db = DatabaseConnect()
    if not db.initialize():
        sys.exit(1)

    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
