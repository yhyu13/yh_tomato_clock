import json
import os
import uuid
from enum import Enum
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict

class HorizonLevel(str, Enum):
    TODAY = "TODAY"         # 今日任务 Tasklist
    WEEK = "WEEK"           # 本周阶段 Phase
    MONTH = "MONTH"         # 本月里程碑 Milestone
    BLOCKER = "BLOCKER"     # 阻塞点与待决策事项 Decision Tree / Blocker

class ItemStatus(str, Enum):
    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    WAITING_AGENT = "WAITING_AGENT"
    DONE = "DONE"
    REJECTED = "REJECTED"

@dataclass
class BoardItem:
    id: str
    level: HorizonLevel
    title: str
    status: ItemStatus = ItemStatus.PENDING
    created_at: str = ""
    metadata: Optional[Dict[str, Any]] = None

    def to_dict(self) -> Dict[str, Any]:
        d = asdict(self)
        d["level"] = self.level.value if isinstance(self.level, HorizonLevel) else self.level
        d["status"] = self.status.value if isinstance(self.status, ItemStatus) else self.status
        return d

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "BoardItem":
        return cls(
            id=data["id"],
            level=HorizonLevel(data["level"]),
            title=data["title"],
            status=ItemStatus(data["status"]),
            created_at=data.get("created_at", ""),
            metadata=data.get("metadata", {})
        )

class BoardEngine:
    def __init__(self, storage_path: str = ".scratch/board_data.json"):
        self.storage_path = storage_path
        self._items: Dict[str, BoardItem] = {}
        self._load()

    def _load(self):
        if not os.path.exists(self.storage_path):
            return
        try:
            with open(self.storage_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                for item_dict in data.get("items", []):
                    item = BoardItem.from_dict(item_dict)
                    self._items[item.id] = item
        except Exception:
            self._items = {}

    def _save(self):
        os.makedirs(os.path.dirname(os.path.abspath(self.storage_path)), exist_ok=True)
        with open(self.storage_path, "w", encoding="utf-8") as f:
            json.dump({
                "items": [item.to_dict() for item in self._items.values()]
            }, f, ensure_ascii=False, indent=2)

    def add_item(
        self,
        level: HorizonLevel,
        title: str,
        status: ItemStatus = ItemStatus.PENDING,
        metadata: Optional[Dict[str, Any]] = None
    ) -> BoardItem:
        item_id = str(uuid.uuid4())[:8]
        item = BoardItem(
            id=item_id,
            level=level,
            title=title,
            status=status,
            metadata=metadata or {}
        )
        self._items[item.id] = item
        self._save()
        return item

    def update_status(self, item_id: str, new_status: ItemStatus) -> bool:
        if item_id in self._items:
            self._items[item_id].status = new_status
            self._save()
            return True
        return False

    def get_item(self, item_id: str) -> Optional[BoardItem]:
        return self._items.get(item_id)

    def get_items(self, level: HorizonLevel) -> List[BoardItem]:
        return [item for item in self._items.values() if item.level == level]

    def get_active_blockers(self) -> List[BoardItem]:
        return [
            item for item in self._items.values()
            if item.level == HorizonLevel.BLOCKER and item.status != ItemStatus.DONE
        ]

    def get_all_items(self) -> List[BoardItem]:
        return list(self._items.values())
