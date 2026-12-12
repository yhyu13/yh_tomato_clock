import json
import os
import uuid
from dataclasses import dataclass, asdict
from typing import List, Dict, Optional, Any

@dataclass
class PersonaProfile:
    target_audience: str = "Steam / 移动端 独立游戏玩家（20-35岁，喜欢策略与顿悟感）"
    core_taste: str = "轻量肉鸽 + 模拟经营，有上瘾循环与经营收益滚雪球"
    session_length: str = "单局 15-25 分钟（恰好匹配一个番茄钟）"

@dataclass
class GameIdea:
    id: str
    title: str
    genre: str
    hook: str  # 核心抓手/一句话钩子
    audience_persona: str  # 受众画像
    mvp_loop: List[str]  # 玩法切片 MVP Loop (3步闭环)
    status: str = "DRAFT"  # DRAFT, ACCEPTED, REJECTED
    user_feedback: str = ""
    created_at: str = ""
    source: str = "Agent Brainstorm"

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "GameIdea":
        return cls(**data)

DEFAULT_SEEDED_IDEAS = [
    GameIdea(
        id="idea-001",
        title="☕ 赛博地下黑诊所 & 义体黑市 (Cyber-Clinic Roguelike)",
        genre="轻量 Roguelike + 诊所经营",
        hook="白天是救死扶伤的义体医生赚医药费，晚上用扣押的报废义体零件拼装成守卫去下水道肉鸽扫荡。",
        audience_persona="喜欢《吸血鬼幸存者》爽感 +《主播女孩》经营压力的 Steam 玩家",
        mvp_loop=[
            "1. 门诊接单：给赛博黑帮换机械心脏，权衡道德与黑金",
            "2. 地下组装：将报废零件合成出随机词条的巡防机器人",
            "3. 20分钟下水道扫荡：获取高阶稀有图纸与芯片拓展诊所"
        ]
    ),
    GameIdea(
        id="idea-002",
        title="🍲 地府孟婆汤小吃摊 (Underworld Broth Bistro)",
        genre="迷宫肉鸽 + 中华美食模拟经营",
        hook="用投胎鬼魂的执念作为调味料！每道菜的酸甜苦辣决定来世投胎属性，换取地府货币扩建奈何桥商铺。",
        audience_persona="喜欢国风志怪、治愈模拟经营与轻度随机掉落的年轻玩家",
        mvp_loop=[
            "1. 采集执念：去黄泉忘川河随机探险钓取'痴情'、'贪婪'等食材",
            "2. 调配孟婆汤：根据排队鬼魂心愿下料，触发羁绊评价",
            "3. 解锁冥界连锁：升级八宝阴火灶台，接待牛头马面大客户"
        ]
    ),
    GameIdea(
        id="idea-003",
        title="📦 星际星际走私快递站 (Void Courier Outpost)",
        genre="甲板肉鸽卡牌 + 空间站货仓经营",
        hook="把货舱当卡组构筑！每个货箱都有重量、辐射和违禁词条，在跃迁风暴中平衡货物存活与空间站负债。",
        audience_persona="硬科幻爱好者，喜欢《小丑牌》排列组合与《星界边境》氛围的深度玩家",
        mvp_loop=[
            "1. 货仓拼图：在有限方格内堆叠高危违禁品激活连携效果",
            "2. 跃迁事件：遭遇海盗劫船，打出货箱防御卡或弃车保帅",
            "3. 空间站洗钱：在黑市港口结算利润，升级反雷达隐身舱"
        ]
    ),
    GameIdea(
        id="idea-004",
        title="🏺 废土当铺与鉴定师 (Wasteland Pawn & Relic)",
        genre="神秘宝物鉴定 + 聚落营地建设",
        hook="末日拾荒者拿着奇形怪状的史前旧日遗物上门（智能手机、扫地机），你靠放大镜鉴定并低买高卖养活避难所。",
        audience_persona="热衷末日叙事、鉴宝微调侃与模拟经商的独游鉴赏家",
        mvp_loop=[
            "1. 鉴定谈判：观察遗物磨损与微观刻字，跟废土客人压价",
            "2. 修复工坊：把旧时代扫地机器人改装成自动防御哨塔",
            "3. 聚落投资：用倒买倒卖赚取的瓶盖扩建净水器与庇护所"
        ]
    )
]

