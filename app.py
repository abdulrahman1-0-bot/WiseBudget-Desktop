import sys
from core.database import Database
from core.config import (
    CATEGORIES,
    get_text,
    get_month_name,
    get_category_label,
    get_layout_direction,
    DARK_STYLESHEET
)
from core.expense_card import ExpenseCard
from core.ring_progress import RingProgress
from core.add_expense_dialog import AddExpenseDialog
from core.logic import (
    get_max_expense,
    get_daily_average,
    get_category_breakdown,
)

from datetime import date
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QLineEdit, QComboBox, QScrollArea,
    QFrame, QMessageBox, QDialog, QTabWidget, QProgressBar
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont


class SetLimitDialog(QDialog):
    def __init__(self, current_limit=2500, current_language="ar", parent=None):
        super().__init__(parent)
        self.current_language = current_language
        self.current_limit = current_limit
        self.setWindowTitle(get_text(self.current_language, "set_limit_title"))
        self.setFixedWidth(380)
        self.setStyleSheet("""
            QDialog {
                background-color: #2A2A3E;
                border-radius: 24px;
            }
        """)
        if self.current_language == "ar":
            self.setLayoutDirection(Qt.RightToLeft)
        else:
            self.setLayoutDirection(Qt.LeftToRight)
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(14)

        title = QLabel(get_text(self.current_language, "set_limit_title"))
        title.setStyleSheet("font-size: 18px; font-weight: bold; color: #ffffff;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        subtitle = QLabel(get_text(self.current_language, "set_limit_subtitle"))
        subtitle.setStyleSheet("font-size: 13px; color: rgba(255, 255, 255, 0.4);")
        subtitle.setAlignment(Qt.AlignCenter)
        layout.addWidget(subtitle)

        layout.addSpacing(6)

        self.limit_input = QLineEdit()
        self.limit_input.setText(str(int(self.current_limit)))
        self.limit_input.setAlignment(Qt.AlignCenter)
        self.limit_input.setStyleSheet("""
            QLineEdit {
                font-size: 28px;
                font-weight: bold;
                padding: 16px;
                border-radius: 16px;
                background-color: rgba(255, 255, 255, 0.05);
                border: 1px solid rgba(255, 255, 255, 0.1);
                color: #ffffff;
            }
            QLineEdit:focus {
                border: 1px solid #0A84FF;
            }
        """)
        layout.addWidget(self.limit_input)

        rial_label = QLabel(get_text(self.current_language, "saudi_riyal_label"))
        rial_label.setStyleSheet("font-size: 12px; color: rgba(255, 255, 255, 0.3);")
        rial_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(rial_label)

        quick_layout = QHBoxLayout()
        for val in [1000, 2000, 3000, 5000]:
            btn = QPushButton(f"{val:,}")
            btn.setStyleSheet("""
                QPushButton {
                    background-color: rgba(255, 255, 255, 0.05);
                    color: rgba(255, 255, 255, 0.4);
                    font-size: 13px;
                    font-weight: bold;
                    padding: 10px 8px;
                    border-radius: 12px;
                }
                QPushButton:hover {
                    background-color: rgba(10, 132, 255, 0.2);
                    color: #0A84FF;
                }
            """)
            btn.clicked.connect(lambda checked=False, v=val: self.limit_input.setText(str(v)))
            quick_layout.addWidget(btn)
        layout.addLayout(quick_layout)

        layout.addSpacing(10)

        confirm_btn = QPushButton(get_text(self.current_language, "confirm_limit_btn"))
        confirm_btn.setStyleSheet("""
            QPushButton {
                background-color: #0A84FF;
                color: #ffffff;
                font-size: 15px;
                font-weight: bold;
                padding: 14px 20px;
                border-radius: 16px;
            }
            QPushButton:hover {
                background-color: #0066CC;
            }
        """)
        confirm_btn.clicked.connect(self.validate_and_accept)
        layout.addWidget(confirm_btn)

    def validate_and_accept(self):
        try:
            val = float(self.limit_input.text().strip())
            if val <= 0:
                raise ValueError
            self.accept()
        except ValueError:
            QMessageBox.warning(
                self,
                get_text(self.current_language, "error_title"),
                get_text(self.current_language, "invalid_amount_error")
            )

    def get_limit(self):
        return float(self.limit_input.text().strip())


class StatCard(QFrame):
    def __init__(self, label, value, icon, color, suffix="", parent=None):
        super().__init__(parent)
        self.setStyleSheet("""
            QFrame {
                background-color: #2A2A3E;
                border: 1px solid rgba(255, 255, 255, 0.05);
                border-radius: 20px;
            }
        """)
        self.setFixedHeight(90)

        layout = QHBoxLayout(self)
        layout.setContentsMargins(20, 16, 20, 16)

        info = QVBoxLayout()
        info.setSpacing(4)

        lbl = QLabel(label)
        lbl.setStyleSheet("font-size: 12px; color: rgba(255, 255, 255, 0.4); font-weight: bold; border: none; background: transparent;")

        if suffix == "%":
            display_value = f"{value:,.0f}%"
        elif suffix == "":
            display_value = f"{value:,.0f}"
        else:
            display_value = f"{value:,.0f} {suffix}"

        val_lbl = QLabel(display_value)
        val_lbl.setStyleSheet(f"font-size: 24px; font-weight: bold; color: {color}; border: none; background: transparent;")

        info.addWidget(lbl)
        info.addWidget(val_lbl)
        layout.addLayout(info, 1)

        icon_lbl = QLabel(icon)
        icon_lbl.setStyleSheet("font-size: 32px; border: none; background: transparent;")
        icon_lbl.setAlignment(Qt.AlignCenter)
        layout.addWidget(icon_lbl)


class QuickStatCard(QFrame):
    def __init__(self, label, value, icon, color, is_currency=False, parent=None):
        super().__init__(parent)
        self.setStyleSheet("""
            QuickStatCard {
                background-color: #2A2A3E;
                border: 1px solid rgba(255, 255, 255, 0.04);
                border-radius: 18px;
            }
        """)
        self.setFixedHeight(80)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 12, 12, 12)
        layout.setAlignment(Qt.AlignCenter)
        layout.setSpacing(4)

        icon_lbl = QLabel(icon)
        icon_lbl.setAlignment(Qt.AlignCenter)
        icon_lbl.setStyleSheet("font-size: 16px; border: none; background: transparent;")
        layout.addWidget(icon_lbl)

        display_val = f"{value:,.0f}" if is_currency else str(value)
        val_lbl = QLabel(display_val)
        val_lbl.setAlignment(Qt.AlignCenter)
        val_lbl.setStyleSheet(f"font-size: 16px; font-weight: bold; color: {color}; border: none; background: transparent;")
        layout.addWidget(val_lbl)

        lbl = QLabel(label)
        lbl.setAlignment(Qt.AlignCenter)
        lbl.setStyleSheet("font-size: 10px; color: rgba(255, 255, 255, 0.35); border: none; background: transparent;")
        layout.addWidget(lbl)


