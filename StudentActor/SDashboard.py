import sys
from PyQt5.QtWidgets import QApplication , QMainWindow ,QLabel ,QWidget, QHBoxLayout,QFrame,QLineEdit,QPushButton
from PyQt5.QtGui import QIcon,QFont,QPixmap
from PyQt5.QtCore import Qt,QSize

try:
    from CourseRegistration import Course
except ImportError:
    print("Warning: Course file not found. Using placeholder.")


class DASHBOARD(QMainWindow) :
  def __init__(self):
    super().__init__()
    

    self.setWindowTitle("Dashboard page")
    self.setGeometry(350, 200,1200 , 680)
    self.setWindowIcon(QIcon("assets/icon.png"))
    self.checkActive=False


    self.right_frame = QFrame(self)
    self.right_frame.setGeometry(350, 0, 894, 700)
    self.right_frame.setStyleSheet("background-color: #f1f2f6;")

    self.left_frame = QFrame(self)
    self.left_frame.setGeometry(0, 0, 300, 700)
    self.left_frame.setStyleSheet("background-color: #0B3C5D;")
    
    logo = QLabel(self.left_frame)
    pixmap = QPixmap("assets/abood.jpg").scaled(
            100, 100, Qt.KeepAspectRatio, Qt.SmoothTransformation
        )
    logo.setPixmap(pixmap)
    logo.setGeometry(25, 30, pixmap.width(), pixmap.height())

    self.lblname=QLabel("Abood Zn",self.left_frame)
    self.lblname.setStyleSheet("color: #ffffff; font-size: 20px; font-weight: bold;")
    self.lblname.setGeometry(120,30,100,100)


    self.create_menu_button("Main",200)
    self.create_menu_button("Course Regestration",300)
    self.create_menu_button("Transcept",400)

    

    self.btn_signout = QPushButton(" Sign Out", self.left_frame)
    self.btn_signout.setGeometry(0, 600, 300, 50)
    self.btn_signout.setStyleSheet(self.menu_style)
    self.btn_signout.setIcon(QIcon("assets/signout.png"))
    self.btn_signout.setIconSize(QSize(22, 22))

    self.initUI()

  def initUI(self):
     self.menu_style = """
            QPushButton {
                background-color: transparent;
                color: white;
                border: none;
                font-size: 18px;
                font-weight: bold;
                text-align: left;
                padding-left: 40px;
            }
            QPushButton:hover {
                background-color: rgba(255,255,255,0.12);
                border-left: 5px solid #F39C12;
            }
        """
    
  def create_menu_button(self, text, y):
        self.menu_style = """
            QPushButton {
                background-color: transparent;
                color: white;
                border: none;
                font-size: 18px;
                font-weight: bold;
                text-align: left;
                padding-left: 40px;
            }
            QPushButton:hover {
                background-color: rgba(255,255,255,0.12);
                border-left: 5px solid #F39C12;
            }
        """
        btn = QPushButton(text, self.left_frame)
        btn.setGeometry(0, y, 300, 50)
        btn.setStyleSheet(self.menu_style)
        btn.clicked.connect(lambda: self.clickedcard(btn))

        return btn

    

    # return card
  def clickedcard(self, btn):
      if self.checkActive:
          self.lbtn.setStyleSheet(self.menu_style)
          self.checkActive = False
      else:
          self.checkActive = True
          self.lbtn = btn

      btn.setStyleSheet("""
          QPushButton { 
              text-align: left; 
              color: #0B3C5D; 
              font-size: 22px; 
              font-weight: bold; 
              background-color: #ffffff; 
              padding: 10px; 
          }
      """)
      match btn.text():
        case "Course Regestration":
          widget = Course()
          self.loadPage(widget)
            
        case "dashboard":
            print("dashboard pressed")

  def loadPage(self, widget):
    for child in self.right_frame.findChildren(QWidget):
        child.deleteLater()

    widget.setParent(self.right_frame)
    widget.setGeometry(0, 0, 894, 700)
    widget.show()

def main():
  app=QApplication(sys.argv)
  window = DASHBOARD()
  window.show()
  sys.exit(app.exec_())
if __name__=="__main__":
  main()  
