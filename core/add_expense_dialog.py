from PyQt5.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QComboBox,
    QPushButton, QMessageBox
)
from PyQt5.QtCore import Qt

from core.config import get_text, CATEGORIES, get_category_label

class AddExpenseDialog(QDialog):
    def __init__(self, parent=None, current_language="ar"):
        super().__init__(parent)
        self.current_language = current_language

        self.setWindowTitle(get_text(self.current_language, "add_expense_window_title"))
        self.setFixedWidth(380)
        self.setStyleSheet("""
            QDialog {
                background-color: #2A2A3E;
                border-radius: 24px;
            }
        """)
        self.setLayoutDirection(Qt.RightToLeft)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(14)

        title = QLabel(get_text(self.current_language, "add_expense_dialog_title"))
        title.setStyleSheet("font-size: 18px; font-weight: bold; color: #ffffff;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        layout.addSpacing(6)

        desc_label = QLabel(get_text(self.current_language, "expense_description"))
        desc_label.setStyleSheet("font-size: 12px; color: rgba(255, 255, 255, 0.5); font-weight: bold;")
        layout.addWidget(desc_label)

        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText(get_text(self.current_language, "expense_description_placeholder"))
        layout.addWidget(self.title_input)

        amount_label = QLabel(f"{get_text(self.current_language, 'amount_label_dialog')} ({get_text(self.current_language, 'currency_short')}):")
        amount_label.setStyleSheet("font-size: 12px; color: rgba(255, 255, 255, 0.5); font-weight: bold;")
        layout.addWidget(amount_label)

        self.amount_input = QLineEdit()
        layout.addWidget(self.amount_input)

        cat_label = QLabel(get_text(self.current_language, "category_label"))
        cat_label.setStyleSheet("font-size: 12px; color: rgba(255, 255, 255, 0.5); font-weight: bold;")
        layout.addWidget(cat_label)

        self.category_combo = QComboBox()
        if self.current_language == "en":
            self.category_combo.setLayoutDirection(Qt.LeftToRight)
            self.category_combo.view().setLayoutDirection(Qt.LeftToRight)
            item_align = Qt.AlignLeft | Qt.AlignVCenter
        else:
            self.category_combo.setLayoutDirection(Qt.RightToLeft)
            self.category_combo.view().setLayoutDirection(Qt.RightToLeft)
            item_align = Qt.AlignRight | Qt.AlignVCenter

        for cat in CATEGORIES:
            if self.current_language == "en":
                text = f"{get_category_label(cat['id'], self.current_language)} {cat['icon']}"
            else:
                text = f"{cat['icon']} {get_category_label(cat['id'], self.current_language)}"

            self.category_combo.addItem(text, cat['id'])
            index = self.category_combo.count() - 1
            self.category_combo.setItemData(index, item_align, Qt.TextAlignmentRole)

        layout.addWidget(self.category_combo)

        layout.addSpacing(10)

        btn_layout = QHBoxLayout()

        cancel_btn = QPushButton(get_text(self.current_language, "cancel_button"))
        cancel_btn.setStyleSheet("""
                    QPushButton {
                        background-color: rgba(255, 255, 255, 0.08);
                        color: rgba(255, 255, 255, 0.6);
                        font-size: 14px;
                        font-weight: bold;
                        padding: 13px 20px;
                        border-radius: 14px;
                    }
                    QPushButton:hover {
                        background-color: rgba(255, 255, 255, 0.12);
                    }
                """)
        cancel_btn.clicked.connect(self.reject)

        add_btn = QPushButton(get_text(self.current_language, "add_expense_button"))
        add_btn.setStyleSheet("""
            QPushButton {
                background-color: #FF3B30;
                color: #ffffff;
                font-size: 14px;
                font-weight: bold;
                padding: 13px 20px;
                border-radius: 14px;
            }
            QPushButton:hover {
                background-color: #FF6961;
            }
        """)
        add_btn.clicked.connect(self.validate_and_accept)

        btn_layout.addWidget(cancel_btn)
        btn_layout.addWidget(add_btn)
        layout.addLayout(btn_layout)

    def validate_and_accept(self):
        title = self.title_input.text().strip()
        amount_text = self.amount_input.text().strip()

        if not title:
            QMessageBox.warning(
                self,
                get_text(self.current_language, "error_title"),
                get_text(self.current_language, "enter_expense_description_error")
            )
            return

        if not amount_text:
            QMessageBox.warning(
                self,
                get_text(self.current_language, "error_title"),
                get_text(self.current_language, "enter_amount_error")
            )
            return

        try:
            amount = float(amount_text)
            if amount <= 0:
                raise ValueError
        except ValueError:
            QMessageBox.warning(
                self,
                get_text(self.current_language, "error_title"),
                get_text(self.current_language, "invalid_amount_error")
            )
            return

        self.accept()

    def get_data(self):
        return {
            "title": self.title_input.text().strip(),
            "amount": float(self.amount_input.text().strip()),
            "category": self.category_combo.currentData(),
        }