class CategoryBar(QFrame):
    def __init__(self, cat, total, overall_total, current_language, parent=None):
        super().__init__(parent)
        self.current_language = current_language
        self.setStyleSheet("background: transparent; border: none;")

        pct = (total / overall_total * 100) if overall_total > 0 else 0

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 8)
        layout.setSpacing(4)

        top = QHBoxLayout()
        left = QHBoxLayout()
        left.setSpacing(8)

        icon_lbl = QLabel(cat["icon"])
        icon_lbl.setStyleSheet("font-size: 14px; border: none; background: transparent;")
        left.addWidget(icon_lbl)

        name_lbl = QLabel(get_category_label(cat["id"], self.current_language))
        name_lbl.setStyleSheet("font-size: 13px; font-weight: bold; color: #ffffff; border: none; background: transparent;")
        left.addWidget(name_lbl)

        right = QHBoxLayout()
        right.setSpacing(8)

        pct_lbl = QLabel(f"{pct:.0f}%")
        pct_lbl.setStyleSheet("font-size: 11px; color: rgba(255, 255, 255, 0.35); border: none; background: transparent;")
        right.addWidget(pct_lbl)

        amt_lbl = QLabel(f"{total:,.0f} {get_text(self.current_language, 'currency_short')}")
        amt_lbl.setStyleSheet(f"font-size: 13px; font-weight: bold; color: #ffffff; border: none; background: transparent;")
        right.addWidget(amt_lbl)

        top.addLayout(left)
        top.addStretch()
        top.addLayout(right)
        layout.addLayout(top)

        progress = QProgressBar()
        progress.setRange(0, 100)
        progress.setValue(int(pct))
        progress.setTextVisible(False)
        progress.setFixedHeight(4)
        progress.setStyleSheet(f"""
            QProgressBar {{
                background-color: rgba(255, 255, 255, 0.05);
                border: none;
                border-radius: 2px;
            }}
            QProgressBar::chunk {{
                background-color: {cat['color']};
                border-radius: 2px;
            }}
        """)
        layout.addWidget(progress)


