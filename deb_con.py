# DatabaseConnect.py
import sys
from PyQt5.QtSql import QSqlDatabase, QSqlQuery
from PyQt5.QtWidgets import QMessageBox

class DatabaseConnect:

    def __init__ (self):
        
        self.server = "localhost\\SQLEXPRESS"
        self.database = "STUDENT_MANAGMENT"
        self.conn_name = "main_connection"
        self.db = None

    def initialize(self):
        if not self.connect():
            return False
        
        if not self.existing():
            print("Tables missing  creating tables...")
            self._create_tables()
        else:
            self._create_tables()

            print("All tables already exist")

        return True    
    

    def existing (self) -> bool:
        
        """Check if important table exists (USERS for example)."""

        query = QSqlQuery(self.db)
        query.exec_("SELECT 1 FROM sys.tables WHERE name = 'USERS'")
        
        return query.next()  

    def connect(self) -> bool:
        
        """Connect to existing STUDENT_MANAGMENT database."""

        if QSqlDatabase.contains(self.conn_name):
            self.db = QSqlDatabase.database(self.conn_name)
        else:
            self.db = QSqlDatabase.addDatabase("QODBC", self.conn_name)
            
            conn_str = (
                "Driver={SQL Server};"
                f"Server={self.server};"
                f"Database={self.database};"
                "Trusted_Connection=Yes;"
                "Encrypt=no;"
            )
            self.db.setDatabaseName(conn_str)

        if not self.db.open():
            print("Failed to connect:", self.db.lastError().text())
            QMessageBox.critical(
                None, "DB Error", "Failed to connect to project database"
            )
            return False

        print("Connected to SQL Server successfully!")
        return True

    def _exec(self, sql: str):
        
        """Execute SQL statements."""
        
        query = QSqlQuery(self.db)
        if not query.exec_(sql):
            print("SQL error:", query.lastError().text())
            print("Statement was:\n", sql)
        return query

    def _create_tables(self) -> None:
        """
        Creates all tables & foreign keys if they don't exist.
        Schema based on your shared design.
        """

        # USERS
        self._exec(
            """
            IF OBJECT_ID('dbo.USERS', 'U') IS NULL
            BEGIN
                CREATE TABLE dbo.USERS (
                    User_Id     INT IDENTITY(1,1) PRIMARY KEY,
                    Username    NVARCHAR(50) NOT NULL UNIQUE,
                    Password    NVARCHAR(255) NOT NULL,
                    Role        NVARCHAR(20) NOT NULL  -- Admin / Student / Instructor
                );
            END
            """
        )

        # DEPARTMENTS (Head_Instructor_Id FK added later)
        self._exec(
            """
            IF OBJECT_ID('dbo.DEPARTMENTS', 'U') IS NULL
            BEGIN
                CREATE TABLE dbo.DEPARTMENTS (
                    Department_Id        INT IDENTITY(1,1) PRIMARY KEY,
                    Department_Name      NVARCHAR(100) NOT NULL,
                    Head_Instructor_Id   INT NULL  -- FK added after INSTRUCTORS is created
                );
            END
            """
        )

        # MAJORS
        self._exec(
            """
            IF OBJECT_ID('dbo.MAJORS', 'U') IS NULL
            BEGIN
                CREATE TABLE dbo.MAJORS (
                    Major_Id    INT IDENTITY(1,1) PRIMARY KEY,
                    Major_Name  NVARCHAR(100) NOT NULL,
                    Dept_Id     INT NOT NULL
                        FOREIGN KEY REFERENCES dbo.DEPARTMENTS(Department_Id)
                );
            END
            """
        )

        # INSTRUCTORS
        self._exec(
            """
            IF OBJECT_ID('dbo.INSTRUCTORS', 'U') IS NULL
            BEGIN
                CREATE TABLE dbo.INSTRUCTORS (
                    Instructor_Id    INT IDENTITY(1,1) PRIMARY KEY,
                    Instructor_Name  NVARCHAR(100) NOT NULL,
                    Instructor_Email NVARCHAR(100) NOT NULL UNIQUE,
                    Department_Id INT NOT NULL,
                    User_Id INT NOT NULL,
                    FOREIGN KEY (Department_Id) REFERENCES dbo.DEPARTMENTS(Department_Id),
                    FOREIGN KEY (User_Id) REFERENCES dbo.USERS(User_Id)

                );
            END
            """
        )

        # now add FK from DEPARTMENTS.Head_Instructor_Id → INSTRUCTORS
        self._exec(
            """
            IF NOT EXISTS (
                SELECT 1 FROM sys.foreign_keys
                WHERE name = 'FK_DEPARTMENTS_HeadInstructor'
            )
            BEGIN
                ALTER TABLE dbo.DEPARTMENTS
                ADD CONSTRAINT FK_DEPARTMENTS_HeadInstructor
                    FOREIGN KEY (Head_Instructor_Id)
                    REFERENCES dbo.INSTRUCTORS(Instructor_Id);
            END
            """
        )

        # STUDENTS
        self._exec(
            """
            IF OBJECT_ID('dbo.STUDENTS', 'U') IS NULL
              BEGIN
                  CREATE TABLE dbo.STUDENTS (
                      Student_Id      INT IDENTITY(1,1) PRIMARY KEY,
                      Student_Number  NVARCHAR(255) NOT NULL UNIQUE,
                      Student_Name    NVARCHAR(100) NOT NULL,
                      Student_Email   NVARCHAR(100) NOT NULL UNIQUE,
                      TC_Kimlik       CHAR(11) NOT NULL UNIQUE,
                      User_Id         INT NOT NULL
                          FOREIGN KEY REFERENCES dbo.USERS(User_Id),
                      Major_Id        INT NOT NULL
                          FOREIGN KEY REFERENCES dbo.MAJORS(Major_Id),
                      Advisor_Id      INT NULL
                          FOREIGN KEY REFERENCES dbo.INSTRUCTORS(Instructor_Id)
                  );
              END
            """
        )

        # COURSES
        self._exec(
            """
            IF OBJECT_ID('dbo.COURSES', 'U') IS NULL
            BEGIN
                CREATE TABLE dbo.COURSES (
                    Course_Id       INT IDENTITY(1,1) PRIMARY KEY,
                    Course_Code     NVARCHAR(20) NOT NULL UNIQUE,
                    Course_Name     NVARCHAR(100) NOT NULL,
                    Course_Credits  INT NOT NULL,
                    Course_Type     NVARCHAR(20) NULL,
                        CHECK (Course_Type IN ('Mandatory', 'Elective', 'Lab'))
                );
            END
            """
        )

        # SEMESTERS
        self._exec(
            """
            IF OBJECT_ID('dbo.SEMESTERS', 'U') IS NULL
            BEGIN
                CREATE TABLE dbo.SEMESTERS (
                    Sem_Id      INT IDENTITY(1,1) PRIMARY KEY,
                    Year        INT NOT NULL,
                    Term        NVARCHAR(10) NOT NULL, -- Fall / Spring / Summer
                    Start_Date  DATE NOT NULL,
                    End_Date    DATE NOT NULL
                );
            END
            """
        )

        # CLASSROOMS
        self._exec(
            """
            IF OBJECT_ID('dbo.CLASSROOMS', 'U') IS NULL
            BEGIN
                CREATE TABLE dbo.CLASSROOMS (
                    Room_Id      INT IDENTITY(1,1) PRIMARY KEY,
                    Building     NVARCHAR(50) NOT NULL,
                    Room_Number  NVARCHAR(10) NOT NULL,
                    Capacity     INT NOT NULL,
                    Type         NVARCHAR(20) NOT NULL  -- Lab / Lecture / Exam
                );
            END
            """
        )

        # SECTIONS
        self._exec(
            """
            IF OBJECT_ID('dbo.SECTIONS', 'U') IS NULL
            BEGIN
                CREATE TABLE dbo.SECTIONS (
                    Section_Id    INT IDENTITY(1,1) PRIMARY KEY,
                    Room_Id       INT NOT NULL
                        FOREIGN KEY REFERENCES dbo.CLASSROOMS(Room_Id),
                    Course_Id     INT NOT NULL
                        FOREIGN KEY REFERENCES dbo.COURSES(Course_Id),
                    Instructor_Id INT NOT NULL
                        FOREIGN KEY REFERENCES dbo.INSTRUCTORS(Instructor_Id),
                    Sem_Id        INT NOT NULL
                        FOREIGN KEY REFERENCES dbo.SEMESTERS(Sem_Id),
                    Time          NVARCHAR(50) NOT NULL -- time slot string
                );
            END
            """
        )

        # STUDENTS_REGISTRATIONS
        self._exec(
            """
            IF OBJECT_ID('dbo.STUDENTS_REGISTRATIONS', 'U') IS NULL
            BEGIN
                CREATE TABLE dbo.STUDENTS_REGISTRATIONS (
                    Reg_Id        INT IDENTITY(1,1) PRIMARY KEY,
                    Student_Id    INT NOT NULL
                        FOREIGN KEY REFERENCES dbo.STUDENTS(Student_Id),
                    Section_Id    INT NOT NULL
                        FOREIGN KEY REFERENCES dbo.SECTIONS(Section_Id),
                    Status        NVARCHAR(20) NOT NULL, -- Pending / Approved / Denied / Withdrawn
                    Request_Date  DATETIME NOT NULL DEFAULT GETDATE(),
                    Approval_Date DATETIME NULL,
                    Approved_By   INT NULL
                        FOREIGN KEY REFERENCES dbo.INSTRUCTORS(Instructor_Id)
                );
            END
            """
        )

        # ASSESSMENTS
        self._exec(
            """
            IF OBJECT_ID('dbo.ASSESSMENTS', 'U') IS NULL
            BEGIN
                CREATE TABLE dbo.ASSESSMENTS (
                    Assessment_Id  INT IDENTITY(1,1) PRIMARY KEY,
                    Reg_Id         INT NOT NULL
                        FOREIGN KEY REFERENCES dbo.STUDENTS_REGISTRATIONS(Reg_Id),
                    Type           NVARCHAR(20) NOT NULL, -- Quiz, Midterm, Final, etc.
                    Weight         DECIMAL(5,2) NOT NULL, -- percentage
                    Grade          DECIMAL(5,2) NULL      -- score
                );
            END
            """
        )

        # GRADES
        self._exec(
            """
            IF OBJECT_ID('dbo.GRADES', 'U') IS NULL
            BEGIN
                CREATE TABLE dbo.GRADES (
                    Grade_Id      INT IDENTITY(1,1) PRIMARY KEY,
                    Reg_Id        INT NOT NULL UNIQUE
                        FOREIGN KEY REFERENCES dbo.STUDENTS_REGISTRATIONS(Reg_Id),
                    Final_Total   DECIMAL(5,2) NULL,
                    Grade_Letter  NVARCHAR(2) NULL,
                    Grade_Points  DECIMAL(3,2) NULL
                );
            END
            """
        )

        # TRANSCRIPT
        self._exec(
            """
            IF OBJECT_ID('dbo.TRANSCRIPT', 'U') IS NULL
            BEGIN
                CREATE TABLE dbo.TRANSCRIPT (
                    Transcript_Id  INT IDENTITY(1,1) PRIMARY KEY,
                    Student_Id     INT NOT NULL
                        FOREIGN KEY REFERENCES dbo.STUDENTS(Student_Id),
                    Sem_Id         INT NOT NULL
                        FOREIGN KEY REFERENCES dbo.SEMESTERS(Sem_Id),
                    GPA            DECIMAL(3,2) NULL
                );
            END
            """
        )

        # TRANSCRIPT_DETAILS
        self._exec(
            """
            IF OBJECT_ID('dbo.TRANSCRIPT_DETAILS', 'U') IS NULL
            BEGIN
                CREATE TABLE dbo.TRANSCRIPT_DETAILS (
                    Transcript_Id  INT NOT NULL
                        FOREIGN KEY REFERENCES dbo.TRANSCRIPT(Transcript_Id),
                    Course_Id      INT NOT NULL
                        FOREIGN KEY REFERENCES dbo.COURSES(Course_Id),
                    Grade_Letter   NVARCHAR(2) NULL,
                    Grade_Points   DECIMAL(3,2) NULL,
                    Credits        INT NOT NULL,
                    CONSTRAINT PK_TRANSCRIPT_DETAILS
                        PRIMARY KEY (Transcript_Id, Course_Id)
                );
            END
            """
        )

        # PAYMENTS
        self._exec(
            """
            IF OBJECT_ID('dbo.PAYMENTS', 'U') IS NULL
            BEGIN
                CREATE TABLE dbo.PAYMENTS (
                    Payment_Id  INT IDENTITY(1,1) PRIMARY KEY,
                    Status      NVARCHAR(10) NOT NULL, -- Paid / Unpaid
                    Sem_Id      INT NOT NULL
                        FOREIGN KEY REFERENCES dbo.SEMESTERS(Sem_Id),
                    Student_Id  INT NOT NULL
                        FOREIGN KEY REFERENCES dbo.STUDENTS(Student_Id),
                    Date        DATE NOT NULL,
                    Amount      DECIMAL(10,2) NOT NULL
                );
            END
            """
        )

        self._exec(
        """

        IF OBJECT_ID('dbo.PROFILE', 'U') IS NULL
            BEGIN
        CREATE TABLE dbo.PROFILE (
            Student_Id INT PRIMARY KEY,
            Phone VARCHAR(20),
            Address VARCHAR(255),
            Birth_Date DATE,
            Gender VARCHAR(10),
            Nationality VARCHAR(50),
            Photo_Path VARCHAR(255),
            FOREIGN KEY (Student_Id) REFERENCES dbo.STUDENTS(Student_Id)
        );
        END
        """
        )