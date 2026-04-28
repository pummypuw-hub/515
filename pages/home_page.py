from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QPushButton, QFrame, QGridLayout, QSpacerItem,
    QSizePolicy
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont

from database import DatabaseManager


class StatCard(QFrame):
    def __init__(self, title: str, value: str, color: str = "#409eff", parent=None):
        super().__init__(parent)
        self.setObjectName("statCard")
        self.setFixedHeight(120)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 20, 24, 20)
        layout.setSpacing(8)
        
        value_label = QLabel(value)
        value_label.setObjectName("statValue")
        value_label.setStyleSheet(f"color: {color};")
        
        title_label = QLabel(title)
        title_label.setObjectName("statLabel")
        
        layout.addWidget(value_label)
        layout.addWidget(title_label)


class QuickActionButton(QPushButton):
    def __init__(self, text: str, icon_text: str, parent=None):
        super().__init__(parent)
        self.setProperty("secondary", "true")
        self.setFixedHeight(60)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        
        layout = QHBoxLayout(self)
        layout.setContentsMargins(20, 10, 20, 10)
        layout.setSpacing(16)
        
        icon_label = QLabel(icon_text)
        icon_label.setStyleSheet("font-size: 24px;")
        
        text_label = QLabel(text)
        text_label.setStyleSheet("font-weight: 500;")
        
        layout.addWidget(icon_label)
        layout.addWidget(text_label)
        layout.addStretch()


class HomePage(QWidget):
    navigate_to = pyqtSignal(str)
    
    def __init__(self, db_manager: DatabaseManager, parent=None):
        super().__init__(parent)
        self.db_manager = db_manager
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 32, 32, 32)
        layout.setSpacing(24)
        
        header_layout = QVBoxLayout()
        header_layout.setSpacing(8)
        
        welcome_label = QLabel("欢迎使用法律助手")
        welcome_label.setObjectName("pageTitle")
        
        subtitle_label = QLabel("您的智能法律知识库助手")
        subtitle_label.setStyleSheet("font-size: 16px; color: #909399;")
        
        header_layout.addWidget(welcome_label)
        header_layout.addWidget(subtitle_label)
        layout.addLayout(header_layout)
        
        stats_layout = QGridLayout()
        stats_layout.setSpacing(16)
        
        stats = self.db_manager.get_statistics()
        
        stats_layout.addWidget(StatCard("法律法规", str(stats['laws_count']), "#409eff"), 0, 0)
        stats_layout.addWidget(StatCard("典型案例", str(stats['cases_count']), "#67c23a"), 0, 1)
        stats_layout.addWidget(StatCard("合同模板", str(stats['contracts_count']), "#e6a23c"), 1, 0)
        stats_layout.addWidget(StatCard("收藏记录", str(stats['favorites_count']), "#f56c6c"), 1, 1)
        
        layout.addLayout(stats_layout)
        
        quick_actions_label = QLabel("快速操作")
        quick_actions_label.setObjectName("sectionTitle")
        layout.addWidget(quick_actions_label)
        
        actions_layout = QGridLayout()
        actions_layout.setSpacing(16)
        
        law_btn = QuickActionButton("法律查询", "📚")
        law_btn.clicked.connect(lambda: self.navigate_to.emit("laws"))
        
        case_btn = QuickActionButton("案例检索", "⚖️")
        case_btn.clicked.connect(lambda: self.navigate_to.emit("cases"))
        
        contract_btn = QuickActionButton("合同模板", "📝")
        contract_btn.clicked.connect(lambda: self.navigate_to.emit("contracts"))
        
        favorite_btn = QuickActionButton("我的收藏", "⭐")
        favorite_btn.clicked.connect(lambda: self.navigate_to.emit("favorites"))
        
        actions_layout.addWidget(law_btn, 0, 0)
        actions_layout.addWidget(case_btn, 0, 1)
        actions_layout.addWidget(contract_btn, 1, 0)
        actions_layout.addWidget(favorite_btn, 1, 1)
        
        layout.addLayout(actions_layout)
        
        recent_label = QLabel("最近收藏")
        recent_label.setObjectName("sectionTitle")
        layout.addWidget(recent_label)
        
        recent_frame = QFrame()
        recent_frame.setObjectName("detailView")
        recent_layout = QVBoxLayout(recent_frame)
        recent_layout.setContentsMargins(20, 16, 20, 16)
        recent_layout.setSpacing(12)
        
        favorites = self.db_manager.get_favorites()
        if favorites:
            for fav in favorites[:3]:
                item_frame = QFrame()
                item_layout = QHBoxLayout(item_frame)
                item_layout.setContentsMargins(0, 0, 0, 0)
                
                type_icon = "📚" if fav['type'] == 'law' else "⚖️" if fav['type'] == 'case' else "📝"
                icon_label = QLabel(type_icon)
                icon_label.setStyleSheet("font-size: 20px;")
                
                info_layout = QVBoxLayout()
                info_layout.setSpacing(2)
                
                if fav.get('detail'):
                    title = fav['detail'].get('title') or fav['detail'].get('name', '未知')
                    type_text = {"law": "法律", "case": "案例", "contract": "合同"}.get(fav['type'], fav['type'])
                    
                    title_label = QLabel(title)
                    title_label.setStyleSheet("font-weight: 500;")
                    
                    type_label = QLabel(type_text)
                    type_label.setStyleSheet("font-size: 12px; color: #909399;")
                    
                    info_layout.addWidget(title_label)
                    info_layout.addWidget(type_label)
                
                item_layout.addWidget(icon_label)
                item_layout.addLayout(info_layout, 1)
                item_layout.addStretch()
                
                recent_layout.addWidget(item_frame)
        else:
            empty_label = QLabel("暂无收藏记录")
            empty_label.setStyleSheet("color: #909399; font-size: 14px;")
            empty_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            recent_layout.addWidget(empty_label)
        
        layout.addWidget(recent_frame)
        
        layout.addStretch()
    
    def refresh(self):
        pass
