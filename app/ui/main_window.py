from PySide6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QPushButton, QLabel, QTabWidget
from app.services.suggest import SuggestService


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Planner-Linux")
        self.suggest_service = SuggestService()

        tabs = QTabWidget()
        dashboard = QWidget()
        dash_layout = QVBoxLayout(dashboard)

        self.suggest_label = QLabel("Нажмите Suggest next")
        suggest_btn = QPushButton("Suggest next")
        suggest_btn.clicked.connect(self.on_suggest)

        dash_layout.addWidget(self.suggest_label)
        dash_layout.addWidget(suggest_btn)

        tabs.addTab(dashboard, "Dashboard")
        self.setCentralWidget(tabs)

    def on_suggest(self):
        task, reasons = self.suggest_service.suggest_next()
        if not task:
            self.suggest_label.setText("; ".join(reasons))
        else:
            self.suggest_label.setText(f"{task.title}\n" + "\n".join(f"• {r}" for r in reasons))
