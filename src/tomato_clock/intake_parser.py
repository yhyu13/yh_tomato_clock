import re
from dataclasses import dataclass
from typing import Optional
from .board_engine import HorizonLevel

@dataclass
class ParseResult:
    original_text: str
    clean_title: str
    suggested_level: HorizonLevel
    category: str = "WORK_FOCUS"  # MORNING_ROUTINE, SLEEP_ROUTINE, WORK_FOCUS, AGENT_COLLAB
    interval_check_minutes: Optional[int] = None
    has_agent_blocker: bool = False
    blocker_description: str = ""
    suggested_focus_duration: int = 25  # 建议专注时长(分钟)

class IntakeParser:
    def parse(self, text: str) -> ParseResult:
        text = text.strip()
        lower = text.lower()

        # 默认级别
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

        # 类别识别
        category = "WORK_FOCUS"
        suggested_duration = 25

        if any(k in text for k in ("早起", "晨间", "温水", "拉伸", "人体操作手册", "脊椎", "深呼吸", "唤醒")):
            category = "MORNING_ROUTINE"
            suggested_duration = 10
        elif any(k in text for k in ("睡前", "睡觉", "哄睡", "助眠", "放松", "晚间冥想", "放下手机")):
            category = "SLEEP_ROUTINE"
            suggested_duration = 15
        elif any(k in lower for k in ("agent", "workbuddy", "brainstorm", "脑暴", "idea", "对齐", "check")):
            category = "AGENT_COLLAB"

        # 匹配 Agent 协同与阻塞意图
        has_agent = (category == "AGENT_COLLAB") or any(k in lower for k in ("agent", "workbuddy", "brainstorm", "脑暴", "idea", "对齐"))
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
            category=category,
            interval_check_minutes=interval_minutes,
            has_agent_blocker=has_agent,
            blocker_description=blocker_desc,
            suggested_focus_duration=suggested_duration
        )
