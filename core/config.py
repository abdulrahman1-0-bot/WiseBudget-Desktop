from PyQt5.QtCore import Qt

CATEGORIES = [
    {"id": "food",          "label": "طعام وشراب",  "icon": "🍽️",  "color": "#FF9F43"},
    {"id": "transport",     "label": "مواصلات",      "icon": "🚗",  "color": "#636E72"},
    {"id": "bills",         "label": "فواتير",       "icon": "⚡",  "color": "#E17055"},
    {"id": "shopping",      "label": "تسوّق",        "icon": "🛍️",  "color": "#E056A0"},
    {"id": "entertainment", "label": "ترفيه",        "icon": "🎮",  "color": "#6C5CE7"},
    {"id": "health",        "label": "صحة",          "icon": "💊",  "color": "#00B894"},
    {"id": "education",     "label": "تعليم",        "icon": "📚",  "color": "#0984E3"},
    {"id": "other",         "label": "أخرى",         "icon": "📌",  "color": "#B2BEC3"},
]

MONTHS_AR = [
    "يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو",
    "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"
]

MONTHS_EN = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]

CATEGORIES_I18N = {
    "food": {"ar": "طعام وشراب", "en": "Food & Drinks"},
    "transport": {"ar": "مواصلات", "en": "Transport"},
    "bills": {"ar": "فواتير", "en": "Bills"},
    "shopping": {"ar": "تسوّق", "en": "Shopping"},
    "entertainment": {"ar": "ترفيه", "en": "Entertainment"},
    "health": {"ar": "صحة", "en": "Health"},
    "education": {"ar": "تعليم", "en": "Education"},
    "other": {"ar": "أخرى", "en": "Other"},
}

