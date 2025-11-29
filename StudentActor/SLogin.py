import sys
from PyQt5.QtWidgets import QApplication , QMainWindow ,QLabel
from PyQt5.QtGui import QIcon,QFont

class MainWindow(QMainWindow) :
  def __init__(self):
    super().__init__()

    self.setWindowTitle("Log in page")
    self.setGeometry(350, 200,1200 , 680)
    self.setWindowIcon(QIcon("assets/icon.png"))


    lblsn = QLabel("Student Number",self)
    lblsn.setFont(QFont("Arial", 40, QFont.Bold))
    lblsn.setStyleSheet("color: #196297; font-size: 40px; font-weight: bold;")
    lblsn.setGeometry(300, 100,500,100)

    lblp = QLabel("Password",self)
    lblp.setFont(QFont("Arial", 40, QFont.Bold))
    lblp.setStyleSheet("color: #196297; font-size: 40px; font-weight: bold;")
    lblp.setGeometry(300, 150,500,100)
  def mousePressEvent(self, event):
      x = event.x()
      y = event.y()
      print("Clicked at:", x, y)





    
    




def main():
  app=QApplication(sys.argv)
  window = MainWindow()
  window.show()
  sys.exit(app.exec_())
if __name__=="__main__":
  main()  