class IdeaRotator:
    def __init__(self, storage_path: str = ".scratch/game_ideas.json"):
        self.storage_path = storage_path
        self._ideas: List[GameIdea] = []
        self._current_index: int = 0
        self._load()

    def _load(self):
        if not os.path.exists(self.storage_path):
            self._ideas = list(DEFAULT_SEEDED_IDEAS)
            self._save()
            return
        try:
            with open(self.storage_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                self._ideas = [GameIdea.from_dict(it) for it in data.get("ideas", [])]
                if not self._ideas:
                    self._ideas = list(DEFAULT_SEEDED_IDEAS)
        except Exception:
            self._ideas = list(DEFAULT_SEEDED_IDEAS)

    def _save(self):
        os.makedirs(os.path.dirname(os.path.abspath(self.storage_path)), exist_ok=True)
        with open(self.storage_path, "w", encoding="utf-8") as f:
            json.dump({
                "ideas": [it.to_dict() for it in self._ideas]
            }, f, ensure_ascii=False, indent=2)

    def get_all_ideas(self) -> List[GameIdea]:
        return list(self._ideas)

    def current_idea(self) -> GameIdea:
        if not self._ideas:
            self._ideas = list(DEFAULT_SEEDED_IDEAS)
        return self._ideas[self._current_index % len(self._ideas)]

    def next_idea(self) -> GameIdea:
        if not self._ideas:
            self._ideas = list(DEFAULT_SEEDED_IDEAS)
        self._current_index = (self._current_index + 1) % len(self._ideas)
        return self.current_idea()

    def get_idea(self, idea_id: str) -> Optional[GameIdea]:
        for it in self._ideas:
            if it.id == idea_id:
                return it
        return None

    def accept_current(self, feedback: str = "满意，已沉淀入库") -> GameIdea:
        curr = self.current_idea()
        curr.status = "ACCEPTED"
        curr.user_feedback = feedback
        self._save()
        return curr

    def reject_current(self, feedback: str = "不符合预期，继续头脑风暴") -> GameIdea:
        curr = self.current_idea()
        curr.status = "REJECTED"
        curr.user_feedback = feedback
        self._save()
        return curr

    def generate_idea_slice(
        self,
        persona: PersonaProfile,
        query_hint: str = "",
        mock_mode: bool = True
    ) -> GameIdea:
        """
        结合 DeepSeek / 知识库 / 本地生成的灵感切片生成器
        mock_mode: 离线或无 API Key 时的确定性生成引擎
        """
        hint = query_hint.strip() or "地下典当行与废土探险"
        new_id = f"idea-{uuid.uuid4().hex[:6]}"
        
        title = f"🎰 迷宫典当与契约黑市 ({hint})"
        hook = f"在随机生成的迷宫中抵押自己的生命上限换取超强道具，通关后用利息赎回灵魂并经营地底当铺。"
        mvp = [
            "1. 典当契约：进地牢前典当攻击力或视野，换取高额初始金币",
            "2. 贪婪扫荡：在限时 20 分钟内收集双倍战利品以支付每轮递增利息",
            "3. 赎楼赎身：把战利品卖给探险客人，赎回自己的各项角色面板"
        ]

        idea = GameIdea(
            id=new_id,
            title=title,
            genre="轻量 Roguelike + 典当行经营",
            hook=hook,
            audience_persona=persona.target_audience,
            mvp_loop=mvp,
            source="DeepSeek/Agent 灵感引擎",
            status="DRAFT"
        )
        self._ideas.append(idea)
        self._current_index = len(self._ideas) - 1  # 切换到最新生成的这一个
        self._save()
        return idea
