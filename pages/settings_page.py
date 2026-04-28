from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QPushButton, QRadioButton, QButtonGroup, QGroupBox,
    QFileDialog, QMessageBox, QSlider, QSpinBox, QFormLayout,
    QFrame, QScrollArea
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont

from database import DatabaseManager
from theme import ThemeManager


class SettingsPage(QWidget):
    theme_changed = pyqtSignal(str)
    font_size_changed = pyqtSignal(str)
    
    def __init__(self, db_manager: DatabaseManager, parent=None):
        super().__init__(parent)
        self.db_manager = db_manager
        self.init_ui()
        self.load_settings()
    
    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 32, 32, 32)
        layout.setSpacing(24)
        
        header_layout = QHBoxLayout()
        
        title_label = QLabel("设置")
        title_label.setObjectName("pageTitle")
        
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        layout.addLayout(header_layout)
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("border: none; background-color: transparent;")
        
        scroll_content = QFrame()
        scroll_content.setObjectName("contentWidget")
        scroll_layout = QVBoxLayout(scroll_content)
        scroll_layout.setContentsMargins(0, 0, 0, 0)
        scroll_layout.setSpacing(20)
        
        theme_group = QGroupBox("主题设置")
        theme_layout = QVBoxLayout(theme_group)
        theme_layout.setSpacing(16)
        
        self.theme_group = QButtonGroup(self)
        
        self.light_radio = QRadioButton("浅色主题")
        self.light_radio.setCursor(Qt.CursorShape.PointingHandCursor)
        self.theme_group.addButton(self.light_radio)
        
        self.dark_radio = QRadioButton("深色主题")
        self.dark_radio.setCursor(Qt.CursorShape.PointingHandCursor)
        self.theme_group.addButton(self.dark_radio)
        
        self.system_radio = QRadioButton("跟随系统")
        self.system_radio.setCursor(Qt.CursorShape.PointingHandCursor)
        self.theme_group.addButton(self.system_radio)
        
        theme_layout.addWidget(self.light_radio)
        theme_layout.addWidget(self.dark_radio)
        theme_layout.addWidget(self.system_radio)
        
        self.theme_group.buttonClicked.connect(self.on_theme_changed)
        
        scroll_layout.addWidget(theme_group)
        
        font_group = QGroupBox("字体设置")
        font_layout = QFormLayout(font_group)
        font_layout.setSpacing(16)
        
        self.font_size_group = QButtonGroup(self)
        
        self.small_radio = QRadioButton("小")
        self.font_size_group.addButton(self.small_radio)
        
        self.medium_radio = QRadioButton("中")
        self.font_size_group.addButton(self.medium_radio)
        
        self.large_radio = QRadioButton("大")
        self.font_size_group.addButton(self.large_radio)
        
        self.xlarge_radio = QRadioButton("特大")
        self.font_size_group.addButton(self.xlarge_radio)
        
        font_layout.addRow("字体大小：", self.small_radio)
        font_layout.addRow("", self.medium_radio)
        font_layout.addRow("", self.large_radio)
        font_layout.addRow("", self.xlarge_radio)
        
        self.font_size_group.buttonClicked.connect(self.on_font_size_changed)
        
        scroll_layout.addWidget(font_group)
        
        data_group = QGroupBox("数据管理")
        data_layout = QVBoxLayout(data_group)
        data_layout.setSpacing(16)
        
        export_btn = QPushButton("导出数据备份")
        export_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        export_btn.clicked.connect(self.export_data)
        
        import_btn = QPushButton("导入数据恢复")
        import_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        import_btn.clicked.connect(self.import_data)
        
        data_layout.addWidget(export_btn)
        data_layout.addWidget(import_btn)
        
        data_desc = QLabel("导出功能将创建当前数据库的完整备份，包括所有法律条文、案例、合同模板和收藏记录。\n导入功能将使用备份文件覆盖当前数据，请谨慎操作。")
        data_desc.setWordWrap(True)
        data_desc.setStyleSheet("color: #909399; font-size: 13px;")
        data_layout.addWidget(data_desc)
        
        scroll_layout.addWidget(data_group)
        
        about_group = QGroupBox("关于")
        about_layout = QVBoxLayout(about_group)
        about_layout.setSpacing(12)
        
        app_name_label = QLabel("法律助手")
        app_name_label.setStyleSheet("font-size: 18px; font-weight: 600;")
        
        version_label = QLabel("版本 1.0.0")
        version_label.setStyleSheet("color: #909399;")
        
        desc_label = QLabel("一款功能丰富的法律知识库桌面应用，集成法律法规查询、案例检索、合同模板等多种实用功能。")
        desc_label.setWordWrap(True)
        desc_label.setStyleSheet("color: #606266; line-height: 1.6;")
        
        about_layout.addWidget(app_name_label)
        about_layout.addWidget(version_label)
        about_layout.addWidget(desc_label)
        
        scroll_layout.addWidget(about_group)
        
        scroll_layout.addStretch()
        
        scroll.setWidget(scroll_content)
        layout.addWidget(scroll)
    
    def load_settings(self):
        theme = self.db_manager.get_setting("theme", "light")
        if theme == "dark":
            self.dark_radio.setChecked(True)
        elif theme == "system":
            self.system_radio.setChecked(True)
        else:
            self.light_radio.setChecked(True)
        
        font_size = self.db_manager.get_setting("font_size", "medium")
        if font_size == "small":
            self.small_radio.setChecked(True)
        elif font_size == "large":
            self.large_radio.setChecked(True)
        elif font_size == "xlarge":
            self.xlarge_radio.setChecked(True)
        else:
            self.medium_radio.setChecked(True)
    
    def on_theme_changed(self, button):
        theme = "light"
        if button == self.dark_radio:
            theme = "dark"
        elif button == self.system_radio:
            theme = "system"
        
        self.db_manager.set_setting("theme", theme)
        self.theme_changed.emit(theme)
    
    def on_font_size_changed(self, button):
        font_size = "medium"
        if button == self.small_radio:
            font_size = "small"
        elif button == self.large_radio:
            font_size = "large"
        elif button == self.xlarge_radio:
            font_size = "xlarge"
        
        self.db_manager.set_setting("font_size", font_size)
        self.font_size_changed.emit(font_size)
    
    def export_data(self):
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "导出数据备份",
            f"legal_assistant_backup_{__import__('datetime').datetime.now().strftime('%Y%m%d_%H%M%S')}.db",
            "数据库文件 (*.db);;所有文件 (*.*)"
        )
        
        if not file_path:
            return
        
        if self.db_manager.export_database(file_path):
            QMessageBox.information(self, "成功", f"数据已成功导出到：\n{file_path}")
        else:
            QMessageBox.critical(self, "错误", "导出失败，请检查目标路径是否可写。")
    
    def import_data(self):
        reply = QMessageBox.warning(
            self,
            "警告",
            "导入数据将覆盖当前所有数据！此操作不可撤销。\n\n确定要继续吗？",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply != QMessageBox.StandardButton.Yes:
            return
        
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "选择备份文件",
            "",
            "数据库文件 (*.db);;所有文件 (*.*)"
        )
        
        if not file_path:
            return
        
        if self.db_manager.import_database(file_path):
            QMessageBox.information(self, "成功", "数据导入成功！\n\n建议重启应用以确保所有更改生效。")
        else:
            QMessageBox.critical(self, "错误", "导入失败，请检查文件格式是否正确。")
    
    def refresh(self):
        self.load_settings()
