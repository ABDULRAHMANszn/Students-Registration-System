import sys
from PyQt5.QtWidgets import QApplication , QMainWindow ,QLabel ,QWidget, QHBoxLayout,QFrame,QLineEdit,QPushButton
from PyQt5.QtGui import QIcon,QFont,QPixmap
from PyQt5.QtCore import Qt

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

    self.right_frame = QFrame(self)
    self.right_frame.setGeometry(350, 0, 894, 700)
    self.right_frame.setStyleSheet("background-color: #f1f2f6;")

    self.left_frame = QFrame(self)
    self.left_frame.setGeometry(0, 0, 300, 700)
    self.left_frame.setStyleSheet("background-color: #0B3C5D;")
    
    self.lblimage = QLabel(self)
    self.lblimage.setGeometry(10, 10, 100, 100)
    self.image = QPixmap("assets/user.png")
    self.lblimage.setPixmap(self.image)
    self.lblimage.setScaledContents(True)

    self.lblname=QLabel(self)
    self.cards("aaaaaaaa",150)
    self.cards("sami",200)




  


    
    
    # self.blogin.clicked.connect(self.login)
    self.initUI()

  def login (self):
     pass
       




  def initUI(self):
     pass
    
  def cards(self, title, y):
    card = QFrame(self.left_frame)
    card.setGeometry(0, y, 300, 50)
    layout=QHBoxLayout(card)
    layout.setContentsMargins(0, 5, 10, 5)
    layout.setAlignment(Qt.AlignLeft)

    


    btn = QPushButton(title,card)
    btn.setFixedSize(300, 50)
    btn.setStyleSheet("QPushButton { text-align: left;color: #ffffff; font-size: 22px; font-weight: bold; background-color: #0B3C5D; padding: 10px; }")
    
    layout.addWidget(btn)

    

    btn.clicked.connect(lambda: self.clickedcard(btn))
    return card
  def clickedcard (self,btn):
     btn.setStyleSheet("QPushButton { text-align: left;color: #0B3C5D; font-size: 22px; font-weight: bold; background-color: #ffffff; padding: 10px; }")
     match btn.text():
        case "sami":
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
