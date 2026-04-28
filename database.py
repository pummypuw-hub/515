import sqlite3
import os
import shutil
from datetime import datetime
from typing import List, Dict, Optional, Any


class DatabaseManager:
    def __init__(self, db_path: str = None):
        if db_path is None:
            app_dir = os.path.dirname(os.path.abspath(__file__))
            data_dir = os.path.join(app_dir, "data")
            os.makedirs(data_dir, exist_ok=True)
            self.db_path = os.path.join(data_dir, "legal_assistant.db")
        else:
            self.db_path = db_path
        
        self.init_database()
    
    def get_connection(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def init_database(self):
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS laws (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                category TEXT NOT NULL,
                content TEXT NOT NULL,
                publish_date TEXT,
                update_date TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS cases (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                type TEXT NOT NULL,
                brief TEXT,
                full_text TEXT,
                court TEXT,
                judgment_date TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS contracts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                content TEXT NOT NULL,
                create_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS favorites (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                type TEXT NOT NULL,
                item_id INTEGER NOT NULL,
                note TEXT,
                create_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(type, item_id)
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT
            )
        ''')
        
        self._init_sample_data(cursor)
        
        conn.commit()
        conn.close()
    
    def _init_sample_data(self, cursor):
        cursor.execute("SELECT COUNT(*) FROM laws")
        if cursor.fetchone()[0] == 0:
            laws_data = [
                ("中华人民共和国宪法", "宪法", "中华人民共和国宪法\n\n序言\n中国是世界上历史最悠久的国家之一。中国各族人民共同创造了光辉灿烂的文化，具有光荣的革命传统。\n\n第一章 总纲\n第一条 中华人民共和国是工人阶级领导的、以工农联盟为基础的人民民主专政的社会主义国家。\n社会主义制度是中华人民共和国的根本制度。中国共产党领导是中国特色社会主义最本质的特征。禁止任何组织或者个人破坏社会主义制度。", "2018-03-11", "2018-03-11"),
                ("中华人民共和国民法典", "民法典", "中华人民共和国民法典\n\n第一编 总则\n第一章 基本规定\n第一条 为了保护民事主体的合法权益，调整民事关系，维护社会和经济秩序，适应中国特色社会主义发展要求，弘扬社会主义核心价值观，根据宪法，制定本法。\n第二条 民法调整平等主体的自然人、法人和非法人组织之间的人身关系和财产关系。", "2020-05-28", "2021-01-01"),
                ("中华人民共和国刑法", "刑法", "中华人民共和国刑法\n\n第一编 总则\n第一章 刑法的任务、基本原则和适用范围\n第一条 为了惩罚犯罪，保护人民，根据宪法，结合我国同犯罪作斗争的具体经验及实际情况，制定本法。\n第二条 中华人民共和国刑法的任务，是用刑罚同一切犯罪行为作斗争，以保卫国家安全，保卫人民民主专政的政权和社会主义制度，保护国有财产和劳动群众集体所有的财产，保护公民私人所有的财产，保护公民的人身权利、民主权利和其他权利，维护社会秩序、经济秩序，保障社会主义建设事业的顺利进行。", "2020-12-26", "2021-03-01"),
                ("中华人民共和国劳动法", "劳动法", "中华人民共和国劳动法\n\n第一章 总则\n第一条 为了保护劳动者的合法权益，调整劳动关系，建立和维护适应社会主义市场经济的劳动制度，促进经济发展和社会进步，根据宪法，制定本法。\n第二条 在中华人民共和国境内的企业、个体经济组织（以下统称用人单位）和与之形成劳动关系的劳动者，适用本法。", "2018-12-29", "2018-12-29"),
                ("中华人民共和国劳动合同法", "劳动法", "中华人民共和国劳动合同法\n\n第一章 总则\n第一条 为了完善劳动合同制度，明确劳动合同双方当事人的权利和义务，保护劳动者的合法权益，构建和发展和谐稳定的劳动关系，制定本法。\n第二条 中华人民共和国境内的企业、个体经济组织、民办非企业单位等组织（以下称用人单位）与劳动者建立劳动关系，订立、履行、变更、解除或者终止劳动合同，适用本法。", "2012-12-28", "2013-07-01"),
            ]
            cursor.executemany('''
                INSERT INTO laws (title, category, content, publish_date, update_date)
                VALUES (?, ?, ?, ?, ?)
            ''', laws_data)
        
        cursor.execute("SELECT COUNT(*) FROM cases")
        if cursor.fetchone()[0] == 0:
            cases_data = [
                ("张某与李某买卖合同纠纷案", "民事", "原告张某向法院起诉，要求被告李某支付货款及违约金。", "原告张某诉称：2023年1月15日，原被告签订《货物买卖合同》，约定原告向被告供应货物，被告支付货款。原告依约履行了供货义务，但被告未按约定支付货款。\n\n法院经审理查明：...\n\n判决如下：\n一、被告李某于本判决生效之日起十日内支付原告张某货款人民币XX万元；\n二、被告李某于本判决生效之日起十日内支付原告张某违约金...", "北京市朝阳区人民法院", "2023-06-15"),
                ("王某劳动争议案", "劳动争议", "劳动者王某主张用人单位支付违法解除劳动合同赔偿金。", "申请人王某于2020年3月入职被申请人某科技公司，担任软件工程师职务。2023年5月，被申请人以申请人严重违反公司规章制度为由解除劳动合同。\n\n仲裁委经审理认为：...\n\n裁决如下：\n被申请人支付申请人违法解除劳动合同赔偿金共计XX万元。", "北京市劳动人事争议仲裁委员会", "2023-08-20"),
                ("陈某故意伤害案", "刑事", "被告人陈某因故意伤害他人被提起公诉。", "公诉机关指控：2023年3月10日，被告人陈某因琐事与被害人刘某发生争执，后持刀将刘某捅伤，经鉴定为重伤二级。\n\n法院经审理认为：...\n\n判决如下：\n被告人陈某犯故意伤害罪，判处有期徒刑三年，缓刑四年。", "上海市浦东新区人民法院", "2023-07-10"),
            ]
            cursor.executemany('''
                INSERT INTO cases (title, type, brief, full_text, court, judgment_date)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', cases_data)
        
        cursor.execute("SELECT COUNT(*) FROM contracts")
        if cursor.fetchone()[0] == 0:
            contracts_data = [
                ("劳动合同模板", "劳动合同", "劳动合同\n\n甲方（用人单位）：_______________________\n法定代表人：___________________________\n地址：_________________________________\n\n乙方（劳动者）：_________________________\n身份证号：_____________________________\n住址：_________________________________\n\n根据《中华人民共和国劳动法》、《中华人民共和国劳动合同法》等法律法规的规定，甲乙双方本着平等自愿、协商一致的原则，签订本合同。\n\n第一条 合同期限\n本合同期限为____年，自____年__月__日起至____年__月__日止。\n\n第二条 工作内容和工作地点\n1. 乙方同意根据甲方工作需要，担任________岗位工作。\n2. 工作地点：_________________________。\n\n第三条 劳动报酬\n1. 甲方每月____日以货币形式支付乙方工资，月工资为____元。\n2. 甲方根据经营状况和乙方表现，可适当调整乙方工资。\n\n第四条 社会保险\n甲乙双方按国家和当地政府规定参加社会保险。\n\n第五条 劳动保护和劳动条件\n甲方为乙方提供符合国家规定的劳动安全卫生条件和必要的劳动防护用品。\n\n第六条 合同的解除和终止\n1. 经双方协商一致，本合同可以解除。\n2. 乙方提前三十日以书面形式通知甲方，可以解除劳动合同。\n\n第七条 其他\n1. 本合同未尽事宜，按国家有关规定执行。\n2. 本合同一式两份，甲乙双方各执一份。\n\n甲方（盖章）：___________  乙方（签字）：___________\n____年__月__日              ____年__月__日"),
                ("房屋租赁合同模板", "租赁合同", "房屋租赁合同\n\n出租方（甲方）：_______________________\n身份证号：_____________________________\n\n承租方（乙方）：_______________________\n身份证号：_____________________________\n\n根据《中华人民共和国民法典》及相关法律法规的规定，甲乙双方在平等、自愿、公平、诚实信用的基础上，就房屋租赁事宜达成如下协议：\n\n第一条 房屋基本情况\n甲方将位于_________________________的房屋出租给乙方使用。\n\n第二条 租赁期限\n租赁期限自____年__月__日至____年__月__日。\n\n第三条 租金及支付方式\n1. 每月租金为人民币____元整。\n2. 租金按____支付，乙方应于每期开始前____日内支付。\n\n第四条 押金\n乙方应向甲方支付押金人民币____元整，租赁期满后退还。\n\n第五条 房屋使用及维护\n1. 乙方应合理使用房屋及其附属设施。\n2. 租赁期间，房屋的日常维修由____方负责。\n\n第六条 违约责任\n1. 任何一方违反本合同约定，应向对方支付违约金____元。\n2. 乙方逾期支付租金的，应按日支付逾期金额的____%作为违约金。\n\n第七条 其他约定\n_____________________________________\n\n第八条 争议解决\n因本合同发生的争议，双方应协商解决；协商不成的，可向房屋所在地人民法院起诉。\n\n甲方（签字）：___________  乙方（签字）：___________\n____年__月__日              ____年__月__日"),
                ("买卖合同模板", "买卖合同", "买卖合同\n\n卖方（甲方）：_______________________\n法定代表人：_________________________\n地址：_________________________________\n\n买方（乙方）：_______________________\n法定代表人：_________________________\n地址：_________________________________\n\n根据《中华人民共和国民法典》及相关法律法规的规定，甲乙双方本着平等自愿、协商一致的原则，签订本合同。\n\n第一条 产品名称、数量、价格\n| 产品名称 | 规格型号 | 数量 | 单价 | 金额 |\n|----------|----------|------|------|------|\n|          |          |      |      |      |\n|          |          |      |      |      |\n\n第二条 质量标准\n产品质量应符合国家标准/行业标准/双方约定标准。\n\n第三条 交货方式\n1. 交货时间：____年__月__日前。\n2. 交货地点：_________________________。\n\n第四条 付款方式\n1. 本合同总价款为人民币____元整。\n2. 付款方式：_________________________。\n\n第五条 验收标准\n乙方应在收到货物后____日内进行验收。\n\n第六条 违约责任\n1. 甲方逾期交货的，应按日支付逾期交货金额的____%作为违约金。\n2. 乙方逾期付款的，应按日支付逾期付款金额的____%作为违约金。\n\n第七条 争议解决\n因本合同发生的争议，双方应协商解决；协商不成的，按下列第____种方式解决：\n1. 提交____仲裁委员会仲裁；\n2. 依法向人民法院起诉。\n\n第八条 其他\n本合同一式两份，甲乙双方各执一份，自双方签字盖章之日起生效。\n\n甲方（盖章）：___________  乙方（盖章）：___________\n法定代表人（签字）：_____  法定代表人（签字）：_____\n____年__月__日              ____年__月__日"),
            ]
            cursor.executemany('''
                INSERT INTO contracts (name, category, content)
                VALUES (?, ?, ?)
            ''', contracts_data)
    
    def get_laws(self, category: str = None, search_keyword: str = None) -> List[Dict]:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        query = "SELECT id, title, category, content, publish_date, update_date FROM laws WHERE 1=1"
        params = []
        
        if category:
            query += " AND category = ?"
            params.append(category)
        
        if search_keyword:
            query += " AND (title LIKE ? OR content LIKE ?)"
            params.append(f"%{search_keyword}%")
            params.append(f"%{search_keyword}%")
        
        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()
        
        return [dict(row) for row in rows]
    
    def get_law_by_id(self, law_id: int) -> Optional[Dict]:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM laws WHERE id = ?", (law_id,))
        row = cursor.fetchone()
        conn.close()
        
        return dict(row) if row else None
    
    def get_law_categories(self) -> List[str]:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT DISTINCT category FROM laws ORDER BY category")
        rows = cursor.fetchall()
        conn.close()
        
        return [row[0] for row in rows]
    
    def get_cases(self, case_type: str = None, search_keyword: str = None) -> List[Dict]:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        query = "SELECT id, title, type, brief, full_text, court, judgment_date FROM cases WHERE 1=1"
        params = []
        
        if case_type:
            query += " AND type = ?"
            params.append(case_type)
        
        if search_keyword:
            query += " AND (title LIKE ? OR brief LIKE ? OR full_text LIKE ?)"
            params.append(f"%{search_keyword}%")
            params.append(f"%{search_keyword}%")
            params.append(f"%{search_keyword}%")
        
        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()
        
        return [dict(row) for row in rows]
    
    def get_case_by_id(self, case_id: int) -> Optional[Dict]:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM cases WHERE id = ?", (case_id,))
        row = cursor.fetchone()
        conn.close()
        
        return dict(row) if row else None
    
    def get_case_types(self) -> List[str]:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT DISTINCT type FROM cases ORDER BY type")
        rows = cursor.fetchall()
        conn.close()
        
        return [row[0] for row in rows]
    
    def get_contracts(self, category: str = None, search_keyword: str = None) -> List[Dict]:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        query = "SELECT id, name, category, content, create_time FROM contracts WHERE 1=1"
        params = []
        
        if category:
            query += " AND category = ?"
            params.append(category)
        
        if search_keyword:
            query += " AND (name LIKE ? OR content LIKE ?)"
            params.append(f"%{search_keyword}%")
            params.append(f"%{search_keyword}%")
        
        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()
        
        return [dict(row) for row in rows]
    
    def get_contract_by_id(self, contract_id: int) -> Optional[Dict]:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM contracts WHERE id = ?", (contract_id,))
        row = cursor.fetchone()
        conn.close()
        
        return dict(row) if row else None
    
    def get_contract_categories(self) -> List[str]:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT DISTINCT category FROM contracts ORDER BY category")
        rows = cursor.fetchall()
        conn.close()
        
        return [row[0] for row in rows]
    
    def add_favorite(self, item_type: str, item_id: int, note: str = "") -> bool:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT OR IGNORE INTO favorites (type, item_id, note)
                VALUES (?, ?, ?)
            ''', (item_type, item_id, note))
            conn.commit()
            result = cursor.rowcount > 0
        except sqlite3.IntegrityError:
            result = False
        finally:
            conn.close()
        
        return result
    
    def remove_favorite(self, item_type: str, item_id: int) -> bool:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            DELETE FROM favorites WHERE type = ? AND item_id = ?
        ''', (item_type, item_id))
        conn.commit()
        result = cursor.rowcount > 0
        conn.close()
        
        return result
    
    def is_favorite(self, item_type: str, item_id: int) -> bool:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id FROM favorites WHERE type = ? AND item_id = ?
        ''', (item_type, item_id))
        row = cursor.fetchone()
        conn.close()
        
        return row is not None
    
    def update_favorite_note(self, item_type: str, item_id: int, note: str) -> bool:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            UPDATE favorites SET note = ? WHERE type = ? AND item_id = ?
        ''', (note, item_type, item_id))
        conn.commit()
        result = cursor.rowcount > 0
        conn.close()
        
        return result
    
    def get_favorites(self, item_type: str = None) -> List[Dict]:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        query = "SELECT id, type, item_id, note, create_time FROM favorites WHERE 1=1"
        params = []
        
        if item_type:
            query += " AND type = ?"
            params.append(item_type)
        
        query += " ORDER BY create_time DESC"
        
        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()
        
        result = []
        for row in rows:
            item = dict(row)
            if item['type'] == 'law':
                item['detail'] = self.get_law_by_id(item['item_id'])
            elif item['type'] == 'case':
                item['detail'] = self.get_case_by_id(item['item_id'])
            elif item['type'] == 'contract':
                item['detail'] = self.get_contract_by_id(item['item_id'])
            result.append(item)
        
        return result
    
    def get_favorite_note(self, item_type: str, item_id: int) -> Optional[str]:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT note FROM favorites WHERE type = ? AND item_id = ?
        ''', (item_type, item_id))
        row = cursor.fetchone()
        conn.close()
        
        return row[0] if row else None
    
    def get_setting(self, key: str, default: str = None) -> Optional[str]:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT value FROM settings WHERE key = ?", (key,))
        row = cursor.fetchone()
        conn.close()
        
        return row[0] if row else default
    
    def set_setting(self, key: str, value: str) -> bool:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT OR REPLACE INTO settings (key, value)
                VALUES (?, ?)
            ''', (key, value))
            conn.commit()
            result = True
        except Exception:
            result = False
        finally:
            conn.close()
        
        return result
    
    def export_database(self, export_path: str) -> bool:
        try:
            shutil.copy2(self.db_path, export_path)
            return True
        except Exception:
            return False
    
    def import_database(self, import_path: str) -> bool:
        if not os.path.exists(import_path):
            return False
        
        try:
            shutil.copy2(import_path, self.db_path)
            return True
        except Exception:
            return False
    
    def get_statistics(self) -> Dict[str, int]:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        stats = {}
        
        cursor.execute("SELECT COUNT(*) FROM laws")
        stats['laws_count'] = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM cases")
        stats['cases_count'] = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM contracts")
        stats['contracts_count'] = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM favorites")
        stats['favorites_count'] = cursor.fetchone()[0]
        
        conn.close()
        
        return stats
