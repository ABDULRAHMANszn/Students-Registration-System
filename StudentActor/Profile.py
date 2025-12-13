from PyQt5.QtWidgets import (
    QWidget, QLabel, QPushButton, QVBoxLayout, QHBoxLayout,
    QLineEdit, QFileDialog
)
from PyQt5.QtGui import QPixmap, QFont
from PyQt5.QtCore import Qt


class StudentProfileGUI(QWidget):
    def __init__(self, dp, id):
        super().__init__()

        self.dp = dp
        self.stuID = id

        self.createProfile()

        self.setWindowTitle("Student Profile")
        self.setGeometry(350, 0, 894, 700)
        self.setFixedSize(894, 700)

        self.build_ui()
        self.load_profile()

    def build_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(40, 20, 40, 20)
        main_layout.setSpacing(15)

        title = QLabel("Student Profile")
        title.setFont(QFont("Arial", 24, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title)

        middle_layout = QHBoxLayout()
        middle_layout.setSpacing(60)
        main_layout.addLayout(middle_layout)

        form_layout = QVBoxLayout()
        form_layout.setSpacing(18)
        middle_layout.addLayout(form_layout, stretch=3)

        self.input_phone = self.make_field(form_layout, "Phone:")
        self.input_address = self.make_field(form_layout, "Address:")
        self.input_birth = self.make_field(form_layout, "Birth Date (YYYY-MM-DD):")
        self.input_gender = self.make_field(form_layout, "Gender:")
        self.input_nationality = self.make_field(form_layout, "Nationality:")
        self.input_photo = self.make_field(form_layout, "Photo Path:")

        photo_layout = QVBoxLayout()
        photo_layout.setAlignment(Qt.AlignTop)
        photo_layout.setSpacing(15)
        middle_layout.addLayout(photo_layout, stretch=2)

        self.photo_label = QLabel()
        self.photo_label.setFixedSize(220, 260)
        self.photo_label.setStyleSheet("""
            border: 2px solid #888;
            background: #f2f2f2;
            border-radius: 4px;
        """)
        self.photo_label.setAlignment(Qt.AlignCenter)
        photo_layout.addWidget(self.photo_label)

        btn_choose = QPushButton("Choose Photo")
        btn_choose.setFixedSize(220, 40)
        btn_choose.clicked.connect(self.choose_photo)
        photo_layout.addWidget(btn_choose)

        bottom_layout = QHBoxLayout()
        bottom_layout.setSpacing(30)
        main_layout.addStretch()
        main_layout.addLayout(bottom_layout)

        btn_add = QPushButton("Add / Update")
        btn_add.setFont(QFont("Arial", 16, QFont.Bold))
        btn_add.setFixedHeight(60)
        btn_add.clicked.connect(self.add_profile)

        btn_delete = QPushButton("Delete")
        btn_delete.setFont(QFont("Arial", 16, QFont.Bold))
        btn_delete.setFixedHeight(60)
        btn_delete.clicked.connect(self.delete_profile)

        bottom_layout.addWidget(btn_add)
        bottom_layout.addWidget(btn_delete)

    def make_field(self, parent_layout, label_text):
        row = QHBoxLayout()

        label = QLabel(label_text)
        label.setFont(QFont("Arial", 12, QFont.Bold))
        label.setFixedWidth(180)

        field = QLineEdit()
        field.setFixedHeight(34)

        row.addWidget(label)
        row.addWidget(field)
        parent_layout.addLayout(row)
        return field

    def choose_photo(self):
        file, _ = QFileDialog.getOpenFileName(
            self, "Choose Photo", "", "Images (*.png *.jpg *.jpeg)"
        )
        if file:
            pix = QPixmap(file).scaled(
                220, 260, Qt.KeepAspectRatio, Qt.SmoothTransformation
            )
            self.photo_label.setPixmap(pix)
            self.input_photo.setText(file)

    def add_profile(self):
        phone = self.input_phone.text()
        address = self.input_address.text()
        birth = self.input_birth.text()
        gender = self.input_gender.text()
        nationality = self.input_nationality.text()
        photo = self.input_photo.text()

        sql = f"""
        INSERT INTO Profile
        (Student_Id, Phone, Address, Birth_Date, Gender, Nationality, Photo_Path)
        VALUES (
            '{self.stuID}',
            '{phone}',
            '{address}',
            '{birth}',
            '{gender}',
            '{nationality}',
            '{photo}'
        )
        """
        self.dp._exec(sql)

    def delete_profile(self):
        sql = f"DELETE FROM Profile WHERE Student_Id = '{self.stuID}'"
        self.dp._exec(sql)

        self.input_phone.clear()
        self.input_address.clear()
        self.input_birth.clear()
        self.input_gender.clear()
        self.input_nationality.clear()
        self.input_photo.clear()
        self.photo_label.clear()

    def load_profile(self):
        sql = f"""
        SELECT Phone, Address, Birth_Date, Gender, Nationality, Photo_Path
        FROM Profile
        WHERE Student_Id = '{self.stuID}'
        """
        query = self.dp._exec(sql)

        if query.next():
            self.input_phone.setText(str(query.value(0)))
            self.input_address.setText(str(query.value(1)))
            self.input_birth.setText(str(query.value(2)))
            self.input_gender.setText(str(query.value(3)))
            self.input_nationality.setText(str(query.value(4)))
            self.input_photo.setText(str(query.value(5)))

            if query.value(5):
                pix = QPixmap(query.value(5)).scaled(
                    220, 260, Qt.KeepAspectRatio, Qt.SmoothTransformation
                )
                self.photo_label.setPixmap(pix)

    def createProfile(self):
        sql = """
        IF OBJECT_ID('dbo.Profile', 'U') IS NULL
            BEGIN
                  CREATE TABLE  Profile (
            Student_Id INTEGER PRIMARY KEY,
            Phone VARCHAR(20),
            Address VARCHAR(255),
            Birth_Date DATE,
            Gender VARCHAR(10),
            Nationality VARCHAR(50),
            Photo_Path VARCHAR(255)
        )
                
            END
            
      
        """
        self.dp._exec(sql)
