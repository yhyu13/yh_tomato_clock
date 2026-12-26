from enum import Enum
from dataclasses import dataclass
from typing import Dict, Optional, Tuple
from .board_engine import BoardEngine, HorizonLevel, ItemStatus

class BriefingType(str, Enum):
    HOURLY = "HOURLY"             # 整点报 / 每小时小结
    MORNING = "MORNING"           # 上午报 (11:30 阶段小结)
    NOON = "NOON"                 # 中午报 (14:00 午后开工重点)
    EVENING = "EVENING"           # 晚报 (18:30 收官盘点)
    MORNING_HABIT = "MORNING_HABIT" # 晨间习惯 · 人体操作手册
    SLEEP_SOOTHE = "SLEEP_SOOTHE"   # 夜间哄睡 · 减压助眠

# Single source of truth for the auto-scheduled briefings (seed spec / B3).
# Keys are (hour, minute) in local wall-clock time; values are the briefing
# type to generate at that slot. The scheduler imports this mapping instead
# of duplicating the 11:30 / 14:00 / 18:30 times.
SCHEDULED_BRIEFINGS: Dict[Tuple[int, int], BriefingType] = {
    (11, 30): BriefingType.MORNING,   # 上午报
    (14, 0): BriefingType.NOON,       # 中午报
    (18, 30): BriefingType.EVENING,   # 晚报
}

@dataclass
class BriefingContent:
    brief_type: BriefingType
    title: str
    markdown_summary: str
    spoken_script: str

class BriefingEngine:
    def __init__(self, board_engine: BoardEngine):
        self.board = board_engine

    def generate_brief(
        self,
        brief_type: BriefingType,
        completed_pomodoros_hour: int = 0,
        total_pomodoros_today: int = 0
    ) -> BriefingContent:
        today_items = self.board.get_items(HorizonLevel.TODAY)
        done_today = [i for i in today_items if i.status == ItemStatus.DONE]
        in_progress_today = [i for i in today_items if i.status in (ItemStatus.IN_PROGRESS, ItemStatus.PENDING)]
        blockers = self.board.get_active_blockers()

        if brief_type == BriefingType.HOURLY:
            title = "⏱️ 小时小结 / 节律脉冲"
            md_lines = [
                f"### {title}",
                f"- **过去一小时专注**: 完成 {completed_pomodoros_hour} 个番茄钟",
                f"- **今日累计专注**: {total_pomodoros_today} 个番茄钟",
                f"- **进行中任务**: {len(in_progress_today)} 项",
            ]
            for it in in_progress_today[:3]:
                md_lines.append(f"  - {it.title}")

            if blockers:
                md_lines.append(f"- **⚠️ 当前阻塞点**: {len(blockers)} 项")
                for bl in blockers[:2]:
                    md_lines.append(f"  - 阻塞: {bl.title}")

            speech = f"整点报：过去一小时你完成了 {completed_pomodoros_hour} 个番茄钟，今日累计 {total_pomodoros_today} 个。"
            if in_progress_today:
                speech += f" 当前正在推进的是：{in_progress_today[0].title}。"
            if blockers:
                speech += f" 注意，当前存在阻塞点：{blockers[0].title}，请注意与 Agent 保持对齐。"
            else:
                speech += " 前方无阻塞，继续保持心流。"

        elif brief_type == BriefingType.MORNING:
            title = "🌅 上午阶段性战报"
            md_lines = [
                f"### {title}",
                f"- **上午斩获**: 已搞定 {len(done_today)} 项任务",
                f"- **累计番茄**: {total_pomodoros_today} 个",
            ]
            speech = f"上午小结：截至目前你已累计专注 {total_pomodoros_today} 个番茄，搞定了 {len(done_today)} 项任务。"
            if in_progress_today:
                speech += f" 中午前建议收尾：{in_progress_today[0].title}。"

        elif brief_type == BriefingType.NOON:
            title = "☀️ 午后开工指南"
            md_lines = [
                f"### {title}",
                f"- **下午核心目标**: {in_progress_today[0].title if in_progress_today else '暂无指定重点'}",
                f"- **关键卡点**: {len(blockers)} 项",
            ]
            speech = f"午后复工提醒：休整结束。下午攻坚的第一重点是：{in_progress_today[0].title if in_progress_today else '检视今日任务'}。"
            if blockers:
                speech += f" 优先解除卡点：{blockers[0].title}。"

        elif brief_type == BriefingType.EVENING:
            title = "🌙 晚间复盘晚报"
            md_lines = [
                f"### {title}",
                f"- **今日圆满达成**: {len(done_today)} 项任务",
                f"- **今日专注总计**: {total_pomodoros_today} 个番茄钟",
                f"- **待遗留或阻塞**: {len(blockers)} 项",
            ]
            speech = f"晚报盘点：今天辛苦了！今日累计专注 {total_pomodoros_today} 个番茄，完成了 {len(done_today)} 项任务。"
            if blockers:
                speech += f" 遗留阻塞点还有 {len(blockers)} 项，已沉淀入决策库，明早继续攻坚。"
            else:
                speech += " 所有阻塞点清零，战果辉煌！"

        elif brief_type == BriefingType.MORNING_HABIT:
            title = "🧘 晨间习惯 · 人体操作手册"
            md_lines = [
                f"### {title}",
                "- **生物钟校准**: 晨起饮水 300ml，激活肠胃代谢",
                "- **神经系统激活**: 远眺自然光 3 分钟，深呼吸 5 次",
                "- **体态对齐**: 伸展脊椎与颈肩，远离久坐损伤",
                "- **今日首要心流**: 明确本日唯一最重要的必达事项"
            ]
            speech = "晨间人体操作手册启动：请温水饮水三百毫升，让身体机能自然苏醒。远眺自然光，伸展脊椎，对齐今日最重要的唯一心流。"

        elif brief_type == BriefingType.SLEEP_SOOTHE:
            title = "✨ 夜间哄睡 · 减压助眠通道"
            md_lines = [
                f"### {title}",
                "- **思维卸载**: 今日工作已安全结项封存，无需思虑",
                "- **环境降噪**: 调暗光线，放下手机与屏幕",
                "- **白噪音与呼吸**: 4-7-8 节律呼吸，全身肌肉渐进式放松",
                "- **明日交接**: 无论有多少未完之事，明天是全新的一天"
            ]
            speech = "夜间哄睡播报：今日的工作和决策已安全归档，请彻底卸下思虑。放下手机，闭上双眼，跟随呼吸放慢心跳，安心入眠。"

        else:
            title = "📢 节律通报"
            md_lines = [f"### {title}", "节律更新"]
            speech = "节律已更新。"

        return BriefingContent(
            brief_type=brief_type,
            title=title,
            markdown_summary="\n".join(md_lines),
            spoken_script=speech
        )
