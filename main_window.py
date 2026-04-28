from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QStackedWidget, QFrame, QLabel, QSizePolicy,
    QSpacerItem
)
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QIcon, QFont, QAction

from database import DatabaseManager
from theme import ThemeManager
from pages.home_page import HomePage
from pages.laws_page import LawsPage
from pages.cases_page import CasesPage
from pages.contracts_page import ContractsPage
from pages.favorites_page import FavoritesPage
from pages.settings_page import SettingsPage


class SidebarButton(QPushButton):
    def __init__(self, text: str, icon_text: str = "", parent=None):
        super().__init__(parent)
        self.setObjectName("sidebarButton")
        self.setCheckable(True)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setMinimumHeight(48)
        
        layout = QHBoxLayout(self)
        layout.setContentsMargins(16, 8, 16, 8)
        layout.setSpacing(12)
        
        if icon_text:
            icon_label = QLabel(icon_text)
            icon_label.setStyleSheet("font-size: 20px;")
            layout.addWidget(icon_label)
        
        text_label = QLabel(text)
        layout.addWidget(text_label)
        layout.addStretch()


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        
        self.db_manager = DatabaseManager()
        
        self.setWindowTitle("法律助手")
        self.setMinimumSize(1200, 800)
        self.resize(1400, 900)
        
        self.current_theme = self.db_manager.get_setting("theme", "light")
        self.current_font_size = self.db_manager.get_setting("font_size", "medium")
        
        self.apply_theme()
        self.init_ui()
        self.init_menu_bar()
    
    def apply_theme(self):
        stylesheet = ThemeManager.get_stylesheet(self.current_theme)
        
        font_scale = ThemeManager.get_font_size_scale(self.current_font_size)
        base_font_size = 14
        scaled_size = int(base_font_size * font_scale)
        
        stylesheet = stylesheet.replace(
            'font-size: 14px;',
            f'font-size: {scaled_size}px;',
            1
        )
        
        self.setStyleSheet(stylesheet)
    
    def init_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        sidebar = QFrame()
        sidebar.setObjectName("sidebarWidget")
        sidebar.setFixedWidth(220)
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(0, 20, 0, 20)
        sidebar_layout.setSpacing(8)
        
        logo_layout = QHBoxLayout()
        logo_layout.setContentsMargins(20, 10, 20, 20)
        
        logo_icon = QLabel("⚖️")
        logo_icon.setStyleSheet("font-size: 28px;")
        
        logo_text = QLabel("法律助手")
        logo_text.setStyleSheet("font-size: 18px; font-weight: 600;")
        
        logo_layout.addWidget(logo_icon)
        logo_layout.addWidget(logo_text)
        logo_layout.addStretch()
        
        sidebar_layout.addLayout(logo_layout)
        
        self.nav_buttons = []
        
        self.home_btn = SidebarButton("首页", "🏠")
        self.home_btn.setChecked(True)
        self.home_btn.clicked.connect(lambda: self.navigate_to("home"))
        self.nav_buttons.append(self.home_btn)
        sidebar_layout.addWidget(self.home_btn)
        
        self.laws_btn = SidebarButton("法律查询", "📚")
        self.laws_btn.clicked.connect(lambda: self.navigate_to("laws"))
        self.nav_buttons.append(self.laws_btn)
        sidebar_layout.addWidget(self.laws_btn)
        
        self.cases_btn = SidebarButton("案例库", "⚖️")
        self.cases_btn.clicked.connect(lambda: self.navigate_to("cases"))
        self.nav_buttons.append(self.cases_btn)
        sidebar_layout.addWidget(self.cases_btn)
        
        self.contracts_btn = SidebarButton("合同模板", "📝")
        self.contracts_btn.clicked.connect(lambda: self.navigate_to("contracts"))
        self.nav_buttons.append(self.contracts_btn)
        sidebar_layout.addWidget(self.contracts_btn)
        
        self.favorites_btn = SidebarButton("收藏夹", "⭐")
        self.favorites_btn.clicked.connect(lambda: self.navigate_to("favorites"))
        self.nav_buttons.append(self.favorites_btn)
        sidebar_layout.addWidget(self.favorites_btn)
        
        sidebar_layout.addSpacing(20)
        
        self.settings_btn = SidebarButton("设置", "⚙️")
        self.settings_btn.clicked.connect(lambda: self.navigate_to("settings"))
        self.nav_buttons.append(self.settings_btn)
        sidebar_layout.addWidget(self.settings_btn)
        
        sidebar_layout.addStretch()
        
        version_label = QLabel("版本 1.0.0")
        version_label.setStyleSheet("color: #909399; font-size: 12px; padding: 0 20px;")
        sidebar_layout.addWidget(version_label)
        
        main_layout.addWidget(sidebar)
        
        self.stacked_widget = QStackedWidget()
        self.stacked_widget.setObjectName("contentWidget")
        
        self.home_page = HomePage(self.db_manager)
        self.home_page.navigate_to.connect(self.navigate_to)
        self.stacked_widget.addWidget(self.home_page)
        
        self.laws_page = LawsPage(self.db_manager)
        self.stacked_widget.addWidget(self.laws_page)
        
        self.cases_page = CasesPage(self.db_manager)
        self.stacked_widget.addWidget(self.cases_page)
        
        self.contracts_page = ContractsPage(self.db_manager)
        self.stacked_widget.addWidget(self.contracts_page)
        
        self.favorites_page = FavoritesPage(self.db_manager)
        self.stacked_widget.addWidget(self.favorites_page)
        
        self.settings_page = SettingsPage(self.db_manager)
        self.settings_page.theme_changed.connect(self.on_theme_changed)
        self.settings_page.font_size_changed.connect(self.on_font_size_changed)
        self.stacked_widget.addWidget(self.settings_page)
        
        main_layout.addWidget(self.stacked_widget)
    
    def init_menu_bar(self):
        menubar = self.menuBar()
        
        file_menu = menubar.addMenu("文件")
        
        export_action = QAction("导出数据", self)
        export_action.triggered.connect(lambda: self.navigate_to("settings"))
        file_menu.addAction(export_action)
        
        import_action = QAction("导入数据", self)
        import_action.triggered.connect(lambda: self.navigate_to("settings"))
        file_menu.addAction(import_action)
        
        file_menu.addSeparator()
        
        exit_action = QAction("退出", self)
        exit_action.triggered.connect(self.close)
        file_menu.addAction(exit_action)
        
        view_menu = menubar.addMenu("视图")
        
        light_theme_action = QAction("浅色主题", self)
        light_theme_action.triggered.connect(lambda: self.set_theme("light"))
        view_menu.addAction(light_theme_action)
        
        dark_theme_action = QAction("深色主题", self)
        dark_theme_action.triggered.connect(lambda: self.set_theme("dark"))
        view_menu.addAction(dark_theme_action)
        
        help_menu = menubar.addMenu("帮助")
        
        about_action = QAction("关于", self)
        about_action.triggered.connect(lambda: self.navigate_to("settings"))
        help_menu.addAction(about_action)
    
    def navigate_to(self, page_name: str):
        page_map = {
            "home": (0, self.home_btn),
            "laws": (1, self.laws_btn),
            "cases": (2, self.cases_btn),
            "contracts": (3, self.contracts_btn),
            "favorites": (4, self.favorites_btn),
            "settings": (5, self.settings_btn)
        }
        
        if page_name in page_map:
            index, button = page_map[page_name]
            self.stacked_widget.setCurrentIndex(index)
            
            for btn in self.nav_buttons:
                btn.setChecked(False)
            button.setChecked(True)
            
            current_page = self.stacked_widget.currentWidget()
            if hasattr(current_page, 'refresh'):
                current_page.refresh()
    
    def set_theme(self, theme: str):
        self.current_theme = theme
        self.db_manager.set_setting("theme", theme)
        self.apply_theme()
    
    def on_theme_changed(self, theme: str):
        self.set_theme(theme)
    
    def on_font_size_changed(self, font_size: str):
        self.current_font_size = font_size
        self.apply_theme()
    
    def closeEvent(self, event):
        event.accept()
