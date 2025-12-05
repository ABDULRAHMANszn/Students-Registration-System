# DatabaseConnect.py
import sys
from PyQt5.QtSql import QSqlDatabase, QSqlQuery
from PyQt5.QtWidgets import QMessageBox


class DatabaseConnect:
    """
    Shared DB helper for the whole project.
    - Creates database STUDENT_MANAGMENT (if missing)
    - Creates all tables (if missing)
    """

    def __init__(
        self,
        server="localhost\\SQLEXPRESS",
        database="STUDENT_MANAGMENT",
    ):
        self.server = server
        self.database = database
        self.conn_name = "main_connection"
        self.db = None

    # ---------- public API ----------

    def initialize(self) -> bool:
        """
        Call this ONCE at app startup.
        Returns True if everything is OK.
        """
        if not self._ensure_database_exists():
            return False

        if not self._connect():
            return False

        self._create_tables()
        return True

    def get_db(self) -> QSqlDatabase:
        """
        Use this if you need the QSqlDatabase object.
        """
        if self.db is None:
            self._connect()
        return self.db

    # ---------- internal helpers ----------

    def _ensure_database_exists(self) -> bool:
        """
        Connects to master and creates STUDENT_MANAGMENT if missing.
        """
        master_conn_name = "master_connection"

        if QSqlDatabase.contains(master_conn_name):
            master_db = QSqlDatabase.database(master_conn_name)
        else:
            master_db = QSqlDatabase.addDatabase("QODBC", master_conn_name)
            master_db.setDatabaseName(
                "Driver={SQL Server};"
                f"Server={self.server};"
                "Database=master;"
                "Trusted_Connection=Yes;"
                "Encrypt=no;"
            )

        if not master_db.open():
            print("Failed to connect to master:", master_db.lastError().text())
            QMessageBox.critical(
                None, "DB Error", "Cannot connect to master database"
            )
            return False

        query = QSqlQuery(master_db)
        ok = query.exec_(
            f"IF DB_ID('{self.database}') IS NULL "
            f"    CREATE DATABASE {self.database};"
        )
        if not ok:
            print("Failed to create database:", query.lastError().text())
            QMessageBox.critical(
                None, "DB Error", "Cannot create project database"
            )
            master_db.close()
            return False

        master_db.close()
        return True

    def _connect(self) -> bool:
        """
        Connects to STUDENT_MANAGMENT.
        """
        if QSqlDatabase.contains(self.conn_name):
            self.db = QSqlDatabase.database(self.conn_name)
        else:
            self.db = QSqlDatabase.addDatabase("QODBC", self.conn_name)
            conn_str = (
                "Driver={SQL Server};"
                f"Server={self.server};"
                f"Database={self.database};"
                "Trusted_Connection=Yes;"
                "Encrypt=no;"                # avoid cert issues for local dev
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

    def _exec(self, sql: str) -> None:
        """
        Helper to execute a CREATE TABLE / ALTER TABLE statement.
        """
        query = QSqlQuery(self.db)
        if not query.exec_(sql):
            print("SQL error:", query.lastError().text())
            print("Statement was:\n", sql)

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
                    Department_Id    INT NOT NULL
                        FOREIGN KEY REFERENCES dbo.DEPARTMENTS(Department_Id)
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
                    Student_Name    NVARCHAR(100) NOT NULL,
                    Student_Email   NVARCHAR(100) NOT NULL UNIQUE,
                    GPA             DECIMAL(3,2) NULL,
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
                    Course_Credits  INT NOT NULL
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
