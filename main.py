import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QTextEdit, QLabel, QMenuBar, QFileDialog, QTabWidget, QLineEdit
from PyQt6.QtGui import QPixmap, QPainter, QColor, QFont, QPen
from PyQt6.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AI Dungeon Master")
        self.setGeometry(100, 100, 1920, 1080)
        self.rows = 10
        self.cols = 10

        # Main widget and layout
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QHBoxLayout(main_widget)

        # Left side (Map)
        self.map_label = QLabel()
        self.map_label.setStyleSheet("border: 1px solid black;")

        # Right side (Chat and RAG)
        right_layout = QVBoxLayout()

        # RAG/Story Tabbed Area
        self.rag_tabs = QTabWidget()
        self.story_tab = QTextEdit("Your story goes here...")
        self.characters_tab = QTextEdit("Character sheets and info...")
        self.notes_tab = QTextEdit("General notes...")

        self.rag_tabs.addTab(self.story_tab, "Story")
        self.rag_tabs.addTab(self.characters_tab, "Characters")
        self.rag_tabs.addTab(self.notes_tab, "Notes")
        self.rag_tabs.setFixedHeight(300)

        # Chat Area
        self.chat_history = QTextEdit()
        self.chat_history.setReadOnly(True)
        self.chat_history.setStyleSheet("border: 1px solid black;")

        self.chat_input = QLineEdit()
        self.chat_input.setStyleSheet("border: 1px solid black;")
        self.chat_input.setPlaceholderText("Type your message to the AI DM...")
        self.chat_input.returnPressed.connect(self._on_send_message)

        right_layout.addWidget(self.rag_tabs)
        right_layout.addWidget(self.chat_history)
        right_layout.addWidget(self.chat_input)

        # Add layouts to main layout
        main_layout.addWidget(self.map_label, 7) # 70% of the width
        main_layout.addLayout(right_layout, 3) # 30% of the width

        self._create_menu_bar()

    def _on_send_message(self):
        user_message = self.chat_input.text()
        if user_message:
            self.chat_history.append(f"You: {user_message}")
            # Echo AI response
            self.chat_history.append(f"AI: {user_message}")
            self.chat_input.clear()

    def _open_map_dialog(self):
        file_name, _ = QFileDialog.getOpenFileName(self, "Open Map", "", "Image Files (*.png *.jpg *.jpeg)")
        if file_name:
            self._load_map(file_name)

    def _load_map(self, file_path):
        source_pixmap = QPixmap(file_path)
        if source_pixmap.isNull():
            return

        # Create a new pixmap to draw on
        target_pixmap = QPixmap(source_pixmap.size())
        target_pixmap.fill(Qt.GlobalColor.transparent)

        painter = QPainter(target_pixmap)

        # Draw the source map image
        painter.drawPixmap(0, 0, source_pixmap)

        # Draw the grid
        pen = QPen(QColor(128, 128, 128, 150))
        pen.setWidth(1)
        painter.setPen(pen)

        width = target_pixmap.width()
        height = target_pixmap.height()
        cell_width = width / self.cols
        cell_height = height / self.rows

        for i in range(1, self.cols):
            x = int(i * cell_width)
            painter.drawLine(x, 0, x, height)
        for i in range(1, self.rows):
            y = int(i * cell_height)
            painter.drawLine(0, y, width, y)

        # Draw numbers
        font = QFont()
        font.setPointSize(10)
        painter.setFont(font)
        pen.setColor(QColor(255, 255, 255, 180))
        painter.setPen(pen)
        for r in range(self.rows):
            for c in range(self.cols):
                cell_number = r * self.cols + c
                rect_x = int(c * cell_width)
                rect_y = int(r * cell_height)
                painter.drawText(rect_x + 2, rect_y + 12, f"{cell_number}")

        painter.end()

        self.map_label.setPixmap(target_pixmap.scaled(self.map_label.size(), Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation))

    def _create_menu_bar(self):
        menu_bar = self.menuBar()
        # File Menu
        file_menu = menu_bar.addMenu("File")
        file_menu.addAction("New Game")
        file_menu.addAction("Open Map", self._open_map_dialog)
        file_menu.addAction("Load Game")
        file_menu.addAction("Save Game")
        file_menu.addSeparator()
        file_menu.addAction("Exit", self.close)

        # Edit Menu
        edit_menu = menu_bar.addMenu("Edit")
        edit_menu.addAction("Preferences")

        # View Menu
        view_menu = menu_bar.addMenu("View")
        view_menu.addAction("Toggle Fullscreen")

        # Help Menu
        help_menu = menu_bar.addMenu("Help")
        help_menu.addAction("About")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
