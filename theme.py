class ThemeManager:
    LIGHT_THEME = "light"
    DARK_THEME = "dark"
    SYSTEM_THEME = "system"
    
    @staticmethod
    def get_light_stylesheet() -> str:
        return """
QMainWindow {
    background-color: #f5f6fa;
}

QWidget {
    font-family: "Microsoft YaHei", "Segoe UI", Arial, sans-serif;
    font-size: 14px;
}

QPushButton {
    background-color: #409eff;
    color: white;
    border: none;
    border-radius: 6px;
    padding: 8px 16px;
    font-weight: 500;
    min-height: 20px;
}

QPushButton:hover {
    background-color: #66b1ff;
}

QPushButton:pressed {
    background-color: #3a8ee6;
}

QPushButton:disabled {
    background-color: #c0c4cc;
}

QPushButton[secondary="true"] {
    background-color: #ffffff;
    color: #409eff;
    border: 1px solid #dcdfe6;
}

QPushButton[secondary="true"]:hover {
    background-color: #ecf5ff;
    border-color: #c6e2ff;
}

QPushButton[danger="true"] {
    background-color: #f56c6c;
}

QPushButton[danger="true"]:hover {
    background-color: #f78989;
}

QPushButton[success="true"] {
    background-color: #67c23a;
}

QPushButton[success="true"]:hover {
    background-color: #85ce61;
}

QLineEdit {
    background-color: #ffffff;
    border: 1px solid #dcdfe6;
    border-radius: 6px;
    padding: 8px 12px;
    min-height: 20px;
}

QLineEdit:focus {
    border-color: #409eff;
}

QLineEdit:disabled {
    background-color: #f5f7fa;
}

QTextEdit {
    background-color: #ffffff;
    border: 1px solid #dcdfe6;
    border-radius: 6px;
    padding: 8px;
}

QTextEdit:focus {
    border-color: #409eff;
}

QComboBox {
    background-color: #ffffff;
    border: 1px solid #dcdfe6;
    border-radius: 6px;
    padding: 6px 12px;
    min-height: 20px;
}

QComboBox:hover {
    border-color: #c0c4cc;
}

QComboBox:focus {
    border-color: #409eff;
}

QComboBox::drop-down {
    border: none;
    width: 30px;
}

QComboBox QAbstractItemView {
    background-color: #ffffff;
    border: 1px solid #dcdfe6;
    border-radius: 6px;
    selection-background-color: #ecf5ff;
    selection-color: #409eff;
    outline: none;
}

QListWidget {
    background-color: #ffffff;
    border: 1px solid #dcdfe6;
    border-radius: 6px;
    outline: none;
}

QListWidget::item {
    padding: 10px;
    border-bottom: 1px solid #ebeef5;
}

QListWidget::item:last {
    border-bottom: none;
}

QListWidget::item:selected {
    background-color: #ecf5ff;
    color: #409eff;
}

QListWidget::item:hover:!selected {
    background-color: #f5f7fa;
}

QScrollBar:vertical {
    background-color: #f5f7fa;
    width: 10px;
    border-radius: 5px;
}

QScrollBar::handle:vertical {
    background-color: #c0c4cc;
    border-radius: 5px;
    min-height: 30px;
}

QScrollBar::handle:vertical:hover {
    background-color: #909399;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar:horizontal {
    background-color: #f5f7fa;
    height: 10px;
    border-radius: 5px;
}

QScrollBar::handle:horizontal {
    background-color: #c0c4cc;
    border-radius: 5px;
    min-width: 30px;
}

QScrollBar::handle:horizontal:hover {
    background-color: #909399;
}

QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
    width: 0px;
}

QGroupBox {
    background-color: #ffffff;
    border: 1px solid #ebeef5;
    border-radius: 8px;
    margin-top: 16px;
    padding-top: 16px;
}

QGroupBox::title {
    subcontrol-origin: margin;
    left: 16px;
    top: 8px;
    font-weight: 600;
    color: #303133;
}

QTabWidget::pane {
    border: 1px solid #ebeef5;
    border-radius: 8px;
    background-color: #ffffff;
}

QTabBar::tab {
    background-color: #f5f7fa;
    border: 1px solid #ebeef5;
    border-bottom: none;
    border-top-left-radius: 6px;
    border-top-right-radius: 6px;
    padding: 10px 20px;
    margin-right: 4px;
}

QTabBar::tab:selected {
    background-color: #ffffff;
    border-bottom: 2px solid #409eff;
}

QTabBar::tab:hover:!selected {
    background-color: #ecf5ff;
}

QCheckBox {
    spacing: 8px;
}

QCheckBox::indicator {
    width: 18px;
    height: 18px;
    border: 1px solid #dcdfe6;
    border-radius: 4px;
    background-color: #ffffff;
}

QCheckBox::indicator:checked {
    background-color: #409eff;
    border-color: #409eff;
}

QRadioButton {
    spacing: 8px;
}

QRadioButton::indicator {
    width: 18px;
    height: 18px;
    border: 1px solid #dcdfe6;
    border-radius: 9px;
    background-color: #ffffff;
}

QRadioButton::indicator:checked {
    background-color: #ffffff;
    border: 5px solid #409eff;
}

QSlider::groove:horizontal {
    height: 6px;
    background-color: #e4e7ed;
    border-radius: 3px;
}

QSlider::handle:horizontal {
    width: 16px;
    height: 16px;
    background-color: #409eff;
    border-radius: 8px;
    margin: -5px 0;
}

QSlider::handle:horizontal:hover {
    background-color: #66b1ff;
}

QSlider::sub-page:horizontal {
    background-color: #409eff;
    border-radius: 3px;
}

QSpinBox, QDoubleSpinBox {
    background-color: #ffffff;
    border: 1px solid #dcdfe6;
    border-radius: 6px;
    padding: 6px;
}

QSpinBox:focus, QDoubleSpinBox:focus {
    border-color: #409eff;
}

QSplitter::handle {
    background-color: #ebeef5;
}

QSplitter::handle:horizontal {
    width: 2px;
}

QSplitter::handle:vertical {
    height: 2px;
}

QMessageBox {
    background-color: #ffffff;
}

QFileDialog {
    background-color: #ffffff;
}

QToolTip {
    background-color: #303133;
    color: #ffffff;
    border: none;
    border-radius: 4px;
    padding: 6px 12px;
}

QProgressBar {
    border: none;
    background-color: #ebeef5;
    border-radius: 6px;
    text-align: center;
    color: #606266;
}

QProgressBar::chunk {
    background-color: #409eff;
    border-radius: 6px;
}

QStatusBar {
    background-color: #ffffff;
    border-top: 1px solid #ebeef5;
    color: #606266;
}

QMenuBar {
    background-color: #ffffff;
    border-bottom: 1px solid #ebeef5;
}

QMenuBar::item {
    padding: 8px 16px;
    background-color: transparent;
}

QMenuBar::item:selected {
    background-color: #ecf5ff;
}

QMenu {
    background-color: #ffffff;
    border: 1px solid #ebeef5;
    border-radius: 6px;
}

QMenu::item {
    padding: 8px 24px;
}

QMenu::item:selected {
    background-color: #ecf5ff;
}

QMenu::separator {
    height: 1px;
    background-color: #ebeef5;
    margin: 4px 8px;
}

QTableWidget {
    background-color: #ffffff;
    border: 1px solid #ebeef5;
    border-radius: 8px;
    gridline-color: #ebeef5;
}

QTableWidget::item {
    padding: 8px;
    border-bottom: 1px solid #ebeef5;
}

QTableWidget::item:selected {
    background-color: #ecf5ff;
    color: #409eff;
}

QHeaderView::section {
    background-color: #f5f7fa;
    border: none;
    border-bottom: 1px solid #ebeef5;
    padding: 10px;
    font-weight: 600;
    color: #303133;
}

QHeaderView::section:first {
    border-top-left-radius: 8px;
}

QHeaderView::section:last {
    border-top-right-radius: 8px;
}

QStackedWidget {
    border: none;
}

#sidebarWidget {
    background-color: #ffffff;
    border-right: 1px solid #ebeef5;
}

#sidebarButton {
    background-color: transparent;
    color: #606266;
    text-align: left;
    border: none;
    border-radius: 8px;
    padding: 12px 16px;
    font-weight: 500;
}

#sidebarButton:hover {
    background-color: #f5f7fa;
    color: #409eff;
}

#sidebarButton:checked {
    background-color: #ecf5ff;
    color: #409eff;
}

#contentWidget {
    background-color: #f5f6fa;
}

#pageTitle {
    font-size: 24px;
    font-weight: 600;
    color: #303133;
}

#sectionTitle {
    font-size: 16px;
    font-weight: 600;
    color: #303133;
}

#statCard {
    background-color: #ffffff;
    border-radius: 12px;
    border: none;
}

#statValue {
    font-size: 32px;
    font-weight: 700;
    color: #409eff;
}

#statLabel {
    font-size: 14px;
    color: #909399;
}

#searchInput {
    padding-left: 36px;
}

#detailView {
    background-color: #ffffff;
    border-radius: 12px;
    padding: 20px;
}

#favoriteButton {
    background-color: transparent;
    color: #909399;
    border: 1px solid #dcdfe6;
}

#favoriteButton:hover {
    background-color: #fdf6ec;
    border-color: #faecd8;
}

#favoriteButton[isfavorite="true"] {
    color: #e6a23c;
    border-color: #e6a23c;
    background-color: #fdf6ec;
}
"""
    
    @staticmethod
    def get_dark_stylesheet() -> str:
        return """
QMainWindow {
    background-color: #1a1a2e;
}

QWidget {
    font-family: "Microsoft YaHei", "Segoe UI", Arial, sans-serif;
    font-size: 14px;
    color: #e0e0e0;
}

QLabel {
    color: #e0e0e0;
}

QPushButton {
    background-color: #409eff;
    color: white;
    border: none;
    border-radius: 6px;
    padding: 8px 16px;
    font-weight: 500;
    min-height: 20px;
}

QPushButton:hover {
    background-color: #66b1ff;
}

QPushButton:pressed {
    background-color: #3a8ee6;
}

QPushButton:disabled {
    background-color: #4a4a6a;
    color: #6a6a8a;
}

QPushButton[secondary="true"] {
    background-color: #252545;
    color: #409eff;
    border: 1px solid #3a3a5a;
}

QPushButton[secondary="true"]:hover {
    background-color: #2d2d50;
    border-color: #409eff;
}

QPushButton[danger="true"] {
    background-color: #f56c6c;
}

QPushButton[danger="true"]:hover {
    background-color: #f78989;
}

QPushButton[success="true"] {
    background-color: #67c23a;
}

QPushButton[success="true"]:hover {
    background-color: #85ce61;
}

QLineEdit {
    background-color: #252545;
    border: 1px solid #3a3a5a;
    border-radius: 6px;
    padding: 8px 12px;
    min-height: 20px;
    color: #e0e0e0;
}

QLineEdit:focus {
    border-color: #409eff;
}

QLineEdit:disabled {
    background-color: #1f1f3a;
    color: #6a6a8a;
}

QTextEdit {
    background-color: #252545;
    border: 1px solid #3a3a5a;
    border-radius: 6px;
    padding: 8px;
    color: #e0e0e0;
}

QTextEdit:focus {
    border-color: #409eff;
}

QComboBox {
    background-color: #252545;
    border: 1px solid #3a3a5a;
    border-radius: 6px;
    padding: 6px 12px;
    min-height: 20px;
    color: #e0e0e0;
}

QComboBox:hover {
    border-color: #4a4a6a;
}

QComboBox:focus {
    border-color: #409eff;
}

QComboBox::drop-down {
    border: none;
    width: 30px;
}

QComboBox QAbstractItemView {
    background-color: #252545;
    border: 1px solid #3a3a5a;
    border-radius: 6px;
    selection-background-color: #2d2d50;
    selection-color: #409eff;
    color: #e0e0e0;
    outline: none;
}

QListWidget {
    background-color: #252545;
    border: 1px solid #3a3a5a;
    border-radius: 6px;
    outline: none;
    color: #e0e0e0;
}

QListWidget::item {
    padding: 10px;
    border-bottom: 1px solid #2d2d50;
}

QListWidget::item:last {
    border-bottom: none;
}

QListWidget::item:selected {
    background-color: #2d2d50;
    color: #409eff;
}

QListWidget::item:hover:!selected {
    background-color: #2a2a4a;
}

QScrollBar:vertical {
    background-color: #1f1f3a;
    width: 10px;
    border-radius: 5px;
}

QScrollBar::handle:vertical {
    background-color: #4a4a6a;
    border-radius: 5px;
    min-height: 30px;
}

QScrollBar::handle:vertical:hover {
    background-color: #5a5a7a;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar:horizontal {
    background-color: #1f1f3a;
    height: 10px;
    border-radius: 5px;
}

QScrollBar::handle:horizontal {
    background-color: #4a4a6a;
    border-radius: 5px;
    min-width: 30px;
}

QScrollBar::handle:horizontal:hover {
    background-color: #5a5a7a;
}

QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
    width: 0px;
}

QGroupBox {
    background-color: #252545;
    border: 1px solid #3a3a5a;
    border-radius: 8px;
    margin-top: 16px;
    padding-top: 16px;
    color: #e0e0e0;
}

QGroupBox::title {
    subcontrol-origin: margin;
    left: 16px;
    top: 8px;
    font-weight: 600;
    color: #e0e0e0;
}

QTabWidget::pane {
    border: 1px solid #3a3a5a;
    border-radius: 8px;
    background-color: #252545;
}

QTabBar::tab {
    background-color: #1f1f3a;
    border: 1px solid #3a3a5a;
    border-bottom: none;
    border-top-left-radius: 6px;
    border-top-right-radius: 6px;
    padding: 10px 20px;
    margin-right: 4px;
    color: #a0a0c0;
}

QTabBar::tab:selected {
    background-color: #252545;
    border-bottom: 2px solid #409eff;
    color: #e0e0e0;
}

QTabBar::tab:hover:!selected {
    background-color: #2d2d50;
}

QCheckBox {
    spacing: 8px;
    color: #e0e0e0;
}

QCheckBox::indicator {
    width: 18px;
    height: 18px;
    border: 1px solid #4a4a6a;
    border-radius: 4px;
    background-color: #252545;
}

QCheckBox::indicator:checked {
    background-color: #409eff;
    border-color: #409eff;
}

QRadioButton {
    spacing: 8px;
    color: #e0e0e0;
}

QRadioButton::indicator {
    width: 18px;
    height: 18px;
    border: 1px solid #4a4a6a;
    border-radius: 9px;
    background-color: #252545;
}

QRadioButton::indicator:checked {
    background-color: #252545;
    border: 5px solid #409eff;
}

QSlider::groove:horizontal {
    height: 6px;
    background-color: #3a3a5a;
    border-radius: 3px;
}

QSlider::handle:horizontal {
    width: 16px;
    height: 16px;
    background-color: #409eff;
    border-radius: 8px;
    margin: -5px 0;
}

QSlider::handle:horizontal:hover {
    background-color: #66b1ff;
}

QSlider::sub-page:horizontal {
    background-color: #409eff;
    border-radius: 3px;
}

QSpinBox, QDoubleSpinBox {
    background-color: #252545;
    border: 1px solid #3a3a5a;
    border-radius: 6px;
    padding: 6px;
    color: #e0e0e0;
}

QSpinBox:focus, QDoubleSpinBox:focus {
    border-color: #409eff;
}

QSplitter::handle {
    background-color: #3a3a5a;
}

QSplitter::handle:horizontal {
    width: 2px;
}

QSplitter::handle:vertical {
    height: 2px;
}

QMessageBox {
    background-color: #252545;
}

QFileDialog {
    background-color: #252545;
}

QToolTip {
    background-color: #3a3a5a;
    color: #e0e0e0;
    border: none;
    border-radius: 4px;
    padding: 6px 12px;
}

QProgressBar {
    border: none;
    background-color: #3a3a5a;
    border-radius: 6px;
    text-align: center;
    color: #a0a0c0;
}

QProgressBar::chunk {
    background-color: #409eff;
    border-radius: 6px;
}

QStatusBar {
    background-color: #252545;
    border-top: 1px solid #3a3a5a;
    color: #a0a0c0;
}

QMenuBar {
    background-color: #252545;
    border-bottom: 1px solid #3a3a5a;
}

QMenuBar::item {
    padding: 8px 16px;
    background-color: transparent;
    color: #e0e0e0;
}

QMenuBar::item:selected {
    background-color: #2d2d50;
}

QMenu {
    background-color: #252545;
    border: 1px solid #3a3a5a;
    border-radius: 6px;
}

QMenu::item {
    padding: 8px 24px;
    color: #e0e0e0;
}

QMenu::item:selected {
    background-color: #2d2d50;
}

QMenu::separator {
    height: 1px;
    background-color: #3a3a5a;
    margin: 4px 8px;
}

QTableWidget {
    background-color: #252545;
    border: 1px solid #3a3a5a;
    border-radius: 8px;
    gridline-color: #3a3a5a;
    color: #e0e0e0;
}

QTableWidget::item {
    padding: 8px;
    border-bottom: 1px solid #3a3a5a;
}

QTableWidget::item:selected {
    background-color: #2d2d50;
    color: #409eff;
}

QHeaderView::section {
    background-color: #1f1f3a;
    border: none;
    border-bottom: 1px solid #3a3a5a;
    padding: 10px;
    font-weight: 600;
    color: #e0e0e0;
}

QHeaderView::section:first {
    border-top-left-radius: 8px;
}

QHeaderView::section:last {
    border-top-right-radius: 8px;
}

QStackedWidget {
    border: none;
}

#sidebarWidget {
    background-color: #252545;
    border-right: 1px solid #3a3a5a;
}

#sidebarButton {
    background-color: transparent;
    color: #a0a0c0;
    text-align: left;
    border: none;
    border-radius: 8px;
    padding: 12px 16px;
    font-weight: 500;
}

#sidebarButton:hover {
    background-color: #2d2d50;
    color: #409eff;
}

#sidebarButton:checked {
    background-color: #2d2d50;
    color: #409eff;
}

#contentWidget {
    background-color: #1a1a2e;
}

#pageTitle {
    font-size: 24px;
    font-weight: 600;
    color: #e0e0e0;
}

#sectionTitle {
    font-size: 16px;
    font-weight: 600;
    color: #e0e0e0;
}

#statCard {
    background-color: #252545;
    border-radius: 12px;
    border: none;
}

#statValue {
    font-size: 32px;
    font-weight: 700;
    color: #409eff;
}

#statLabel {
    font-size: 14px;
    color: #6a6a8a;
}

#searchInput {
    padding-left: 36px;
}

#detailView {
    background-color: #252545;
    border-radius: 12px;
    padding: 20px;
}

#favoriteButton {
    background-color: transparent;
    color: #6a6a8a;
    border: 1px solid #4a4a6a;
}

#favoriteButton:hover {
    background-color: #2d2d50;
    border-color: #e6a23c;
    color: #e6a23c;
}

#favoriteButton[isfavorite="true"] {
    color: #e6a23c;
    border-color: #e6a23c;
    background-color: #2d2d50;
}
"""
    
    @staticmethod
    def get_stylesheet(theme: str) -> str:
        if theme == ThemeManager.DARK_THEME:
            return ThemeManager.get_dark_stylesheet()
        else:
            return ThemeManager.get_light_stylesheet()
    
    @staticmethod
    def get_font_size_scale(font_size: str) -> float:
        scales = {
            "small": 0.9,
            "medium": 1.0,
            "large": 1.1,
            "xlarge": 1.2
        }
        return scales.get(font_size, 1.0)