TRANSLATIONS = {
    "home": {
        "ar": "🏠 الرئيسية",
        "en": "🏠 Home"
    },
    "stats": {
        "ar": "📊 التقرير",
        "en": "📊 Report"
    },
    "about": {
        "ar": "ℹ️ عن التطبيق",
        "en": "ℹ️ About App"
    },
    "app_title": {
        "ar": "💰 حساب المصروف الشهري",
        "en": "💰 Monthly Expense Calculator"
    },
    "window_title": {
        "ar": "WiseBudget",
        "en": "WiseBudget"
    },
    "add_expense": {
        "ar": "➕ إضافة مصروف",
        "en": "➕ Add Expense"
    },
    "monthly_limit": {
        "ar": "🎯 الحد الشهري",
        "en": "🎯 Monthly Limit"
    },
    "about_main_title": {
        "ar": "حساب المصروف الشهري",
        "en": "Monthly Expense Calculator"
    },
    "about_subtitle": {
        "ar": "تطبيق لتنظيم ومتابعة المصروفات",
        "en": "An app for organizing and tracking expenses"
    },
    "currency_short": {
        "ar": "ر.س",
        "en": "SAR"
    },
    "tech_stack": {
        "ar": "تطبيق لتنظيم وتتبع مصروفاتك بسهولة",
        "en": "An app to track and manage your expenses easily"
    },
    "idea_title": {
        "ar": "فكرة التطبيق",
        "en": "App Idea"
    },
    "idea_text": {
        "ar": "تطبيق يساعدك على تنظيم مصروفاتك اليومية، حساب الإجمالي، وتنبيهك عند تجاوز الحد الشهري.",
        "en": "An app that helps you track daily expenses, calculate totals, and alert you when exceeding your monthly limit."
    },
    "problem_title": {
        "ar": "المشكلة",
        "en": "Problem"
    },
    "problem_text": {
        "ar": "كثير من المستخدمين لا يتابعون مصروفاتهم بشكل منتظم، مما يؤدي إلى فقدان السيطرة المالية.",
        "en": "Many users don't track their expenses regularly, leading to poor financial control."
    },
    "goals_title": {
        "ar": "أهداف المشروع",
        "en": "Project Goals"
    },
    "goals_list": {
        "ar": [
            "تتبع المصروفات اليومية بسهولة",
            "حساب إجمالي المصروفات تلقائيًا",
            "مقارنة المصروفات مع الحد الشهري",
            "تنبيه المستخدم عند تجاوز الحد",
            "عرض ملخص واضح للحالة المالية"
        ],
        "en": [
            "Track daily expenses easily",
            "Automatically calculate total expenses",
            "Compare spending with monthly limit",
            "Alert user when limit is exceeded",
            "Provide a clear financial overview"
        ]
    },
    "budget_title": {
        "ar": "الميزانية الشهرية",
        "en": "Monthly Budget"
    },
    "edit": {
        "ar": "تعديل",
        "en": "Edit"
    },
    "expenses_label": {
        "ar": "المصروفات",
        "en": "Expenses"
    },
    "limit_label": {
        "ar": "الحد",
        "en": "Limit"
    },
    "remaining_label": {
        "ar": "المتبقي",
        "en": "Remaining"
    },
    "over_label": {
        "ar": "تجاوز",
        "en": "Exceeded"
    },
    "used_label": {
        "ar": "مستخدم",
        "en": "used"
    },
    "limit_exceeded_alert": {
        "ar": "تنبيه: تجاوزت الحد الشهري بمقدار",
        "en": "Alert: You exceeded the monthly limit by"
    },
    "transactions_count": {
        "ar": "عدد العمليات",
        "en": "Transactions"
    },
    "max_expense": {
        "ar": "أعلى مصروف",
        "en": "Max Expense"
    },
    "daily_average": {
        "ar": "متوسط يومي",
        "en": "Daily Average"
    },
    "category_distribution": {
        "ar": "توزيع المصروفات",
        "en": "Expense Distribution"
    },
    "daily_expenses": {
        "ar": "المصروفات اليومية",
        "en": "Daily Expenses"
    },
    "no_expenses": {
        "ar": "📄\nلا توجد مصروفات بعد\nاضغط \"إضافة مصروف\" لإضافة أول مصروف",
        "en": "📄\nNo expenses yet\nClick \"Add Expense\" to add your first expense"
    },
    "monthly_report": {
        "ar": "التقرير الشهري",
        "en": "Monthly Report"
    },
    "total_expenses": {
        "ar": "إجمالي المصروفات",
        "en": "Total Expenses"
    },
    "consumption_rate": {
        "ar": "نسبة الاستهلاك",
        "en": "Consumption Rate"
    },
    "stats_alert_title": {
        "ar": "انتبـه: تجاوزت الحد",
        "en": "Warning: Limit Exceeded"
    },
    "stats_alert_line_1": {
        "ar": "لقد تجاوزت الحد الشهري المحدد",
        "en": "You have exceeded the monthly limit set"
    },
    "stats_alert_line_2": {
        "ar": "بمقدار",
        "en": "by"
    },
    "stats_alert_line_3": {
        "ar": "ننصحك بمراجعة مصروفاتك وتقليل الإنفاق غير الضروري.",
        "en": "We recommend reviewing your expenses and reducing unnecessary spending."
    },
    "expense_ranking": {
        "ar": "ترتيب الفئات",
        "en": "Expense Ranking"
    },
    "alert_title": {
        "ar": "⚠️ انتبه!",
        "en": "⚠️ Warning!"
    },
    "limit_exceeded_msg": {
        "ar": "لقد تجاوزت الحد الشهري بمقدار",
        "en": "You exceeded your monthly limit by"
    },
    "alert_near_title": {
        "ar": "⚡ انتبه",
        "en": "⚡ Notice"
    },
    "near_limit_msg": {
        "ar": "اقتربت من الحد الشهري - تبقى",
        "en": "You are close to your monthly limit - remaining"
    },
    "new_limit_exceeded_msg": {
        "ar": "مصروفاتك الحالية تتجاوز الحد الجديد بمقدار",
        "en": "Your current expenses exceed the new limit by"
    },
    "delete_confirm_title": {
        "ar": "تأكيد الحذف",
        "en": "Confirm Deletion"
    },
    "delete_confirm_message": {
        "ar": "هل أنت متأكد من حذف هذا المصروف؟",
        "en": "Are you sure you want to delete this expense?"
    },
    "add_expense_window_title": {
        "ar": "إضافة مصروف جديد",
        "en": "Add New Expense"
    },
    "add_expense_dialog_title": {
        "ar": "🪽 إضافة مصروف جديد",
        "en": "🪽 Add New Expense"
    },
    "expense_description": {
        "ar": "وصف المصروف:",
        "en": "Expense Description:"
    },
    "expense_description_placeholder": {
        "ar": "مثال: غداء مطعم",
        "en": "Example: Restaurant lunch"
    },
    "amount_label_dialog": {
        "ar": "المبلغ",
        "en": "Amount"
    },
    "category_label": {
        "ar": "الفئة:",
        "en": "Category:"
    },
    "error_title": {
        "ar": "خطأ",
        "en": "Error"
    },
    "enter_expense_description_error": {
        "ar": "الرجاء إدخال وصف المصروف",
        "en": "Please enter expense description"
    },
    "enter_amount_error": {
        "ar": "الرجاء إدخال المبلغ",
        "en": "Please enter amount"
    },
    "invalid_amount_error": {
        "ar": "الرجاء إدخال مبلغ صحيح أكبر من صفر",
        "en": "Please enter a valid amount greater than zero"
    },
    "add_expense_button": {
        "ar": "إضافة المصروف ✨",
        "en": "Add Expense ✨"
    },
    "cancel_button": {
        "ar": "إلغاء",
        "en": "Cancel"
    },
    "set_limit_title": {
        "ar": "تحديد الحد الشهري",
        "en": "Set Monthly Limit"
    },
    "set_limit_subtitle": {
        "ar": "حدد الميزانية القصوى للشهر",
        "en": "Set the maximum budget for the month"
    },
    "saudi_riyal_label": {
        "ar": "ريال سعودي",
        "en": "Saudi Riyal"
    },
    "confirm_limit_btn": {
        "ar": "✓ تأكيد الحد",
        "en": "✓ Confirm Limit"
    },
}

