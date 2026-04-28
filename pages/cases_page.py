from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QPushButton, QLineEdit, QListWidget, QListWidgetItem,
    QTextEdit, QComboBox, QSplitter, QFrame, QMessageBox
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont

from database import DatabaseManager


class CasesPage(QWidget):
    def __init__(self, db_manager: DatabaseManager, parent=None):
        super().__init__(parent)
        self.db_manager = db_manager
        self.current_case = None
        self.init_ui()
        self.load_case_types()
        self.load_cases()
    
    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 32, 32, 32)
        layout.setSpacing(16)
        
        header_layout = QHBoxLayout()
        
        title_label = QLabel("案例库")
        title_label.setObjectName("pageTitle")
        
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        layout.addLayout(header_layout)
        
        search_layout = QHBoxLayout()
        search_layout.setSpacing(12)
        
        self.type_combo = QComboBox()
        self.type_combo.setMinimumWidth(150)
        self.type_combo.currentIndexChanged.connect(self.load_cases)
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("搜索案例...")
        self.search_input.setMinimumWidth(300)
        self.search_input.setObjectName("searchInput")
        self.search_input.textChanged.connect(self.load_cases)
        
        search_layout.addWidget(self.type_combo)
        search_layout.addWidget(self.search_input)
        search_layout.addStretch()
        
        layout.addLayout(search_layout)
        
        splitter = QSplitter(Qt.Orientation.Horizontal)
        
        list_frame = QFrame()
        list_frame.setObjectName("detailView")
        list_layout = QVBoxLayout(list_frame)
        list_layout.setContentsMargins(0, 0, 0, 0)
        
        self.cases_list = QListWidget()
        self.cases_list.itemClicked.connect(self.show_case_detail)
        list_layout.addWidget(self.cases_list)
        
        splitter.addWidget(list_frame)
        
        detail_frame = QFrame()
        detail_frame.setObjectName("detailView")
        detail_layout = QVBoxLayout(detail_frame)
        detail_layout.setContentsMargins(20, 20, 20, 20)
        detail_layout.setSpacing(16)
        
        detail_header = QHBoxLayout()
        
        self.detail_title = QLabel("请选择案例")
        self.detail_title.setObjectName("sectionTitle")
        
        detail_header.addWidget(self.detail_title)
        detail_header.addStretch()
        
        self.favorite_btn = QPushButton("收藏")
        self.favorite_btn.setObjectName("favoriteButton")
        self.favorite_btn.setProperty("isfavorite", "false")
        self.favorite_btn.setFixedWidth(80)
        self.favorite_btn.clicked.connect(self.toggle_favorite)
        self.favorite_btn.setEnabled(False)
        
        detail_header.addWidget(self.favorite_btn)
        detail_layout.addLayout(detail_header)
        
        self.detail_meta = QLabel("")
        self.detail_meta.setStyleSheet("color: #909399; font-size: 13px;")
        detail_layout.addWidget(self.detail_meta)
        
        self.detail_brief = QLabel("")
        self.detail_brief.setWordWrap(True)
        self.detail_brief.setStyleSheet("padding: 12px; background-color: #f5f7fa; border-radius: 6px;")
        detail_layout.addWidget(self.detail_brief)
        
        self.detail_content = QTextEdit()
        self.detail_content.setReadOnly(True)
        self.detail_content.setStyleSheet("border: none; background-color: transparent; font-size: 14px; line-height: 1.8;")
        detail_layout.addWidget(self.detail_content)
        
        splitter.addWidget(detail_frame)
        
        splitter.setSizes([400, 600])
        
        layout.addWidget(splitter)
    
    def load_case_types(self):
        self.type_combo.blockSignals(True)
        self.type_combo.clear()
        self.type_combo.addItem("全部类型", "")
        
        types = self.db_manager.get_case_types()
        for t in types:
            self.type_combo.addItem(t, t)
        
        self.type_combo.blockSignals(False)
    
    def load_cases(self):
        case_type = self.type_combo.currentData()
        keyword = self.search_input.text().strip()
        
        cases = self.db_manager.get_cases(case_type=case_type if case_type else None, search_keyword=keyword if keyword else None)
        
        self.cases_list.clear()
        
        for case in cases:
            item = QListWidgetItem(case['title'])
            item.setData(Qt.ItemDataRole.UserRole, case)
            
            subtitle = case['type']
            if case.get('court'):
                subtitle += f" · {case['court']}"
            item.setData(Qt.ItemDataRole.UserRole + 1, subtitle)
            
            self.cases_list.addItem(item)
    
    def show_case_detail(self, item: QListWidgetItem):
        case = item.data(Qt.ItemDataRole.UserRole)
        if not case:
            return
        
        self.current_case = case
        
        self.detail_title.setText(case['title'])
        
        meta_parts = []
        if case.get('type'):
            meta_parts.append(f"类型：{case['type']}")
        if case.get('court'):
            meta_parts.append(f"法院：{case['court']}")
        if case.get('judgment_date'):
            meta_parts.append(f"判决日期：{case['judgment_date']}")
        
        self.detail_meta.setText("  |  ".join(meta_parts))
        
        if case.get('brief'):
            self.detail_brief.setText(f"案例摘要：{case['brief']}")
            self.detail_brief.setVisible(True)
        else:
            self.detail_brief.setVisible(False)
        
        self.detail_content.setText(case.get('full_text', ''))
        
        is_fav = self.db_manager.is_favorite('case', case['id'])
        self.favorite_btn.setProperty("isfavorite", "true" if is_fav else "false")
        self.favorite_btn.setText("已收藏" if is_fav else "收藏")
        self.favorite_btn.setEnabled(True)
        self.favorite_btn.style().unpolish(self.favorite_btn)
        self.favorite_btn.style().polish(self.favorite_btn)
    
    def toggle_favorite(self):
        if not self.current_case:
            return
        
        case_id = self.current_case['id']
        is_fav = self.db_manager.is_favorite('case', case_id)
        
        if is_fav:
            self.db_manager.remove_favorite('case', case_id)
            self.favorite_btn.setProperty("isfavorite", "false")
            self.favorite_btn.setText("收藏")
            QMessageBox.information(self, "提示", "已取消收藏")
        else:
            self.db_manager.add_favorite('case', case_id)
            self.favorite_btn.setProperty("isfavorite", "true")
            self.favorite_btn.setText("已收藏")
            QMessageBox.information(self, "提示", "已添加到收藏")
        
        self.favorite_btn.style().unpolish(self.favorite_btn)
        self.favorite_btn.style().polish(self.favorite_btn)
    
    def refresh(self):
        self.load_cases()
