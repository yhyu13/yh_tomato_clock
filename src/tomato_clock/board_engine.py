import json
import os
import uuid
from datetime import datetime, timedelta, timezone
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
    ARCHIVED = "ARCHIVED"  # D-007: human-confirmed dead-list archival

@dataclass
class BoardItem:
    id: str
    level: HorizonLevel
    title: str
    status: ItemStatus = ItemStatus.PENDING
    created_at: str = ""
    metadata: Optional[Dict[str, Any]] = None
    archived_at: str = ""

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
            metadata=data.get("metadata", {}),
            archived_at=data.get("archived_at", "")
        )

class BoardEngine:
    """Two-tier board store.

    ``storage_path=":memory:"`` is a real in-memory mode: no file is created.
    Any other path is a JSON persistence file. This distinction matters because
    tests historically passed ``":memory:"`` and silently created a literal
    file of that name in the repository root (see spec D-05).
    """

    MEMORY_PATH = ":memory:"
    DEAD_AFTER_DAYS = 14  # D-007: untouched active items older than this are dead-list candidates

    def __init__(self, storage_path: str = ".scratch/board_data.json"):
        self.storage_path = storage_path
        self._in_memory = storage_path == self.MEMORY_PATH
        self._items: Dict[str, BoardItem] = {}
        self._load()

    def _load(self):
        if self._in_memory:
            return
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
        """Persist atomically: write to a temp file then os.replace.

        Council finding F1-3: the previous direct truncate-and-write could
        leave a half-written JSON file after a crash. ``os.replace`` is atomic
        on POSIX and Windows, so readers always see a complete snapshot.
        """
        if self._in_memory:
            return
        parent = os.path.dirname(os.path.abspath(self.storage_path))
        os.makedirs(parent, exist_ok=True)
        tmp_path = f"{self.storage_path}.tmp"
        with open(tmp_path, "w", encoding="utf-8") as f:
            json.dump({
                "items": [item.to_dict() for item in self._items.values()]
            }, f, ensure_ascii=False, indent=2)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, self.storage_path)

    def add_item(
        self,
        level: HorizonLevel,
        title: str,
        status: ItemStatus = ItemStatus.PENDING,
        metadata: Optional[Dict[str, Any]] = None
    ) -> BoardItem:
        # D-05: the GUI re-seeds defaults on every launch and the intake dock
        # can be submitted repeatedly. Return the existing item rather than
        # creating an indistinguishable duplicate in the same level.
        existing = next(
            (it for it in self._items.values()
             if it.level == level and it.title == title),
            None,
        )
        if existing is not None:
            return existing

        item_id = str(uuid.uuid4())[:8]
        item = BoardItem(
            id=item_id,
            level=level,
            title=title,
            status=status,
            created_at=datetime.now(timezone.utc).isoformat(),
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

    # ------------------------------------------------------------------
    # D-007 / D-016: "eat dead lists" policy + measurable clearance rate
    # ------------------------------------------------------------------
    @staticmethod
    def _parse_timestamp(value: str) -> Optional[datetime]:
        """Parse an ISO-8601 timestamp; return None if missing/invalid.

        Legacy items with no ``created_at`` are deliberately NOT treated as
        dead, so old data is never silently flagged (human-in-the-loop).
        """
        if not value:
            return None
        try:
            dt = datetime.fromisoformat(value)
            return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
        except (TypeError, ValueError):
            return None

    def find_dead_items(
        self,
        dead_after_days: int = DEAD_AFTER_DAYS,
        now: Optional[datetime] = None,
    ) -> List[BoardItem]:
        """Return active items untouched for more than ``dead_after_days``.

        Args:
            dead_after_days: Age threshold in days (default 14).
            now: Injectable reference clock (UTC-aware or naive).

        Returns:
            Sorted list of dead-list candidate BoardItem objects.
        """
        ref = now or datetime.now(timezone.utc)
        if ref.tzinfo is None:
            ref = ref.replace(tzinfo=timezone.utc)
        cutoff = ref - timedelta(days=dead_after_days)
        dead = []
        for item in self._items.values():
            if item.status in (ItemStatus.DONE, ItemStatus.REJECTED, ItemStatus.ARCHIVED):
                continue
            created = self._parse_timestamp(item.created_at)
            if created is not None and created < cutoff:
                dead.append(item)
        return sorted(dead, key=lambda it: it.created_at)

    def archive_item(self, item_id: str) -> bool:
        """Archive a single item after human confirmation."""
        item = self._items.get(item_id)
        if item is None:
            return False
        item.status = ItemStatus.ARCHIVED
        item.archived_at = datetime.now(timezone.utc).isoformat()
        self._save()
        return True

    def archive_dead_items(
        self,
        dead_after_days: int = DEAD_AFTER_DAYS,
        now: Optional[datetime] = None,
    ) -> List[BoardItem]:
        """Archive all dead-list candidates after human confirmation."""
        archived = []
        for item in self.find_dead_items(dead_after_days=dead_after_days, now=now):
            self.archive_item(item.id)
            archived.append(item)
        return archived

    def dead_list_stats(
        self,
        dead_after_days: int = DEAD_AFTER_DAYS,
        now: Optional[datetime] = None,
    ) -> Dict[str, Any]:
        """Return counts and the dead-list clearance rate (D-016 success metric).

        ``clearance_rate = archived / (archived + currently_dead)``; returns 1.0
        when no dead items exist or have ever been archived.
        """
        dead = len(self.find_dead_items(dead_after_days=dead_after_days, now=now))
        archived = sum(1 for it in self._items.values() if it.status == ItemStatus.ARCHIVED)
        denominator = dead + archived
        return {
            "dead": dead,
            "archived": archived,
            "total": len(self._items),
            "clearance_rate": 1.0 if denominator == 0 else round(archived / denominator, 4),
        }

    def export_snapshot(self, export_path: str) -> str:
        """Write a full local JSON snapshot (D-011); return the path written.

        Uses the same atomic temp + fsync + os.replace pattern as ``_save``.
        """
        parent = os.path.dirname(os.path.abspath(export_path))
        os.makedirs(parent, exist_ok=True)
        tmp_path = f"{export_path}.tmp"
        payload = {
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "stats": self.dead_list_stats(),
            "items": [item.to_dict() for item in self._items.values()],
        }
        with open(tmp_path, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, export_path)
        return export_path
