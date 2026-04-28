from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QPushButton, QLineEdit, QListWidget, QListWidgetItem,
    QTextEdit, QComboBox, QSplitter, QFrame, QMessageBox
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont

from database import DatabaseManager


class LawsPage(QWidget):
    def __init__(self, db_manager: DatabaseManager, parent=None):
        super().__init__(parent)
        self.db_manager = db_manager
        self.current_law = None
        self.init_ui()
        self.load_categories()
        self.load_laws()
    
    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 32, 32, 32)
        layout.setSpacing(16)
        
        header_layout = QHBoxLayout()
        
        title_label = QLabel("法律查询")
        title_label.setObjectName("pageTitle")
        
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        layout.addLayout(header_layout)
        
        search_layout = QHBoxLayout()
        search_layout.setSpacing(12)
        
        self.category_combo = QComboBox()
        self.category_combo.setMinimumWidth(150)
        self.category_combo.currentIndexChanged.connect(self.load_laws)
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("搜索法律条文...")
        self.search_input.setMinimumWidth(300)
        self.search_input.setObjectName("searchInput")
        self.search_input.textChanged.connect(self.load_laws)
        
        search_layout.addWidget(self.category_combo)
        search_layout.addWidget(self.search_input)
        search_layout.addStretch()
        
        layout.addLayout(search_layout)
        
        splitter = QSplitter(Qt.Orientation.Horizontal)
        
        list_frame = QFrame()
        list_frame.setObjectName("detailView")
        list_layout = QVBoxLayout(list_frame)
        list_layout.setContentsMargins(0, 0, 0, 0)
        
        self.laws_list = QListWidget()
        self.laws_list.itemClicked.connect(self.show_law_detail)
        list_layout.addWidget(self.laws_list)
        
        splitter.addWidget(list_frame)
        
        detail_frame = QFrame()
        detail_frame.setObjectName("detailView")
        detail_layout = QVBoxLayout(detail_frame)
        detail_layout.setContentsMargins(20, 20, 20, 20)
        detail_layout.setSpacing(16)
        
        detail_header = QHBoxLayout()
        
        self.detail_title = QLabel("请选择法律条文")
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
        
        self.detail_content = QTextEdit()
        self.detail_content.setReadOnly(True)
        self.detail_content.setStyleSheet("border: none; background-color: transparent; font-size: 14px; line-height: 1.8;")
        detail_layout.addWidget(self.detail_content)
        
        splitter.addWidget(detail_frame)
        
        splitter.setSizes([400, 600])
        
        layout.addWidget(splitter)
    
    def load_categories(self):
        self.category_combo.blockSignals(True)
        self.category_combo.clear()
        self.category_combo.addItem("全部类别", "")
        
        categories = self.db_manager.get_law_categories()
        for cat in categories:
            self.category_combo.addItem(cat, cat)
        
        self.category_combo.blockSignals(False)
    
    def load_laws(self):
        category = self.category_combo.currentData()
        keyword = self.search_input.text().strip()
        
        laws = self.db_manager.get_laws(category=category if category else None, search_keyword=keyword if keyword else None)
        
        self.laws_list.clear()
        
        for law in laws:
            item = QListWidgetItem(law['title'])
            item.setData(Qt.ItemDataRole.UserRole, law)
            
            subtitle = law['category']
            if law.get('publish_date'):
                subtitle += f" · {law['publish_date']}"
            item.setData(Qt.ItemDataRole.UserRole + 1, subtitle)
            
            self.laws_list.addItem(item)
    
    def show_law_detail(self, item: QListWidgetItem):
        law = item.data(Qt.ItemDataRole.UserRole)
        if not law:
            return
        
        self.current_law = law
        
        self.detail_title.setText(law['title'])
        
        meta_parts = []
        if law.get('category'):
            meta_parts.append(f"类别：{law['category']}")
        if law.get('publish_date'):
            meta_parts.append(f"发布日期：{law['publish_date']}")
        if law.get('update_date'):
            meta_parts.append(f"更新日期：{law['update_date']}")
        
        self.detail_meta.setText("  |  ".join(meta_parts))
        
        self.detail_content.setText(law['content'])
        
        is_fav = self.db_manager.is_favorite('law', law['id'])
        self.favorite_btn.setProperty("isfavorite", "true" if is_fav else "false")
        self.favorite_btn.setText("已收藏" if is_fav else "收藏")
        self.favorite_btn.setEnabled(True)
        self.favorite_btn.style().unpolish(self.favorite_btn)
        self.favorite_btn.style().polish(self.favorite_btn)
    
    def toggle_favorite(self):
        if not self.current_law:
            return
        
        law_id = self.current_law['id']
        is_fav = self.db_manager.is_favorite('law', law_id)
        
        if is_fav:
            self.db_manager.remove_favorite('law', law_id)
            self.favorite_btn.setProperty("isfavorite", "false")
            self.favorite_btn.setText("收藏")
            QMessageBox.information(self, "提示", "已取消收藏")
        else:
            self.db_manager.add_favorite('law', law_id)
            self.favorite_btn.setProperty("isfavorite", "true")
            self.favorite_btn.setText("已收藏")
            QMessageBox.information(self, "提示", "已添加到收藏")
        
        self.favorite_btn.style().unpolish(self.favorite_btn)
        self.favorite_btn.style().polish(self.favorite_btn)
    
    def refresh(self):
        self.load_laws()
