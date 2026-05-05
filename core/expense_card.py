from PyQt5.QtWidgets import QFrame, QLabel, QPushButton, QHBoxLayout, QVBoxLayout
from PyQt5.QtCore import Qt, pyqtSignal
from core.config import get_text, get_category_label, CATEGORIES


class ExpenseCard(QFrame):
    delete_requested = pyqtSignal(int)

    def __init__(self, expense_data, current_language, parent=None):
        super().__init__(parent)
        self.expense_data = expense_data
        self.current_language = current_language
        self.setup_ui()

    def get_category(self, cat_id):
        for c in CATEGORIES:
            if c["id"] == cat_id:
                return c
        return CATEGORIES[-1]

    def setup_ui(self):
        self.setStyleSheet("""
            ExpenseCard {
                background-color: #1C1C1E;
                border: 1px solid rgba(255, 255, 255, 0.03);
                border-radius: 16px;
                padding: 4px;
            }
        """)
        self.setFixedHeight(72)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(14, 10, 14, 10)
        layout.setSpacing(12)

        cat = self.get_category(self.expense_data["category"])

        icon_label = QLabel(cat["icon"])
        icon_label.setFixedSize(42, 42)
        icon_label.setAlignment(Qt.AlignCenter)
        icon_label.setStyleSheet(f"""
            background-color: {cat['color']}28;
            border-radius: 13px;
            font-size: 18px;
        """)
        layout.addWidget(icon_label)

        info_layout = QVBoxLayout()
        info_layout.setSpacing(2)

        title_label = QLabel(self.expense_data["title"])
        title_label.setStyleSheet("font-size: 14px; font-weight: bold; color: #ffffff; border: none; background: transparent;")

        details_label = QLabel(f"{get_category_label(cat['id'], self.current_language)} - {self.expense_data['date']}")
        details_label.setStyleSheet("font-size: 11px; color: rgba(255, 255, 255, 0.3); border: none; background: transparent;")

        info_layout.addWidget(title_label)
        info_layout.addWidget(details_label)
        layout.addLayout(info_layout, 1)

        amount = self.expense_data["amount"]
        amount_label = QLabel(f"{amount:,.0f} {get_text(self.current_language, 'currency_short')}")
        amount_label.setStyleSheet("font-size: 15px; font-weight: bold; color: #FF6961; border: none; background: transparent;")
        amount_label.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        layout.addWidget(amount_label)

        delete_btn = QPushButton("✕")
        delete_btn.setFixedSize(32, 32)
        delete_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: rgba(255, 255, 255, 0.15);
                font-size: 14px;
                border-radius: 16px;
                border: none;
            }
            QPushButton:hover {
                background-color: rgba(255, 59, 48, 0.15);
                color: #FF3B30;
            }
        """)
        delete_btn.clicked.connect(lambda: self.delete_requested.emit(self.expense_data["id"]))
        layout.addWidget(delete_btn)
