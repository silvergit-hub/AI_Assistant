import sys
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap
from PyQt6.QtGui import QIcon

from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QStackedWidget,
    QPushButton,
    QVBoxLayout,
    QLabel,
    QHBoxLayout,
    QLineEdit,
    QTextEdit,
    QRadioButton
)
import ctypes

ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(
    "FROGAI.Assistant.0.1"
)

class FROGAI(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("FROGAI")
        self.resize(800,600)

        self.setWindowIcon(QIcon("Sprites/images/logo.ico"))

        # CSS
        self.setStyleSheet("""
            QMainWindow {
                background-color: #121212;
            }

            QLabel {
                color: white;
                font-size: 16px;
            }

            QPushButton {
                background-color: #6C63FF;
                color: white;
                border: none;
                padding: 12px;
                border-radius: 8px;
                font-size: 14px;
                height:100px;
            }

            QPushButton:hover {
                background-color: #574FE0;
            }

            QLineEdit, QTextEdit {
                background-color: #242424;
                color: white;
                border: 1px solid #444444;
                border-radius: 8px;
                padding: 10px;
            }

            QRadioButton {
                color: white;
                padding: 5px;
            }
        """)   

        # Main page container
        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)

        # Pages
        self.home_page = QWidget()
        self.quiz_page = QWidget()
        self.chat_page = QWidget()

        # Add pages to the stack
        self.stack.addWidget(self.home_page)
        self.stack.addWidget(self.quiz_page)
        self.stack.addWidget(self.chat_page)

        # Home Page Layout
        home_layout = QVBoxLayout()

        logo = QLabel()
        pixmap = QPixmap("Sprites/images/logo.png")

        pixmap = pixmap.scaled(
            150, 150,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        )

        logo.setPixmap(pixmap)
        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        

        title = QLabel("FROGAI")
        title.setStyleSheet("font-size: 42px; font-weight: bold;")

        description = QLabel("Your personal AI assistant")
        description.setStyleSheet("color: #AAAAAA;")

        home_page_button_layout = QHBoxLayout()

        quiz_button = QPushButton("Quiz Helper")
        chat_button = QPushButton("AI Chat")

        home_page_button_layout.addWidget(quiz_button)
        home_page_button_layout.addWidget(chat_button)

        home_layout.addWidget(logo)
        home_layout.addWidget(title, alignment=Qt.AlignmentFlag.AlignCenter)
        home_layout.addWidget(description, alignment=Qt.AlignmentFlag.AlignCenter)
        home_layout.addSpacing(100)
        home_layout.addLayout(home_page_button_layout)
        home_layout.addStretch()

        self.home_page.setLayout(home_layout)

        #Quiz Helper Layout
        quiz_layout = QVBoxLayout()

        quiz_title = QLabel("Quiz Helper")
        waiting = QLabel("Wait For The Screenshot")

        answers_label = QLabel("Answer is:")

        quiz_layout.addWidget(quiz_title)
        quiz_layout.addSpacing(20)
        quiz_layout.addWidget(waiting)
        quiz_layout.addWidget(answers_label)

        self.quiz_page.setLayout(quiz_layout)

        # Ai Chat Layout
        chat_layout = QVBoxLayout()

        chat_title = QLabel("FROGAI Chat")

        chat_history = QTextEdit()
        chat_history.setReadOnly(True)
        chat_history.setPlaceholderText("Start a conversation with FROGAI...")

        message_input = QLineEdit()
        message_input.setPlaceholderText("Type your message...")

        send_button = QPushButton("Send")

        input_layout = QHBoxLayout()
        input_layout.addWidget(message_input)
        input_layout.addWidget(send_button)

        chat_layout.addWidget(chat_title, alignment=Qt.AlignmentFlag.AlignCenter)
        chat_layout.addWidget(chat_history)
        chat_layout.addLayout(input_layout)

        self.chat_page.setLayout(chat_layout)
        
        # Show home page first
        self.stack.setCurrentIndex(0)

app = QApplication(sys.argv)
app.setWindowIcon(QIcon("Sprites/images/logo.ico"))

window = FROGAI()
window.show()

sys.exit(app.exec())
