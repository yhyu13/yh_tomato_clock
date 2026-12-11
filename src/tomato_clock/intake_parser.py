import re
from dataclasses import dataclass
from typing import Optional
from .board_engine import HorizonLevel

@dataclass
class ParseResult:
    original_text: str
    clean_title: str
    suggested_level: HorizonLevel
    interval_check_minutes: Optional[int] = None
    has_agent_blocker: bool = False
    blocker_description: str = ""

class IntakeParser:
    def parse(self, text: str) -> ParseResult:
        text = text.strip()
        lower = text.lower()

        level = HorizonLevel.TODAY
        if any(k in text for k in ("本月", "每月", "里程碑", "milestone")):
            level = HorizonLevel.MONTH
        elif any(k in text for k in ("本周", "每周", "phase", "阶段")):
            level = HorizonLevel.WEEK

        # 匹配检查间隔，例如 “每隔10分钟”, “每10分钟”, “每隔 15 分钟”
        interval_minutes = None
        match_interval = re.search(r"每(?:隔)?\s*(\d+)\s*分钟", text)
        if match_interval:
            interval_minutes = int(match_interval.group(1))

        # 匹配 Agent 协同与阻塞意图
        has_agent = any(k in lower for k in ("agent", "workbuddy", "brainstorm", "脑暴", "idea", "对齐"))
        blocker_desc = ""
        if has_agent:
            if "brainstorm" in lower or "脑暴" in text:
                blocker_desc = "等待 Agent 持续产出与 brainstorm 创意"
            else:
                blocker_desc = "等待与 Agent 对齐阶段性成果"

        clean_title = text
        # 清理多余前缀
        for prefix in ("今日任务", "本周任务", "本月任务", "阶段：", "里程碑：", "task list", "phase", "milestone"):
            clean_title = re.sub(f"^{prefix}[:：]?\\s*", "", clean_title, flags=re.IGNORECASE)

        return ParseResult(
            original_text=text,
            clean_title=clean_title,
            suggested_level=level,
            interval_check_minutes=interval_minutes,
            has_agent_blocker=has_agent,
            blocker_description=blocker_desc
        )
