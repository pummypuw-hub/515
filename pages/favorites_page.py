from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
    QPushButton, QLineEdit, QListWidget, QListWidgetItem,
    QTextEdit, QComboBox, QSplitter, QFrame, QMessageBox,
    QInputDialog, QApplication
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont

from database import DatabaseManager


class FavoritesPage(QWidget):
    def __init__(self, db_manager: DatabaseManager, parent=None):
        super().__init__(parent)
        self.db_manager = db_manager
        self.current_favorite = None
        self.init_ui()
        self.load_favorites()
    
    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(32, 32, 32, 32)
        layout.setSpacing(16)
        
        header_layout = QHBoxLayout()
        
        title_label = QLabel("我的收藏")
        title_label.setObjectName("pageTitle")
        
        header_layout.addWidget(title_label)
        header_layout.addStretch()
        layout.addLayout(header_layout)
        
        filter_layout = QHBoxLayout()
        filter_layout.setSpacing(12)
        
        self.type_combo = QComboBox()
        self.type_combo.setMinimumWidth(150)
        self.type_combo.addItem("全部类型", "")
        self.type_combo.addItem("法律法规", "law")
        self.type_combo.addItem("典型案例", "case")
        self.type_combo.addItem("合同模板", "contract")
        self.type_combo.currentIndexChanged.connect(self.load_favorites)
        
        filter_layout.addWidget(self.type_combo)
        filter_layout.addStretch()
        
        layout.addLayout(filter_layout)
        
        splitter = QSplitter(Qt.Orientation.Horizontal)
        
        list_frame = QFrame()
        list_frame.setObjectName("detailView")
        list_layout = QVBoxLayout(list_frame)
        list_layout.setContentsMargins(0, 0, 0, 0)
        
        self.favorites_list = QListWidget()
        self.favorites_list.itemClicked.connect(self.show_favorite_detail)
        list_layout.addWidget(self.favorites_list)
        
        splitter.addWidget(list_frame)
        
        detail_frame = QFrame()
        detail_frame.setObjectName("detailView")
        detail_layout = QVBoxLayout(detail_frame)
        detail_layout.setContentsMargins(20, 20, 20, 20)
        detail_layout.setSpacing(16)
        
        detail_header = QHBoxLayout()
        
        self.detail_title = QLabel("请选择收藏项")
        self.detail_title.setObjectName("sectionTitle")
        
        detail_header.addWidget(self.detail_title)
        detail_header.addStretch()
        
        self.add_note_btn = QPushButton("添加笔记")
        self.add_note_btn.setProperty("secondary", "true")
        self.add_note_btn.setFixedWidth(100)
        self.add_note_btn.clicked.connect(self.edit_note)
        self.add_note_btn.setEnabled(False)
        
        self.remove_btn = QPushButton("取消收藏")
        self.remove_btn.setProperty("danger", "true")
        self.remove_btn.setFixedWidth(100)
        self.remove_btn.clicked.connect(self.remove_favorite)
        self.remove_btn.setEnabled(False)
        
        detail_header.addWidget(self.add_note_btn)
        detail_header.addWidget(self.remove_btn)
        detail_layout.addLayout(detail_header)
        
        self.detail_meta = QLabel("")
        self.detail_meta.setStyleSheet("color: #909399; font-size: 13px;")
        detail_layout.addWidget(self.detail_meta)
        
        note_label = QLabel("我的笔记：")
        note_label.setStyleSheet("font-weight: 500;")
        detail_layout.addWidget(note_label)
        
        self.note_edit = QTextEdit()
        self.note_edit.setReadOnly(True)
        self.note_edit.setMaximumHeight(100)
        self.note_edit.setStyleSheet("padding: 10px; background-color: #fdf6ec; border: 1px solid #faecd8; border-radius: 6px;")
        detail_layout.addWidget(self.note_edit)
        
        self.detail_content = QTextEdit()
        self.detail_content.setReadOnly(True)
        self.detail_content.setStyleSheet("border: none; background-color: transparent; font-size: 14px; line-height: 1.8;")
        detail_layout.addWidget(self.detail_content)
        
        splitter.addWidget(detail_frame)
        
        splitter.setSizes([400, 600])
        
        layout.addWidget(splitter)
    
    def load_favorites(self):
        item_type = self.type_combo.currentData()
        
        favorites = self.db_manager.get_favorites(item_type=item_type if item_type else None)
        
        self.favorites_list.clear()
        self.current_favorite = None
        
        for fav in favorites:
            type_icon = "📚" if fav['type'] == 'law' else "⚖️" if fav['type'] == 'case' else "📝"
            type_text = {"law": "法律", "case": "案例", "contract": "合同"}.get(fav['type'], fav['type'])
            
            title = "未知"
            if fav.get('detail'):
                title = fav['detail'].get('title') or fav['detail'].get('name', '未知')
            
            item_text = f"{type_icon}  {title}"
            item = QListWidgetItem(item_text)
            item.setData(Qt.ItemDataRole.UserRole, fav)
            
            subtitle = type_text
            item.setData(Qt.ItemDataRole.UserRole + 1, subtitle)
            
            self.favorites_list.addItem(item)
        
        self.clear_detail_view()
    
    def clear_detail_view(self):
        self.detail_title.setText("请选择收藏项")
        self.detail_meta.setText("")
        self.note_edit.setPlainText("")
        self.detail_content.setText("")
        self.add_note_btn.setEnabled(False)
        self.remove_btn.setEnabled(False)
    
    def show_favorite_detail(self, item: QListWidgetItem):
        fav = item.data(Qt.ItemDataRole.UserRole)
        if not fav:
            return
        
        self.current_favorite = fav
        
        type_text = {"law": "法律", "case": "案例", "contract": "合同"}.get(fav['type'], fav['type'])
        detail = fav.get('detail', {})
        
        title = detail.get('title') or detail.get('name', '未知')
        self.detail_title.setText(title)
        
        meta_parts = [f"类型：{type_text}"]
        if fav.get('create_time'):
            meta_parts.append(f"收藏时间：{fav['create_time']}")
        
        self.detail_meta.setText("  |  ".join(meta_parts))
        
        note = self.db_manager.get_favorite_note(fav['type'], fav['item_id']) or ""
        self.note_edit.setPlainText(note if note else "暂无笔记")
        
        content = ""
        if detail:
            content = detail.get('content') or detail.get('full_text') or ""
        self.detail_content.setText(content)
        
        self.add_note_btn.setEnabled(True)
        self.remove_btn.setEnabled(True)
    
    def edit_note(self):
        if not self.current_favorite:
            return
        
        current_note = self.db_manager.get_favorite_note(
            self.current_favorite['type'], 
            self.current_favorite['item_id']
        ) or ""
        
        note, ok = QInputDialog.getMultiLineText(
            self, "编辑笔记", "请输入笔记内容：", current_note
        )
        
        if ok:
            self.db_manager.update_favorite_note(
                self.current_favorite['type'],
                self.current_favorite['item_id'],
                note
            )
            self.note_edit.setPlainText(note if note else "暂无笔记")
            QMessageBox.information(self, "提示", "笔记已保存")
    
    def remove_favorite(self):
        if not self.current_favorite:
            return
        
        reply = QMessageBox.question(
            self, "确认取消收藏",
            "确定要取消收藏此项吗？",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.db_manager.remove_favorite(
                self.current_favorite['type'],
                self.current_favorite['item_id']
            )
            self.load_favorites()
            QMessageBox.information(self, "提示", "已取消收藏")
    
    def refresh(self):
        self.load_favorites()