def get_text(lang, key):
    return TRANSLATIONS.get(key, {}).get(lang, key)


def get_month_name(lang, month_index):
    return MONTHS_AR[month_index] if lang == "ar" else MONTHS_EN[month_index]

def get_category_label(cat_id, lang):
    return CATEGORIES_I18N.get(cat_id, {}).get(lang, cat_id)

def get_layout_direction(lang):
    return Qt.RightToLeft if lang == "ar" else Qt.LeftToRight

DARK_STYLESHEET = """
QMainWindow, QWidget {
    background-color: #1E1E2E;
    color: #ffffff;
    font-family: "Segoe UI", "Arial", sans-serif;
}

QTabWidget::pane {
    border: none;
    background-color: #1E1E2E;
}

QTabBar::tab {
    background-color: #2A2A3E;
    color: rgba(255, 255, 255, 0.4);
    padding: 10px 20px;
    border: none;
    border-radius: 12px;
    margin: 2px;
    font-size: 13px;
    font-weight: bold;
    min-width: 90px;
}

QTabBar::tab:selected {
    background-color: #0A84FF;
    color: #ffffff;
}

QTabBar::tab:hover:!selected {
    background-color: #2C2C2E;
}

QScrollArea {
    border: none;
    background-color: transparent;
}

QScrollBar:vertical {
    background-color: transparent;
    width: 6px;
    margin: 0;
}

QScrollBar::handle:vertical {
    background-color: rgba(255, 255, 255, 0.1);
    border-radius: 3px;
    min-height: 30px;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0;
}

QLineEdit {
    background-color: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 14px;
    padding: 12px 16px;
    color: #ffffff;
    font-size: 14px;
}

QLineEdit:focus {
    border: 1px solid #0A84FF;
}

QLineEdit::placeholder {
    color: rgba(255, 255, 255, 0.2);
}

QComboBox {
    background-color: rgba(255, 255, 255, 0.05);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 14px;
    padding: 12px 16px;
    color: #ffffff;
    font-size: 14px;
    min-height: 20px;
}

QComboBox::drop-down {
    border: none;
    width: 30px;
}

QComboBox::down-arrow {
    image: none;
    border: none;
}

QComboBox QAbstractItemView {
    background-color: #2A2A3E;
    color: #ffffff;
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 10px;
    selection-background-color: #0A84FF;
    padding: 4px;
}

QPushButton {
    border: none;
    border-radius: 14px;
    padding: 12px 20px;
    font-size: 14px;
    font-weight: bold;
}

QPushButton:hover {
    opacity: 0.9;
}

QGroupBox {
    background-color: #2A2A3E;
    border: 1px solid rgba(255, 255, 255, 0.04);
    border-radius: 18px;
    padding: 18px;
    margin-top: 12px;
    font-size: 14px;
    font-weight: bold;
    color: #ffffff;
}

QGroupBox::title {
    subcontrol-origin: margin;
    subcontrol-position: top right;
    padding: 4px 12px;
    color: #ffffff;
}

QProgressBar {
    background-color: rgba(255, 255, 255, 0.05);
    border: none;
    border-radius: 3px;
    height: 6px;
    text-align: center;
}

QProgressBar::chunk {
    border-radius: 3px;
}

QMessageBox {
    background-color: #2A2A3E;
    color: #ffffff;
}

QMessageBox QPushButton {
    background-color: #0A84FF;
    color: #ffffff;
    min-width: 80px;
    padding: 8px 16px;
}
"""