class ExpenseCalculator(QMainWindow):
    def __init__(self):
        super().__init__()
        self.db = Database()
        self.monthly_limit = float(self.db.get_setting("monthly_limit") or 2500)
        self.current_language = self.db.get_setting("language") or "ar"
        self.setWindowTitle(get_text(self.current_language, "window_title"))
        self.setMinimumSize(430, 700)
        self.resize(430, 780)
        self.setLayoutDirection(get_layout_direction(self.current_language))
        self.setup_ui()
        self.refresh_data()

    def build_header(self):
        header = QWidget()
        header.setStyleSheet("background-color: #1E1E2E;")
        header_layout = QVBoxLayout(header)
        header_layout.setContentsMargins(18, 14, 18, 10)

        title_row = QHBoxLayout()
        title_label = QLabel(get_text(self.current_language, "app_title"))
        title_label.setStyleSheet("font-size: 20px; font-weight: bold; color: #ffffff;")
        title_row.addWidget(title_label)
        title_row.addStretch()

        self.lang_combo = QComboBox()
        self.lang_combo.addItem("العربية", "ar")
        self.lang_combo.addItem("English", "en")

        if self.current_language == "ar":
            self.lang_combo.setCurrentIndex(0)
        else:
            self.lang_combo.setCurrentIndex(1)

        self.lang_combo.currentIndexChanged.connect(self.change_language)
        title_row.addWidget(self.lang_combo)

        month_label = QLabel(f"{get_month_name(self.current_language, date.today().month - 1)}")
        month_label.setStyleSheet("font-size: 12px; color: rgba(255, 255, 255, 0.35);")
        title_row.addWidget(month_label)

        header_layout.addLayout(title_row)
        return header

    def setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        header = self.build_header()
        main_layout.addWidget(header)

        self.tabs = QTabWidget()
        self.tabs.setLayoutDirection(Qt.RightToLeft)
        main_layout.addWidget(self.tabs, 1)

        self.home_tab = self.create_home_tab()
        self.tabs.addTab(self.home_tab, get_text(self.current_language, "home"))

        self.stats_tab = self.create_stats_tab()
        self.tabs.addTab(self.stats_tab, get_text(self.current_language, "stats"))

        self.about_tab = self.create_about_tab()
        self.tabs.addTab(self.about_tab, get_text(self.current_language, "about"))

        self.tabs.currentChanged.connect(self.on_tab_changed)

    def create_scrollable(self):
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        container = QWidget()
        container.setStyleSheet("background-color: #1E1E2E;")
        layout = QVBoxLayout(container)
        layout.setContentsMargins(18, 12, 18, 20)
        layout.setSpacing(10)
        scroll.setWidget(container)
        return scroll, layout

    def create_home_tab(self):
        widget = QWidget()
        outer = QVBoxLayout(widget)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setSpacing(0)

        scroll, self.home_layout = self.create_scrollable()
        outer.addWidget(scroll, 1)

        btn_bar = QWidget()
        btn_bar.setStyleSheet("background-color: #1E1E2E;")
        btn_layout = QHBoxLayout(btn_bar)
        btn_layout.setContentsMargins(18, 10, 18, 14)
        btn_layout.setSpacing(10)

        add_btn = QPushButton(get_text(self.current_language, "add_expense"))
        add_btn.setStyleSheet("""
            QPushButton {
                background-color: #FF3B30;
                color: #ffffff;
                font-size: 15px;
                font-weight: bold;
                padding: 14px 20px;
                border-radius: 16px;
            }
            QPushButton:hover {
                background-color: #FF6961;
            }
        """)
        add_btn.clicked.connect(self.show_add_dialog)

        limit_btn = QPushButton(get_text(self.current_language, "monthly_limit"))
        limit_btn.setStyleSheet("""
            QPushButton {
                background-color: #0A84FF;
                color: #ffffff;
                font-size: 15px;
                font-weight: bold;
                padding: 14px 20px;
                border-radius: 16px;
            }
            QPushButton:hover {
                background-color: #0066CC;
            }
        """)
        limit_btn.clicked.connect(self.show_limit_dialog)
        btn_layout.addWidget(add_btn, 2)
        btn_layout.addWidget(limit_btn, 1)

        outer.addWidget(btn_bar)
        return widget

    def create_stats_tab(self):
        scroll, self.stats_layout = self.create_scrollable()
        return scroll

    def create_about_tab(self):
        scroll, layout = self.create_scrollable()

        about_frame = QFrame()
        about_frame.setStyleSheet("""
            QFrame {
                background-color: #2A2A3E;
                border: 1px solid rgba(255, 255, 255, 0.06);
                border-radius: 22px;
            }
        """)
        about_layout = QVBoxLayout(about_frame)
        about_layout.setContentsMargins(22, 24, 22, 24)
        about_layout.setSpacing(16)

        icon_title = QLabel("💰")
        icon_title.setAlignment(Qt.AlignCenter)
        icon_title.setStyleSheet("font-size: 40px; background: transparent; border: none;")
        about_layout.addWidget(icon_title)

        app_title = QLabel(get_text(self.current_language, "about_main_title"))
        app_title.setAlignment(Qt.AlignCenter)
        app_title.setStyleSheet("font-size: 20px; font-weight: bold; color: #ffffff; background: transparent; border: none;")
        about_layout.addWidget(app_title)

        app_sub = QLabel(get_text(self.current_language, "about_subtitle"))
        app_sub.setAlignment(Qt.AlignCenter)
        app_sub.setStyleSheet("font-size: 12px; color: rgba(255, 255, 255, 0.4); background: transparent; border: none;")
        about_layout.addWidget(app_sub)

        tech_lbl = QLabel(get_text(self.current_language, "tech_stack"))
        tech_lbl.setAlignment(Qt.AlignCenter)
        tech_lbl.setStyleSheet("font-size: 11px; color: #0A84FF; background: transparent; border: none; margin-top: 4px;")
        about_layout.addWidget(tech_lbl)

        about_layout.addSpacing(8)

        idea_frame = self._create_info_section(
            get_text(self.current_language, "idea_title"),
            "#0A84FF",
            get_text(self.current_language, "idea_text")
        )
        about_layout.addWidget(idea_frame)

        problem_frame = self._create_info_section(
            get_text(self.current_language, "problem_title"),
            "#FF9F43",
            get_text(self.current_language, "problem_text")
        )
        about_layout.addWidget(problem_frame)

        goals_frame = QFrame()
        goals_frame.setStyleSheet("""
            QFrame {
                background-color: rgba(255, 255, 255, 0.04);
                border-radius: 16px;
                border: none;
            }
        """)
        goals_layout = QVBoxLayout(goals_frame)
        goals_layout.setContentsMargins(16, 16, 16, 16)
        goals_layout.setSpacing(8)

        goals = get_text(self.current_language, "goals_list")
        goals_title = QLabel(get_text(self.current_language, "goals_title"))
        goals_title.setStyleSheet("font-size: 14px; font-weight: bold; color: #34C759; background: transparent; border: none;")
        goals_layout.addWidget(goals_title)

        for goal in goals:
            row = QHBoxLayout()
            row.setSpacing(10)
            check = QLabel("✓")
            check.setFixedWidth(22)
            check.setAlignment(Qt.AlignCenter)
            check.setStyleSheet("font-size: 11px; color: #34C759; font-weight: bold; background: rgba(52,199,89,0.15); border-radius: 7px; padding: 3px; border: none;")
            row.addWidget(check)
            text = QLabel(goal)
            text.setWordWrap(True)
            text.setStyleSheet("font-size: 13px; color: rgba(255, 255, 255, 0.65); background: transparent; border: none;")
            row.addWidget(text, 1)
            goals_layout.addLayout(row)

        about_layout.addWidget(goals_frame)

        layout.addWidget(about_frame)
        layout.addStretch()
        return scroll

    def _create_info_section(self, title, color, text):
        frame = QFrame()
        frame.setStyleSheet("""
            QFrame {
                background-color: rgba(255, 255, 255, 0.04);
                border-radius: 16px;
                border: none;
            }
        """)
        layout = QVBoxLayout(frame)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(8)

        title_lbl = QLabel(title)
        title_lbl.setStyleSheet(f"font-size: 14px; font-weight: bold; color: {color}; background: transparent; border: none;")
        layout.addWidget(title_lbl)

        text_lbl = QLabel(text)
        text_lbl.setWordWrap(True)
        text_lbl.setStyleSheet("font-size: 13px; color: rgba(255, 255, 255, 0.6); line-height: 1.8; background: transparent; border: none;")
        layout.addWidget(text_lbl)

        return frame

    def refresh_data(self):
        expenses = self.db.get_expenses()
        total = sum(e["amount"] for e in expenses)
        remaining = self.monthly_limit - total
        ratio = total / self.monthly_limit if self.monthly_limit > 0 else 0
        is_over = total > self.monthly_limit
        self.refresh_home(expenses, total, remaining, ratio, is_over)
        self.refresh_stats(expenses, total, remaining, ratio, is_over)

    def refresh_home(self, expenses, total, remaining, ratio, is_over):
        self._clear_layout(self.home_layout)

        budget_frame = QFrame()
        budget_frame.setStyleSheet("""
            QFrame {
                background-color: #2A2A3E;
                border: 1px solid rgba(255, 255, 255, 0.04);
                border-radius: 22px;
            }
        """)
        budget_layout = QVBoxLayout(budget_frame)
        budget_layout.setContentsMargins(20, 20, 20, 20)
        budget_layout.setSpacing(10)

        top_row = QHBoxLayout()
        budget_title = QLabel(get_text(self.current_language, "budget_title"))
        budget_title.setStyleSheet("font-size: 14px; font-weight: bold; color: rgba(255, 255, 255, 0.6); background: transparent; border: none;")
        top_row.addWidget(budget_title)
        top_row.addStretch()

        edit_btn = QPushButton(get_text(self.current_language, "edit"))
        edit_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(10, 132, 255, 0.15);
                color: #0A84FF;
                font-size: 11px;
                font-weight: bold;
                padding: 5px 12px;
                border-radius: 10px;
            }
            QPushButton:hover {
                background-color: rgba(10, 132, 255, 0.25);
            }
        """)
        edit_btn.clicked.connect(self.show_limit_dialog)
        top_row.addWidget(edit_btn)
        budget_layout.addLayout(top_row)

        center_row = QHBoxLayout()
        center_row.setSpacing(20)

        ring = RingProgress(
            ratio=min(ratio, 1.0),
            size=100,
            stroke=8,
            color="#FF3B30" if is_over else ("#FF9F43" if ratio > 0.9 else "#34C759")
        )
        center_row.addWidget(ring)

        info_v = QVBoxLayout()
        info_v.setSpacing(6)

        total_lbl = QLabel(
            f"{get_text(self.current_language, 'expenses_label')}: {total:,.0f} {get_text(self.current_language, 'currency_short')}"
        )
        total_lbl.setStyleSheet("font-size: 15px; font-weight: bold; color: #FF6961; background: transparent; border: none;")
        info_v.addWidget(total_lbl)

        limit_lbl = QLabel(
            f"{get_text(self.current_language, 'limit_label')}: {self.monthly_limit:,.0f} {get_text(self.current_language, 'currency_short')}"
        )
        limit_lbl.setStyleSheet("font-size: 13px; color: rgba(255, 255, 255, 0.4); background: transparent; border: none;")
        info_v.addWidget(limit_lbl)

        remain_color = "#34C759" if remaining >= 0 else "#FF3B30"
        remain_text = (
            f"{get_text(self.current_language, 'remaining_label')}: {remaining:,.0f} {get_text(self.current_language, 'currency_short')}"
            if remaining >= 0
            else f"{get_text(self.current_language, 'over_label')}: {abs(remaining):,.0f} {get_text(self.current_language, 'currency_short')}"
        )
        remain_lbl = QLabel(remain_text)
        remain_lbl.setStyleSheet(f"font-size: 14px; font-weight: bold; color: {remain_color}; background: transparent; border: none;")
        info_v.addWidget(remain_lbl)

        pct_lbl = QLabel(f"{min(ratio * 100, 999):,.0f}% {get_text(self.current_language, 'used_label')}")
        pct_lbl.setStyleSheet("font-size: 11px; color: rgba(255, 255, 255, 0.3); background: transparent; border: none;")
        info_v.addWidget(pct_lbl)

        center_row.addLayout(info_v, 1)
        budget_layout.addLayout(center_row)

        self.home_layout.addWidget(budget_frame)

        if is_over:
            alert = QFrame()
            alert.setStyleSheet("""
                QFrame {
                    background-color: rgba(255, 59, 48, 0.1);
                    border: 1px solid rgba(255, 59, 48, 0.2);
                    border-radius: 16px;
                }
            """)
            alert_layout = QHBoxLayout(alert)
            alert_layout.setContentsMargins(16, 12, 16, 12)
            alert_layout.setSpacing(10)

            warn_icon = QLabel("🚨")
            warn_text = QLabel(
                f"🚨 {get_text(self.current_language, 'limit_exceeded_alert')}: {abs(remaining):,.0f} {get_text(self.current_language, 'currency_short')}"
            )
            alert_layout.addWidget(warn_icon)
            warn_text.setWordWrap(True)
            warn_text.setStyleSheet("font-size: 13px; font-weight: bold; color: #FF3B30; background: transparent; border: none;")
            alert_layout.addWidget(warn_text, 1)

            self.home_layout.addWidget(alert)

        quick_row = QHBoxLayout()
        quick_row.setSpacing(10)

        max_exp = get_max_expense(expenses)
        avg_daily = get_daily_average(total, date.today().day)

        quick_row.addWidget(QuickStatCard(
            get_text(self.current_language, "transactions_count"),
            len(expenses), "📊", "#0A84FF", is_currency=False
        ))
        quick_row.addWidget(QuickStatCard(
            get_text(self.current_language, "max_expense"),
            max_exp, "⚠️", "#FF9F43", is_currency=True
        ))
        quick_row.addWidget(QuickStatCard(
            get_text(self.current_language, "daily_average"),
            avg_daily, "📊", "#5BD97E", is_currency=True
        ))

        self.home_layout.addLayout(quick_row)

        cat_data = get_category_breakdown(expenses, CATEGORIES)
        if cat_data:
            cat_frame = QFrame()
            cat_frame.setStyleSheet("""
                QFrame {
                    background-color: #2A2A3E;
                    border: 1px solid rgba(255, 255, 255, 0.04);
                    border-radius: 22px;
                }
            """)
            cat_layout = QVBoxLayout(cat_frame)
            cat_layout.setContentsMargins(18, 16, 18, 14)
            cat_layout.setSpacing(6)

            cat_title = QLabel(get_text(self.current_language, "category_distribution"))
            cat_title.setStyleSheet("font-size: 14px; font-weight: bold; color: #ffffff; background: transparent; border: none;")
            cat_layout.addWidget(cat_title)

            for cat, cat_total in cat_data:
                cat_layout.addWidget(CategoryBar(cat, cat_total, total, self.current_language))

            self.home_layout.addWidget(cat_frame)

        trans_header = QHBoxLayout()
        trans_title = QLabel(get_text(self.current_language, "daily_expenses"))
        trans_title.setStyleSheet("font-size: 14px; font-weight: bold; color: #ffffff;")
        trans_header.addWidget(trans_title)
        trans_header.addStretch()
        trans_date = QLabel(f"{get_month_name(self.current_language, date.today().month - 1)} {date.today().year}")
        trans_date.setStyleSheet("font-size: 11px; color: rgba(255, 255, 255, 0.35);")
        trans_header.addWidget(trans_date)
        self.home_layout.addLayout(trans_header)

        if not expenses:
            empty = QLabel(get_text(self.current_language, "no_expenses"))
            empty.setAlignment(Qt.AlignCenter)
            empty.setStyleSheet("font-size: 14px; color: rgba(255, 255, 255, 0.25); padding: 40px 20px;")
            self.home_layout.addWidget(empty)
        else:
            for exp in expenses:
                card = ExpenseCard(exp, self.current_language)
                card.delete_requested.connect(self.confirm_delete)
                self.home_layout.addWidget(card)

        self.home_layout.addStretch()

    def change_language(self, index):
        new_lang = self.lang_combo.currentData()

        if new_lang == self.current_language:
            return

        self.current_language = new_lang
        self.db.set_setting("language", new_lang)
        self.setLayoutDirection(get_layout_direction(new_lang))
        current_tab = self.tabs.currentIndex()
        self.centralWidget().deleteLater()
        self.setup_ui()
        self.refresh_data()
        self.tabs.setCurrentIndex(current_tab)

    def refresh_stats(self, expenses, total, remaining, ratio, is_over):
        self._clear_layout(self.stats_layout)

        title = QLabel(get_text(self.current_language, "monthly_report"))
        title.setStyleSheet("font-size: 20px; font-weight: bold; color: #ffffff;")
        self.stats_layout.addWidget(title)

        self.stats_layout.addWidget(
            StatCard(
                get_text(self.current_language, "monthly_limit"),
                self.monthly_limit, "🎯", "#0A84FF",
                suffix=get_text(self.current_language, "currency_short")
            )
        )
        self.stats_layout.addWidget(
            StatCard(
                get_text(self.current_language, "total_expenses"),
                total, "💸", "#FF6961",
                suffix=get_text(self.current_language, "currency_short")
            )
        )
        self.stats_layout.addWidget(
            StatCard(
                get_text(self.current_language, "remaining_label"),
                max(remaining, 0),
                "✅" if remaining >= 0 else "⛔",
                "#34C759" if remaining >= 0 else "#FF3B30",
                suffix=get_text(self.current_language, "currency_short")
            )
        )
        self.stats_layout.addWidget(
            StatCard(
                get_text(self.current_language, "consumption_rate"),
                min(ratio * 100, 999),
                "📊",
                "#FF3B30" if ratio > 1 else "#FF9F43",
                suffix="%"
            )
        )

        if is_over:
            alert = QFrame()
            alert.setStyleSheet("""
                QFrame {
                    background-color: rgba(255, 59, 48, 0.1);
                    border: 1px solid rgba(255, 59, 48, 0.2);
                    border-radius: 18px;
                }
            """)
            alert_layout = QVBoxLayout(alert)
            alert_layout.setContentsMargins(18, 16, 18, 16)

            warn_row = QHBoxLayout()
            warn_row.setSpacing(10)
            warn_icon = QLabel("🚨")
            warn_icon.setStyleSheet("font-size: 22px; background: transparent; border: none;")
            warn_row.addWidget(warn_icon)
            warn_title = QLabel(get_text(self.current_language, "stats_alert_title"))
            warn_title.setStyleSheet("font-size: 15px; font-weight: bold; color: #FF3B30; background: transparent; border: none;")
            warn_row.addWidget(warn_title)
            warn_row.addStretch()
            alert_layout.addLayout(warn_row)

            warn_text = QLabel(
                f"{get_text(self.current_language, 'stats_alert_line_1')} "
                f"({self.monthly_limit:,.0f} {get_text(self.current_language, 'currency_short')}) "
                f"{get_text(self.current_language, 'stats_alert_line_2')} "
                f"{abs(remaining):,.0f} {get_text(self.current_language, 'currency_short')}.\n"
                f"{get_text(self.current_language, 'stats_alert_line_3')}"
            )
            warn_text.setWordWrap(True)
            warn_text.setStyleSheet("font-size: 13px; color: rgba(255, 255, 255, 0.55); background: transparent; border: none;")
            alert_layout.addWidget(warn_text)
            self.stats_layout.addWidget(alert)

        cat_data = get_category_breakdown(expenses, CATEGORIES)
        if cat_data:
            rank_frame = QFrame()
            rank_frame.setStyleSheet("""
                QFrame {
                    background-color: #2A2A3E;
                    border: 1px solid rgba(255, 255, 255, 0.04);
                    border-radius: 20px;
                }
            """)
            rank_layout = QVBoxLayout(rank_frame)
            rank_layout.setContentsMargins(18, 16, 18, 14)
            rank_layout.setSpacing(0)

            rank_title = QLabel(get_text(self.current_language, "expense_ranking"))
            rank_title.setStyleSheet("font-size: 14px; font-weight: bold; color: #ffffff; background: transparent; border: none; margin-bottom: 10px;")
            rank_layout.addWidget(rank_title)

            for i, (cat, cat_total) in enumerate(cat_data):
                row_frame = QFrame()
                row_frame.setStyleSheet(f"""
                    QFrame {{
                        border-bottom: {'1px solid rgba(255, 255, 255, 0.04)' if i < len(cat_data) - 1 else 'none'};
                        background: transparent;
                    }}
                """)
                row_layout = QHBoxLayout(row_frame)
                row_layout.setContentsMargins(0, 11, 0, 11)
                row_layout.setSpacing(10)

                rank_num = QLabel(f"#{i + 1}")
                rank_num.setFixedWidth(22)
                rank_num.setAlignment(Qt.AlignCenter)
                rank_num.setStyleSheet("font-size: 11px; font-weight: bold; color: rgba(255, 255, 255, 0.25); background: transparent; border: none;")
                row_layout.addWidget(rank_num)

                icon_lbl = QLabel(cat["icon"])
                icon_lbl.setStyleSheet("font-size: 16px; background: transparent; border: none;")
                row_layout.addWidget(icon_lbl)

                name_lbl = QLabel(get_category_label(cat["id"], self.current_language))
                name_lbl.setStyleSheet("font-size: 13px; font-weight: bold; color: #ffffff; background: transparent; border: none;")
                row_layout.addWidget(name_lbl)

                row_layout.addStretch()

                amt_lbl = QLabel(f"{cat_total:,.0f} {get_text(self.current_language, 'currency_short')}")
                amt_lbl.setStyleSheet(f"font-size: 14px; font-weight: bold; color: {cat['color']}; background: transparent; border: none;")
                row_layout.addWidget(amt_lbl)

                rank_layout.addWidget(row_frame)

            self.stats_layout.addWidget(rank_frame)

        self.stats_layout.addStretch()

    def show_add_dialog(self):
        dialog = AddExpenseDialog(self, self.current_language)
        if dialog.exec_() == QDialog.Accepted:
            data = dialog.get_data()
            self.db.add_expense(data["title"], data["amount"], data["category"])

            expenses = self.db.get_expenses()
            new_total = sum(e["amount"] for e in expenses)

            if new_total > self.monthly_limit:
                over = new_total - self.monthly_limit
                QMessageBox.warning(
                    self,
                    get_text(self.current_language, "alert_title"),
                    f"{get_text(self.current_language, 'limit_exceeded_msg')} {over:,.0f} {get_text(self.current_language, 'currency_short')}"
                )
            elif new_total > self.monthly_limit * 0.9:
                left = self.monthly_limit - new_total
                QMessageBox.information(
                    self,
                    get_text(self.current_language, "alert_near_title"),
                    f"{get_text(self.current_language, 'near_limit_msg')} {left:,.0f} {get_text(self.current_language, 'currency_short')}"
                )

            self.refresh_data()

    def show_limit_dialog(self):
        dialog = SetLimitDialog(self.monthly_limit, self.current_language, self)
        if dialog.exec_() == QDialog.Accepted:
            self.monthly_limit = dialog.get_limit()
            self.db.set_setting("monthly_limit", str(self.monthly_limit))

        expenses = self.db.get_expenses()
        total = sum(e["amount"] for e in expenses)
        if total > self.monthly_limit:
            over = total - self.monthly_limit
            QMessageBox.warning(
                self,
                get_text(self.current_language, "alert_title"),
                f"{get_text(self.current_language, 'new_limit_exceeded_msg')} {over:,.0f} {get_text(self.current_language, 'currency_short')}"
            )

        self.refresh_data()

    def confirm_delete(self, expense_id):
        reply = QMessageBox.question(
            self,
            get_text(self.current_language, "delete_confirm_title"),
            get_text(self.current_language, "delete_confirm_message"),
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            self.db.delete_expense(expense_id)
            self.refresh_data()

    def on_tab_changed(self, index):
        self.refresh_data()

    def _clear_layout(self, layout):
        while layout.count():
            item = layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()
            elif item.layout():
                self._clear_layout(item.layout())

    def closeEvent(self, event):
        self.db.close()
        event.accept()


def main():
    app = QApplication(sys.argv)
    app.setLayoutDirection(Qt.RightToLeft)
    app.setStyleSheet(DARK_STYLESHEET)

    font = QFont("Segoe UI", 12)
    font.setStyleHint(QFont.SansSerif)
    app.setFont(font)

    window = ExpenseCalculator()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
