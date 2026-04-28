from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QPushButton, QLineEdit, QListWidget, QListWidgetItem,
    QTextEdit, QComboBox, QSplitter, QFrame, QMessageBox,
    QApplication
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont

from database import DatabaseManager


class ContractsPage(QWidget):
    def __init__(self, db_manager: DatabaseManager, parent=None):
        super().__init__(parent)
        self.db_manager = db_manager
        self.current_contract = None
        self.init_ui()
        self.load_categories()
        self.load_contracts()
    
    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 32, 32, 32)
        layout.setSpacing(16)
        
        header_layout = QHBoxLayout()
        
        title_label = QLabel("合同模板")
        title_label.setObjectName("pageTitle")
        
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        layout.addLayout(header_layout)
        
        search_layout = QHBoxLayout()
        search_layout.setSpacing(12)
        
        self.category_combo = QComboBox()
        self.category_combo.setMinimumWidth(150)
        self.category_combo.currentIndexChanged.connect(self.load_contracts)
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("搜索合同模板...")
        self.search_input.setMinimumWidth(300)
        self.search_input.setObjectName("searchInput")
        self.search_input.textChanged.connect(self.load_contracts)
        
        search_layout.addWidget(self.category_combo)
        search_layout.addWidget(self.search_input)
        search_layout.addStretch()
        
        layout.addLayout(search_layout)
        
        splitter = QSplitter(Qt.Orientation.Horizontal)
        
        list_frame = QFrame()
        list_frame.setObjectName("detailView")
        list_layout = QVBoxLayout(list_frame)
        list_layout.setContentsMargins(0, 0, 0, 0)
        
        self.contracts_list = QListWidget()
        self.contracts_list.itemClicked.connect(self.show_contract_detail)
        list_layout.addWidget(self.contracts_list)
        
        splitter.addWidget(list_frame)
        
        detail_frame = QFrame()
        detail_frame.setObjectName("detailView")
        detail_layout = QVBoxLayout(detail_frame)
        detail_layout.setContentsMargins(20, 20, 20, 20)
        detail_layout.setSpacing(16)
        
        detail_header = QHBoxLayout()
        
        self.detail_title = QLabel("请选择合同模板")
        self.detail_title.setObjectName("sectionTitle")
        
        detail_header.addWidget(self.detail_title)
        detail_header.addStretch()
        
        self.copy_btn = QPushButton("复制内容")
        self.copy_btn.setProperty("secondary", "true")
        self.copy_btn.setFixedWidth(100)
        self.copy_btn.clicked.connect(self.copy_to_clipboard)
        self.copy_btn.setEnabled(False)
        
        self.favorite_btn = QPushButton("收藏")
        self.favorite_btn.setObjectName("favoriteButton")
        self.favorite_btn.setProperty("isfavorite", "false")
        self.favorite_btn.setFixedWidth(80)
        self.favorite_btn.clicked.connect(self.toggle_favorite)
        self.favorite_btn.setEnabled(False)
        
        detail_header.addWidget(self.copy_btn)
        detail_header.addWidget(self.favorite_btn)
        detail_layout.addLayout(detail_header)
        
        self.detail_meta = QLabel("")
        self.detail_meta.setStyleSheet("color: #909399; font-size: 13px;")
        detail_layout.addWidget(self.detail_meta)
        
        self.detail_content = QTextEdit()
        self.detail_content.setReadOnly(True)
        self.detail_content.setStyleSheet("border: none; background-color: transparent; font-size: 14px; line-height: 1.8; font-family: 'Microsoft YaHei', 'SimSun', sans-serif;")
        detail_layout.addWidget(self.detail_content)
        
        splitter.addWidget(detail_frame)
        
        splitter.setSizes([400, 600])
        
        layout.addWidget(splitter)
    
    def load_categories(self):
        self.category_combo.blockSignals(True)
        self.category_combo.clear()
        self.category_combo.addItem("全部类别", "")
        
        categories = self.db_manager.get_contract_categories()
        for cat in categories:
            self.category_combo.addItem(cat, cat)
        
        self.category_combo.blockSignals(False)
    
    def load_contracts(self):
        category = self.category_combo.currentData()
        keyword = self.search_input.text().strip()
        
        contracts = self.db_manager.get_contracts(category=category if category else None, search_keyword=keyword if keyword else None)
        
        self.contracts_list.clear()
        
        for contract in contracts:
            item = QListWidgetItem(contract['name'])
            item.setData(Qt.ItemDataRole.UserRole, contract)
            
            subtitle = contract['category']
            item.setData(Qt.ItemDataRole.UserRole + 1, subtitle)
            
            self.contracts_list.addItem(item)
    
    def show_contract_detail(self, item: QListWidgetItem):
        contract = item.data(Qt.ItemDataRole.UserRole)
        if not contract:
            return
        
        self.current_contract = contract
        
        self.detail_title.setText(contract['name'])
        
        meta_parts = []
        if contract.get('category'):
            meta_parts.append(f"类别：{contract['category']}")
        if contract.get('create_time'):
            meta_parts.append(f"创建时间：{contract['create_time']}")
        
        self.detail_meta.setText("  |  ".join(meta_parts))
        
        self.detail_content.setText(contract['content'])
        
        is_fav = self.db_manager.is_favorite('contract', contract['id'])
        self.favorite_btn.setProperty("isfavorite", "true" if is_fav else "false")
        self.favorite_btn.setText("已收藏" if is_fav else "收藏")
        self.favorite_btn.setEnabled(True)
        self.favorite_btn.style().unpolish(self.favorite_btn)
        self.favorite_btn.style().polish(self.favorite_btn)
        
        self.copy_btn.setEnabled(True)
    
    def copy_to_clipboard(self):
        if not self.current_contract:
            return
        
        clipboard = QApplication.clipboard()
        clipboard.setText(self.current_contract['content'])
        
        QMessageBox.information(self, "提示", "已复制到剪贴板")
    
    def toggle_favorite(self):
        if not self.current_contract:
            return
        
        contract_id = self.current_contract['id']
        is_fav = self.db_manager.is_favorite('contract', contract_id)
        
        if is_fav:
            self.db_manager.remove_favorite('contract', contract_id)
            self.favorite_btn.setProperty("isfavorite", "false")
            self.favorite_btn.setText("收藏")
            QMessageBox.information(self, "提示", "已取消收藏")
        else:
            self.db_manager.add_favorite('contract', contract_id)
            self.favorite_btn.setProperty("isfavorite", "true")
            self.favorite_btn.setText("已收藏")
            QMessageBox.information(self, "提示", "已添加到收藏")
        
        self.favorite_btn.style().unpolish(self.favorite_btn)
        self.favorite_btn.style().polish(self.favorite_btn)
    
    def refresh(self):
        self.load_contracts()
