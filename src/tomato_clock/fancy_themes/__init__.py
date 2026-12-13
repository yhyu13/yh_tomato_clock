"""
Fancy Themes definitions for Agent Tomato Clock.
Featuring modern Liquid Glass (液态毛玻璃) as the primary signature aesthetic,
along with customizable transparency/blur depth and secondary styling.
"""
from dataclasses import dataclass, field
from typing import Dict, Any

@dataclass
class GUITheme:
    id: str
    name: str
    name_en: str
    subtitle: str
    bg_root: str
    bg_surface: str
    bg_card: str
    bg_card_inner: str
    fg_primary: str
    fg_secondary: str
    fg_muted: str
    accent_focus: str
    accent_break: str
    accent_idle: str
    border_color: str
    btn_primary_bg: str
    btn_primary_fg: str
    btn_secondary_bg: str
    btn_secondary_fg: str
    capsule_bg: str
    capsule_pill_bg: str
    capsule_accent: str
    capsule_border: str
    font_display: str
    font_mono: str
    corner_radius: int
    glow_shadow: str
    window_alpha: float = 0.94          # 窗口毛玻璃通透度 (0.50 ~ 1.0)
    backdrop_blur_px: int = 24          # Web/跨平台液态玻璃模糊半径 (px)
    glass_reflect_specular: str = "rgba(255, 255, 255, 0.12)" # 顶部微光高光反光带

THEMES: Dict[str, GUITheme] = {
    "liquid_glass": GUITheme(
        id="liquid_glass",
        name="液态玻璃 (Liquid Glass macOS Signature)",
        name_en="Liquid Glass",
        subtitle="macOS 主流拟物光感 · 深度高斯模糊 · 动态通透流体",
        bg_root="#10121A",
        bg_surface="#181B26",
        bg_card="#202433",
        bg_card_inner="#141722",
        fg_primary="#FFFFFF",
        fg_secondary="#38BDF8",
        fg_muted="#7E8B9B",
        accent_focus="#0284C7",
        accent_break="#10B981",
        accent_idle="#F59E0B",
        border_color="#38BDF8",
        btn_primary_bg="#0284C7",
        btn_primary_fg="#FFFFFF",
        btn_secondary_bg="#1E293B",
        btn_secondary_fg="#F1F5F9",
        capsule_bg="#0D1117",
        capsule_pill_bg="#161E2E",
        capsule_accent="#38BDF8",
        capsule_border="#0284C7",
        font_display="Helvetica",
        font_mono="Menlo",
        corner_radius=22,
        glow_shadow="0 8px 32px rgba(56, 189, 248, 0.28)",
        window_alpha=0.92,
        backdrop_blur_px=30,
        glass_reflect_specular="rgba(255, 255, 255, 0.18)"
    ),
    "glassmorphic_island": GUITheme(
        id="glassmorphic_island",
        name="未来毛玻璃 (Glassmorphic Island)",
        name_en="Glassmorphic Island",
        subtitle="柔光渐变 · Apple 灵动胶囊质感 · 极致静谧与高级灰",
        bg_root="#12131A",
        bg_surface="#1B1D28",
        bg_card="#222636",
        bg_card_inner="#181A24",
        fg_primary="#F8FAFC",
        fg_secondary="#94A3B8",
        fg_muted="#64748B",
        accent_focus="#6366F1",
        accent_break="#34D399",
        accent_idle="#FBBF24",
        border_color="#334155",
        btn_primary_bg="#6366F1",
        btn_primary_fg="#FFFFFF",
        btn_secondary_bg="#2D3245",
        btn_secondary_fg="#E2E8F0",
        capsule_bg="#0F1015",
        capsule_pill_bg="#1E212E",
        capsule_accent="#818CF8",
        capsule_border="#475569",
        font_display="Helvetica",
        font_mono="Menlo",
        corner_radius=24,
        glow_shadow="0 8px 32px rgba(99, 102, 241, 0.25)",
        window_alpha=0.94,
        backdrop_blur_px=24,
        glass_reflect_specular="rgba(255, 255, 255, 0.12)"
    ),
    "cyberpunk_neon": GUITheme(
        id="cyberpunk_neon",
        name="赛博霓虹 (Cyberpunk Neon)",
        name_en="Cyberpunk Neon",
        subtitle="暗夜荧光 · 矩阵高对比 · 极客黑客心流体验",
        bg_root="#0A0E17",
        bg_surface="#111827",
        bg_card="#1A2234",
        bg_card_inner="#0D131F",
        fg_primary="#00F0FF",
        fg_secondary="#FF007F",
        fg_muted="#64748B",
        accent_focus="#00F0FF",
        accent_break="#10B981",
        accent_idle="#F59E0B",
        border_color="#00F0FF",
        btn_primary_bg="#00F0FF",
        btn_primary_fg="#0A0E17",
        btn_secondary_bg="#2D1B4E",
        btn_secondary_fg="#FF007F",
        capsule_bg="#0A0E17",
        capsule_pill_bg="#111827",
        capsule_accent="#00F0FF",
        capsule_border="#00F0FF",
        font_display="Courier",
        font_mono="Courier",
        corner_radius=12,
        glow_shadow="0 0 25px rgba(0, 240, 255, 0.45)",
        window_alpha=0.96,
        backdrop_blur_px=16,
        glass_reflect_specular="rgba(0, 240, 255, 0.2)"
    ),
    "pro_studio": GUITheme(
        id="pro_studio",
        name="精工调音台 (Pro Studio Industrial)",
        name_en="Pro Studio Industrial",
        subtitle="哑光深灰 · 工业仪表温润感 · 紧凑专业吞吐引擎",
        bg_root="#1E2022",
        bg_surface="#282A2D",
        bg_card="#32353A",
        bg_card_inner="#222428",
        fg_primary="#E6EDF3",
        fg_secondary="#FFA657",
        fg_muted="#8B949E",
        accent_focus="#FFA657",
        accent_break="#7EE787",
        accent_idle="#D29922",
        border_color="#484F58",
        btn_primary_bg="#FFA657",
        btn_primary_fg="#1E2022",
        btn_secondary_bg="#3C4048",
        btn_secondary_fg="#E6EDF3",
        capsule_bg="#18191B",
        capsule_pill_bg="#26282B",
        capsule_accent="#FFA657",
        capsule_border="#545D68",
        font_display="Arial",
        font_mono="Consolas",
        corner_radius=8,
        glow_shadow="0 4px 16px rgba(255, 166, 87, 0.2)",
        window_alpha=0.98,
        backdrop_blur_px=8,
        glass_reflect_specular="rgba(255, 255, 255, 0.08)"
    )
}

def get_theme(theme_id: str) -> GUITheme:
    return THEMES.get(theme_id, THEMES["liquid_glass"])
