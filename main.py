import sys
import datetime
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QPushButton, QLabel, QRadioButton, QButtonGroup, QSpinBox, 
    QTimeEdit, QDateEdit, QStackedWidget, QGroupBox, QMessageBox,
    QFormLayout
)
from PySide6.QtCore import Qt, QTimer, QTime, QDate, QDateTime
from PySide6.QtGui import QFont

from shutdown_manager import ShutdownManager
import style_sheets

class AutoShutdownApp(QMainWindow):
    """
    自动关机工具 v2.3
    优化内容：结构化调整按钮（放弃自定义箭头）、输入组件比例调优、全局字体稳固。
    """
    def __init__(self):
        super().__init__()
        self.manager = ShutdownManager()
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_countdown)
        self.remaining_seconds = 0
        
        self.init_ui()
        self.setup_styles()
        self.validate_input() 

    def init_ui(self):
        self.setWindowTitle("Windows 自动关机工具 v2.3")
        self.setFixedSize(520, 540) # 略微增加宽度以适应更大的调整按钮
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(25, 25, 25, 25)
        main_layout.setSpacing(20)

        # 1. 模式选择
        mode_group = QGroupBox("选择关机模式")
        mode_layout = QHBoxLayout(mode_group)
        self.radio_countdown = QRadioButton("倒计时关机")
        self.radio_specific = QRadioButton("指定日期时间")
        self.radio_countdown.setChecked(True)
        
        self.mode_button_group = QButtonGroup(self)
        self.mode_button_group.addButton(self.radio_countdown, 0)
        self.mode_button_group.addButton(self.radio_specific, 1)
        self.mode_button_group.idClicked.connect(self.switch_mode)
        
        mode_layout.addWidget(self.radio_countdown)
        mode_layout.addWidget(self.radio_specific)
        main_layout.addWidget(mode_group)

        # 2. 参数设置层
        self.stacked_params = QStackedWidget()
        
        # --- 倒计时参数页 ---
        self.countdown_page = QWidget()
        countdown_layout = QHBoxLayout(self.countdown_page)
        self.spin_value = QSpinBox()
        self.spin_value.setRange(1, 99999)
        self.spin_value.setValue(60)
        self.spin_value.setMinimumWidth(180) # 适应 38px 的按钮宽度
        self.spin_value.valueChanged.connect(self.validate_input)
        
        self.radio_min = QRadioButton("分钟")
        self.radio_hour = QRadioButton("小时")
        self.radio_min.setChecked(True)
        self.radio_min.toggled.connect(self.validate_input)
        self.radio_hour.toggled.connect(self.validate_input)
        
        countdown_layout.addWidget(QLabel("关机时长:"))
        countdown_layout.addWidget(self.spin_value)
        countdown_layout.addWidget(self.radio_min)
        countdown_layout.addWidget(self.radio_hour)
        self.stacked_params.addWidget(self.countdown_page)
        
        # --- 指定日期时间参数页 ---
        self.specific_page = QWidget()
        specific_layout = QVBoxLayout(self.specific_page)
        form_layout = QFormLayout()
        form_layout.setLabelAlignment(Qt.AlignmentFlag.AlignRight)
        form_layout.setFieldGrowthPolicy(QFormLayout.FieldGrowthPolicy.AllNonFixedFieldsGrow)
        form_layout.setSpacing(15)
        
        self.date_edit = QDateEdit()
        self.date_edit.setCalendarPopup(True)
        self.date_edit.setMinimumWidth(300) # 进一步加宽
        self.date_edit.setDate(QDate.currentDate())
        self.date_edit.setDisplayFormat("yyyy-MM-dd (ddd)")
        self.date_edit.dateChanged.connect(self.validate_input)
        
        self.time_edit = QTimeEdit()
        self.time_edit.setMinimumWidth(300)
        self.time_edit.setDisplayFormat("HH:mm:ss")
        self.time_edit.setTime(QTime.currentTime().addSecs(3600))
        self.time_edit.timeChanged.connect(self.validate_input)
        
        form_layout.addRow("执行日期:", self.date_edit)
        form_layout.addRow("精确时间:", self.time_edit)
        
        self.warning_label = QLabel("")
        self.warning_label.setObjectName("warningLabel")
        self.warning_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        specific_layout.addLayout(form_layout)
        specific_layout.addWidget(self.warning_label)
        self.stacked_params.addWidget(self.specific_page)
        
        main_layout.addWidget(self.stacked_params)

        # 3. 状态显示
        self.status_group = QGroupBox("执行状态")
        status_layout = QVBoxLayout(self.status_group)
        self.status_label = QLabel("准备就绪")
        self.status_label.setObjectName("statusLabel")
        self.status_label.setWordWrap(True)
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        status_layout.addWidget(self.status_label)
        main_layout.addWidget(self.status_group)

        # 4. 操作按钮
        button_layout = QHBoxLayout()
        self.btn_shutdown = QPushButton("立即开启关机计划")
        self.btn_cancel = QPushButton("取消当前任务")
        self.btn_cancel.setObjectName("cancelButton")
        self.btn_cancel.setEnabled(False)
        
        self.btn_shutdown.clicked.connect(self.start_shutdown)
        self.btn_cancel.clicked.connect(self.stop_shutdown)
        
        button_layout.addWidget(self.btn_shutdown)
        button_layout.addWidget(self.btn_cancel)
        main_layout.addLayout(button_layout)

    def setup_styles(self):
        self.setStyleSheet(style_sheets.MAIN_STYLE)

    def switch_mode(self, mode_id):
        self.stacked_params.setCurrentIndex(mode_id)
        self.validate_input()

    def validate_input(self):
        if self.radio_countdown.isChecked():
            val = self.spin_value.value()
            secs = val * 3600 if self.radio_hour.isChecked() else val * 60
            eta = datetime.datetime.now() + datetime.timedelta(seconds=secs)
            self.warning_label.setText("")
            self.btn_shutdown.setEnabled(True)
            self.status_label.setText(f"预览：系统将于 {eta.strftime('%Y-%m-%d %H:%M:%S')} 自动关机")
        else:
            qdate = self.date_edit.date()
            qtime = self.time_edit.time()
            target_dt = datetime.datetime(
                qdate.year(), qdate.month(), qdate.day(),
                qtime.hour(), qtime.minute(), qtime.second()
            )
            now = datetime.datetime.now()
            
            if target_dt <= now:
                self.warning_label.setText("⚠️ 选择的时间已过期")
                self.btn_shutdown.setEnabled(False)
                self.status_label.setText("当前设定无效")
            else:
                self.warning_label.setText("")
                self.btn_shutdown.setEnabled(True)
                self.status_label.setText(f"预览：系统将于 {target_dt.strftime('%Y-%m-%d %H:%M:%S')} 自动关机")

    def start_shutdown(self):
        if self.radio_countdown.isChecked():
            val = self.spin_value.value()
            self.remaining_seconds = val * 3600 if self.radio_hour.isChecked() else val * 60
        else:
            qdate = self.date_edit.date()
            qtime = self.time_edit.time()
            target_dt = datetime.datetime(
                qdate.year(), qdate.month(), qdate.day(),
                qtime.hour(), qtime.minute(), qtime.second()
            )
            self.remaining_seconds = self.manager.calculate_seconds_to_datetime(target_dt)

        if self.remaining_seconds <= 0:
            QMessageBox.warning(self, "错误", "目标时间必须晚于当前时间")
            return

        success = self.manager.schedule_shutdown(self.remaining_seconds)
        if success:
            self.timer.start(1000)
            self.btn_shutdown.setEnabled(False)
            self.btn_cancel.setEnabled(True)
            self.update_countdown_label()
            self.stacked_params.setEnabled(False)
            self.mode_button_group.buttons()[0].setEnabled(False)
            self.mode_button_group.buttons()[1].setEnabled(False)
        else:
            QMessageBox.critical(self, "失败", "执行关机命令失败，请检查权限。")

    def stop_shutdown(self):
        if self.manager.cancel_shutdown():
            self.timer.stop()
            self.remaining_seconds = 0
            self.status_label.setText("任务已成功取消")
            self.btn_shutdown.setEnabled(True)
            self.btn_cancel.setEnabled(False)
            self.stacked_params.setEnabled(True)
            self.mode_button_group.buttons()[0].setEnabled(True)
            self.mode_button_group.buttons()[1].setEnabled(True)
            self.validate_input()
        else:
            QMessageBox.critical(self, "失败", "取消关机失败。")

    def update_countdown(self):
        if self.remaining_seconds > 0:
            self.remaining_seconds -= 1
            self.update_countdown_label()
        else:
            self.timer.stop()
            self.status_label.setText("系统正在关机...")

    def update_countdown_label(self):
        hours = self.remaining_seconds // 3600
        minutes = (self.remaining_seconds % 3600) // 60
        seconds = self.remaining_seconds % 60
        time_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}"
        
        eta = datetime.datetime.now() + datetime.timedelta(seconds=self.remaining_seconds)
        self.status_label.setText(
            f"距离关机还有: {time_str}\n"
            f"精确关机时刻: {eta.strftime('%Y-%m-%d %H:%M:%S')}"
        )

def main():
    app = QApplication(sys.argv)
    
    # 手动指定全局字体，解决潜在的 QFont 指针错误或默认字号问题
    font = QFont("Segoe UI", 10)
    app.setFont(font)
    
    window = AutoShutdownApp()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
