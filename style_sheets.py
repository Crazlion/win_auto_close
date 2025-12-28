"""
UI 样式定义，遵循 [base.md] 规范。
Version: 2.3 (Final Polish)
"""

COLOR_BG_MAIN = "#F8F9FA"
COLOR_PRIMARY = "#0078D7"
COLOR_PRIMARY_HOVER = "#005A9E"
COLOR_SECONDARY = "#E9ECEF"
COLOR_SECONDARY_HOVER = "#DEE2E6"
COLOR_TEXT_MAIN = "#212529"
COLOR_BORDER = "#CED4DA"
COLOR_INPUT_BG = "#FFFFFF"

MAIN_STYLE = f"""
QMainWindow {{
    background-color: {COLOR_BG_MAIN};
    font-size: 14px;
}}

QWidget {{
    color: {COLOR_TEXT_MAIN};
    font-family: "Segoe UI", "Microsoft YaHei", sans-serif;
    font-size: 14px;
}}

QPushButton {{
    background-color: {COLOR_PRIMARY};
    color: white;
    border: none;
    padding: 8px 16px;
    border-radius: 8px;
    font-size: 14px;
    font-weight: bold;
}}

QPushButton:hover {{
    background-color: {COLOR_PRIMARY_HOVER};
}}

QPushButton#cancelButton {{
    background-color: {COLOR_SECONDARY};
    color: {COLOR_TEXT_MAIN};
    font-size: 14px;
}}

QLineEdit, QSpinBox, QTimeEdit, QDateEdit {{
    background-color: {COLOR_INPUT_BG};
    border: 2px solid {COLOR_BORDER};
    padding: 6px;
    border-radius: 8px;
    min-height: 30px;
    font-size: 14px;
}}

QSpinBox::up-button, QTimeEdit::up-button, QDateEdit::up-button,
QSpinBox::down-button, QTimeEdit::down-button, QDateEdit::down-button {{
    width: 38px;
    background-color: {COLOR_SECONDARY};
    border-left: 1px solid {COLOR_BORDER};
    font-size: 14px; /* 显式设置字号 */
}}

QSpinBox::up-button {{
    border-top-right-radius: 6px;
}}

QSpinBox::down-button {{
    border-bottom-right-radius: 6px;
}}

QSpinBox::up-button:hover, QSpinBox::down-button:hover {{
    background-color: {COLOR_SECONDARY_HOVER};
}}

/* 明确设置箭头字号，防止报警 */
QSpinBox::up-arrow, QTimeEdit::up-arrow, QDateEdit::up-arrow,
QSpinBox::down-arrow, QTimeEdit::down-arrow, QDateEdit::down-arrow {{
    width: 12px;
    height: 12px;
}}

QLabel {{
    font-size: 14px;
}}

QLabel#statusLabel {{
    font-size: 18px;
    font-weight: bold;
    color: {COLOR_PRIMARY};
    background: transparent;
}}

QGroupBox {{
    border: 2px solid {COLOR_BORDER};
    border-radius: 10px;
    margin-top: 20px;
    padding-top: 25px;
    background-color: white;
    font-size: 14px;
    font-weight: bold;
}}

QGroupBox::title {{
    subcontrol-origin: margin;
    subcontrol-position: top left;
    left: 15px;
    padding: 0 5px 0 5px;
    font-size: 14px;
    font-weight: bold;
    color: {COLOR_PRIMARY};
}}
"""
