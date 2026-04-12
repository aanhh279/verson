import customtkinter as ctk
from customtkinter import (
    CTkFrame,
    CTkScrollableFrame,
    CTkLabel,
    CTkEntry,
    CTkButton,
    CTkProgressBar,
    CTkTextbox,
    CTkCheckBox,
    CTkOptionMenu,
    CTkSwitch,
    CTkSegmentedButton,
    CTkSlider,
    CTkTabview,
    CTkRadioButton,
)
import requests
import json
import re
import threading
import os
from datetime import datetime, timedelta
import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path
import base64
import hashlib
import time
from typing import Dict, List, Optional, Tuple, Any
from dataclasses import dataclass, asdict
from enum import Enum
import webbrowser
try:
    import winsound as _winsound
    _WINSOUND_OK = True
except ImportError:
    _WINSOUND_OK = False
from collections import deque
import sys
import platform
try:
    import pystray
    from pystray import MenuItem as TrayItem
    PYSTRAY_AVAILABLE = True
except ImportError:
    PYSTRAY_AVAILABLE = False

try:
    from PIL import Image, ImageTk
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False

try:
    import matplotlib
    matplotlib.use("Agg")  # Non-interactive backend, không cần display
    import matplotlib.pyplot as plt
    import matplotlib.font_manager as fm
    from io import BytesIO
    MATPLOTLIB_AVAILABLE = True
except ImportError:
    MATPLOTLIB_AVAILABLE = False

# DISABLE drag-and-drop để tránh lỗi UI
TKINTERDND_AVAILABLE = False


# ==================== CONFIGURATION ====================
Discord_Link = "https://discord.gg/wsXQyqaX"
KEYBOX = "https://help.gromapp.x10.mx"
KEYBOX_LINK = "https://gromapp.x10.mx"
KEYBOX_BASE_URL = "https://gromapp.x10.mx/api"
BAN_URL = "https://gromapp.x10.mx/api/ban.php"
REGISTER_URL = "https://gromapp.x10.mx/register.php"
UPDATE_URL = "https://gromapp.x10.mx/update.php"
SHOP_URL      = "https://gromapp.x10.mx/shopgromapp.php"  # Trang mua Pro
CHECKUSER_URL = "https://gromapp.x10.mx/checkuser.php"    # Xác thực + đếm session server
DONGBO_URL    = "https://gromapp.x10.mx/dongbo.php"       # Đồng bộ lịch sử chat
NOTIF_URL     = "https://gromapp.x10.mx/me/thongbao.php"  # Thông báo từ server

CURRENT_VERSION = "20.0.0"
APP_NAME = "Gromgpt Enhanced"
DEVELOPER = "aanhh279"

# ═══════════════════════════════════════════════════════════════════════════════
# LANGUAGE MANAGER — Đa ngôn ngữ (T.V / T.A)
# File: data/Langer/Vietnam.isb  |  Format: KEY=Vietnamese|English
# ═══════════════════════════════════════════════════════════════════════════════
import os as _os

class LangManager:
    """Quản lý ngôn ngữ toàn hệ thống.
    Strings nhúng thẳng vào code — không cần file .isb bên ngoài.
    Hỗ trợ: vi (Tiếng Việt) và en (English).
    """
    _instance  = None
    _strings: dict = {}
    _lang: str = "vi"
    _callbacks: list = []

    _BUILTIN: dict = {
        "vi": {
            "APP_TAGLINE":"Trợ lý AI thế hệ mới","APP_ERROR_NOTICE":"GromGPT có thể mắc lỗi. Hãy kiểm tra thông tin quan trọng.",
            "LOGIN_TITLE":"Đăng nhập","LOGIN_SUBTITLE":"Chào mừng trở lại! Nhập thông tin để tiếp tục.",
            "LOGIN_USERNAME":"Tên đăng nhập","LOGIN_USERNAME_PH":"Nhập tên đăng nhập",
            "LOGIN_PASSWORD":"Mật khẩu","LOGIN_PASSWORD_PH":"Nhập mật khẩu",
            "LOGIN_BTN":"  Đăng nhập  →","LOGIN_LOADING":"⏳ Đang đăng nhập...","LOGIN_FAILED":"Đăng nhập thất bại",
            "LOGIN_NO_ACCOUNT":"Chưa có tài khoản?","LOGIN_REGISTER":"Đăng ký miễn phí →",
            "LOGIN_CHECKING":"Đang kiểm tra đăng nhập...","BACK_TO_LOGIN":"← Về đăng nhập",
            "SIDEBAR_NEW_CHAT":"Đoạn chat mới","SIDEBAR_SEARCH":"Tìm kiếm đoạn chat",
            "SIDEBAR_PROJECT":"Dự án","SIDEBAR_CHATS":"Các đoạn chat",
            "SIDEBAR_TODAY":"Hôm nay","SIDEBAR_YESTERDAY":"Hôm qua","SIDEBAR_OLDER":"Trước đó",
            "SIDEBAR_NO_HISTORY":"Chưa có lịch sử chat","SIDEBAR_SEARCH_PH":"Tìm kiếm đoạn chat...",
            "SIDEBAR_NO_RESULTS":"Không tìm thấy kết quả nào","SIDEBAR_PINNED":"Đã ghim",
            "CHAT_INPUT_PH":"Hỏi bất kỳ điều gì","CHAT_INPUT_PH_BUSY":"AI đang xử lý...",
            "CHAT_ATTACH_HINT":"Thả file vào đây để đính kèm","CHAT_ATTACH_SUPPORT":"Hỗ trợ: Ảnh, Text, Code (tối đa 10MB)",
            "CHAT_SEND":"Gửi","CHAT_STOP":"⏹","CHAT_WEB_SEARCH":"@ Web Search",
            "CHAT_LOADING":"⏳ Đang tải đoạn chat từ server...","CHAT_FILE_LOADING":"⏳ AI đang xử lý file...",
            "WELCOME_CODE":"</> Code","WELCOME_WRITING":"✌ Viết lách","WELCOME_STUDY":"📚 Học tập",
            "WELCOME_LIFE":"🌿 Cuộc sống","WELCOME_IDEAS":"💡 Ý tưởng",
            "WELCOME_PRO_TAGLINE":"Giao diện Pro với sức mạnh không giới hạn",
            "WELCOME_INPUT_PH":"Hỏi bất kỳ điều gì...",
            "PLAN_FREE":"Thường","PLAN_PRO":"❆ Pro","PLAN_UPGRADE":"⚡ Nâng cấp",
            "PLAN_UPGRADE_TITLE":"Chuyển sang GromGPT Pro",
            "PLAN_UPGRADE_DESC":"Nâng cấp lên Pro để dùng giao diện Pro\nvà tìm kiếm web không giới hạn!\nHãy truy cập link để kích hoạt tài khoản!",
            "BAN_TITLE":"⛔  TÀI KHOẢN BỊ KHÓA","BAN_DESC":"Tài khoản của bạn đã bị khóa.",
            "BAN_CONTACT":"Nếu bạn cho rằng đây là nhầm lẫn,\nvui lòng liên hệ quản trị viên để được hỗ trợ.",
            "BAN_SUPPORT":"Liên hệ hỗ trợ","BAN_REDIRECT":"Đang chuyển về đăng nhập...",
            "NET_ERROR":"Ứng dụng yêu cầu kết nối internet để hoạt động.\nVui lòng kiểm tra kết nối và thử lại.",
            "BTN_CLOSE":"Đóng","BTN_CANCEL":"Hủy","BTN_CANCEL2":"Hủy bỏ","BTN_LATER":"Để sau","BTN_SEND":"Gửi","BTN_MANAGE":"Quản lý",
            "SETTINGS_APP":"⚙  Ứng dụng","SETTINGS_ACCENT":"Màu điểm nhấn",
            "SETTINGS_LANGUAGE_UI":"Ngôn ngữ giao diện",
            "SETTINGS_LANGUAGE_UI_DESC":"Chuyển đổi ngôn ngữ của toàn bộ giao diện ứng dụng.",
            "SETTINGS_STYLE_DESC":"Chọn các tùy chỉnh bổ sung dựa trên phong cách và giọng điệu cơ bản của bạn.",
            "SETTINGS_API_KEY_DESC":"Nhập API Key từ enter.pollinations.ai để ưu tiên tạo ảnh.\nĐể trống nếu muốn dùng chế độ miễn phí.",
            "SETTINGS_API_KEY_PH":"Dán API Key tại đây (Secret Key)...",
            "SETTINGS_EXPORT_FMT":"Định dạng xuất:","SETTINGS_WDMATCH":"Tính năng đang phát triển trong phiên bản tới",
            "PROJECT_TITLE":"Nhóm các đoạn chat theo dự án",
            "PROJECT_EMPTY":"Chưa có dự án nào.\nNhấn '+ Tạo dự án mới' để bắt đầu.",
            "PROJECT_NAME_LABEL":"Tên dự án:","PROJECT_NEW":"Dự án mới",
            "TOOLS_TITLE":"Các công cụ và tính năng nhanh","TOOLS_RENAME_LABEL":"Tên mới:",
            "LOADING_DATA":"Đang kiểm tra dữ liệu...","LOADING_ACCOUNT":"Đang kiểm tra tài khoản...","LOADING_RESTART":"Đang khởi động lại...",
            "FREEZE_TITLE":"UI có thể đang bị kẹt","FREEZE_DESC":"UI bị kẹt đã được phát hiện. Ứng dụng sẽ tự khởi động lại.",
            "UPGRADE_BTN":"Chuyển sang GromGPT Pro","LANG_VN":"🇻🇳 T.V","LANG_EN":"🇺🇸 T.A",
        },
        "en": {
            "APP_TAGLINE":"Next-gen AI Assistant","APP_ERROR_NOTICE":"GromGPT may make mistakes. Check important info.",
            "LOGIN_TITLE":"Sign In","LOGIN_SUBTITLE":"Welcome back! Enter your details to continue.",
            "LOGIN_USERNAME":"Username","LOGIN_USERNAME_PH":"Enter username",
            "LOGIN_PASSWORD":"Password","LOGIN_PASSWORD_PH":"Enter password",
            "LOGIN_BTN":"  Sign In  →","LOGIN_LOADING":"⏳ Signing in...","LOGIN_FAILED":"Sign in failed",
            "LOGIN_NO_ACCOUNT":"Don't have an account?","LOGIN_REGISTER":"Register free →",
            "LOGIN_CHECKING":"Checking login...","BACK_TO_LOGIN":"← Back to login",
            "SIDEBAR_NEW_CHAT":"New Chat","SIDEBAR_SEARCH":"Search chats",
            "SIDEBAR_PROJECT":"Projects","SIDEBAR_CHATS":"Your chats",
            "SIDEBAR_TODAY":"Today","SIDEBAR_YESTERDAY":"Yesterday","SIDEBAR_OLDER":"Earlier",
            "SIDEBAR_NO_HISTORY":"No chat history","SIDEBAR_SEARCH_PH":"Search chats and projects",
            "SIDEBAR_NO_RESULTS":"No results found","SIDEBAR_PINNED":"Pinned",
            "CHAT_INPUT_PH":"Ask anything","CHAT_INPUT_PH_BUSY":"AI is thinking...",
            "CHAT_ATTACH_HINT":"Drop file here to attach","CHAT_ATTACH_SUPPORT":"Supports: Image, Text, Code (max 10MB)",
            "CHAT_SEND":"Send","CHAT_STOP":"⏹","CHAT_WEB_SEARCH":"@ Web Search",
            "CHAT_LOADING":"⏳ Loading chat from server...","CHAT_FILE_LOADING":"⏳ AI is processing file...",
            "WELCOME_CODE":"</> Code","WELCOME_WRITING":"✌ Writing","WELCOME_STUDY":"📚 Study",
            "WELCOME_LIFE":"🌿 Life","WELCOME_IDEAS":"💡 Ideas",
            "WELCOME_PRO_TAGLINE":"Pro interface with unlimited power",
            "WELCOME_INPUT_PH":"Ask anything...",
            "PLAN_FREE":"Free","PLAN_PRO":"❆ Pro","PLAN_UPGRADE":"⚡ Upgrade",
            "PLAN_UPGRADE_TITLE":"Switch to GromGPT Pro",
            "PLAN_UPGRADE_DESC":"Upgrade to Pro for the Pro interface\nand unlimited web search!\nVisit the link to activate your account!",
            "BAN_TITLE":"⛔  ACCOUNT BANNED","BAN_DESC":"Your account has been banned.",
            "BAN_CONTACT":"If you think this is a mistake,\nplease contact the administrator for support.",
            "BAN_SUPPORT":"Contact support","BAN_REDIRECT":"Redirecting to login...",
            "NET_ERROR":"App requires internet connection.\nPlease check your connection and try again.",
            "BTN_CLOSE":"Close","BTN_CANCEL":"Cancel","BTN_CANCEL2":"Cancel","BTN_LATER":"Later","BTN_SEND":"Send","BTN_MANAGE":"Manage",
            "SETTINGS_APP":"⚙  Application","SETTINGS_ACCENT":"Accent color",
            "SETTINGS_LANGUAGE_UI":"Interface language",
            "SETTINGS_LANGUAGE_UI_DESC":"Switch the language of the entire application interface.",
            "SETTINGS_STYLE_DESC":"Choose additional customizations based on your style and tone.",
            "SETTINGS_API_KEY_DESC":"Enter API Key from enter.pollinations.ai to prioritize image generation.\nLeave empty for free mode.",
            "SETTINGS_API_KEY_PH":"Paste API Key here (Secret Key)...",
            "SETTINGS_EXPORT_FMT":"Export format:","SETTINGS_WDMATCH":"Feature coming in next version",
            "PROJECT_TITLE":"Group chats by project",
            "PROJECT_EMPTY":"No projects yet.\nPress '+ New project' to get started.",
            "PROJECT_NAME_LABEL":"Project name:","PROJECT_NEW":"New project",
            "TOOLS_TITLE":"Quick tools and features","TOOLS_RENAME_LABEL":"New name:",
            "LOADING_DATA":"Checking data...","LOADING_ACCOUNT":"Checking account...","LOADING_RESTART":"Restarting...",
            "FREEZE_TITLE":"UI may be stuck","FREEZE_DESC":"UI freeze detected. App will restart automatically.",
            "UPGRADE_BTN":"Switch to GromGPT Pro","LANG_VN":"🇻🇳 T.V","LANG_EN":"🇺🇸 T.A",
        },
    }

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            # Khởi tạo instance variables riêng (không share class-level)
            cls._instance._strings = {}
            cls._instance._callbacks = []
            cls._instance._lang = SettingsManager().get("language") or "vi"
            cls._instance._load(cls._instance._lang)
        return cls._instance

    def _load(self, lang: str):
        """Load từ builtin dict — không cần file ngoài."""
        self._strings = dict(self._BUILTIN.get(lang, self._BUILTIN["vi"]))
    def t(self, key: str, fallback: str = "") -> str:
        """Lấy text theo key trong ngôn ngữ hiện tại."""
        return self._strings.get(key, fallback or key)

    @property
    def lang(self) -> str:
        return self._lang

    def set_lang(self, lang: str):
        """Chuyển ngôn ngữ: 'vi' hoặc 'en'. Reload file và gọi callbacks."""
        if lang not in ("vi", "en"):
            return
        self._lang = lang
        self._load(lang)
        SettingsManager().set("language", lang)
        for cb in list(self._callbacks):
            try:
                cb()
            except Exception:
                pass

    def toggle(self):
        """Đổi qua lại vi ↔ en."""
        self.set_lang("en" if self._lang == "vi" else "vi")

    def register(self, callback):
        """Đăng ký callback khi đổi ngôn ngữ."""
        if callback not in self._callbacks:
            self._callbacks.append(callback)

    def unregister(self, callback):
        try:
            self._callbacks.remove(callback)
        except ValueError:
            pass

# Shortcut toàn cục: gọi _t("KEY") để dịch
def _t(key: str, fallback: str = "") -> str:
    return LangManager().t(key, fallback)

# ═══════════════════════════════════════════════════════════════════════════════


# AI Provider Configuration
AI_PROVIDERS = {
    "openrouter": {
        "BASE_URL": "https://openrouter.ai/api/v1/chat/completions",
        "MODEL_NAME": "arcee-ai/trinity-large-preview:free",
        "DISPLAY_NAME": "OpenRouter (Llama 3.3 70B)",
    },
    "openai": {
        "BASE_URL": "https://api.openai.com/v1/chat/completions",
        "MODEL_NAME": "gpt-4o-mini",
        "DISPLAY_NAME": "OpenAI GPT-4o Mini",
    },
}

DEFAULT_PROVIDER = "openrouter"

# Image generation — dùng gen.pollinations.ai với API key
IMAGE_GEN_URL = "https://gen.pollinations.ai/image/{prompt}?model={model}&width=1024&height=1024&seed=0&enhance=false&key=sk_eEO6qseoxBKBjUFd5m9vegnZsCHJYaGN"
POLLINATIONS_API_KEY = "sk_eEO6qseoxBKBjUFd5m9vegnZsCHJYaGN"

# Từ khóa kích hoạt tạo ảnh (tiếng Việt + tiếng Anh)
IMAGE_KEYWORDS = [
    # Tiếng Việt — các biến thể phổ biến
    "tạo ảnh", "vẽ ảnh", "vẽ cho tôi", "tạo cho tôi ảnh",
    "tạo cho tôi hình", "tạo cho tôi một hình", "tạo cho tôi một ảnh",
    "tạo hình ảnh", "tạo một hình ảnh", "tạo một bức ảnh",
    "cho tôi xem ảnh", "cho tôi hình ảnh", "cho tôi một tấm ảnh",
    "sinh ảnh", "tạo hình", "vẽ hình", "vẽ một bức",
    "tạo bức ảnh", "vẽ bức tranh", "tạo bức tranh",
    "hình ảnh về", "hình ảnh con", "hình ảnh một",
    "ảnh về", "hình về", "ảnh con", "hình con",
    "vẽ tranh", "tạo tranh",
    # Tiếng Anh
    "generate image", "create image", "draw", "make image",
    "image of", "picture of", "photo of", "generate a photo",
    "generate a picture", "create a picture", "create a photo",
    "illustrate", "make a drawing", "paint a", "sketch a",
    "generate an image", "create an image",
]

# System Prompt — load từ server
def _fetch_system_prompt() -> str:
    """Fetch system prompt từ server, fallback về mặc định nếu lỗi."""
    try:
        resp = requests.get(
            "https://gromapp.x10.mx/sys.txt",
            timeout=(3, 5)  # ✅ FIX: tuple timeout
        )
        if resp.status_code == 200 and resp.text.strip():
            return resp.text.strip()
    except Exception:
        pass
    # Fallback nếu không có mạng

SYSTEM_PROMPT = _fetch_system_prompt()

# =====================================================

# Set appearance mode
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")


# ==================== ENUMS ====================
class MessageRole(Enum):
    """Message roles for conversation"""
    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"


class FileType(Enum):
    """Supported file types"""
    TEXT = "text"
    IMAGE = "image"
    CODE = "code"


class SessionType(Enum):
    """Session categories"""
    DISCUSSION = "discussion"
    PROJECT = "project"
    TECHNICAL = "technical"
    CODE = "code"
    GENERAL = "general"


# ==================== DATA CLASSES ====================
@dataclass
class UserInfo:
    """User information data structure"""
    username: str
    email: str = ""
    tokens_used: int = 0
    tokens_limit: int = 100000000
    plan: str = "free"  # "free" hoặc "pro"
    is_pro: bool = False  # Xác định user có phải Pro không
    created_at: str = ""
    last_login: str = ""


@dataclass
class ChatMessage:
    """Chat message data structure"""
    role: MessageRole
    content: str
    timestamp: str
    metadata: Dict[str, Any] = None

    def to_dict(self) -> Dict:
        """Convert to dictionary"""
        return {
            "role": self.role.value,
            "content": self.content,
            "timestamp": self.timestamp,
            "metadata": self.metadata or {}
        }


@dataclass
class ChatSession:
    """Chat session data structure"""
    id: str
    title: str
    timestamp: str
    message_count: int = 0
    session_type: SessionType = SessionType.GENERAL
    starred: bool = False
    tags: List[str] = None

    def to_dict(self) -> Dict:
        """Convert to dictionary"""
        return {
            "id": self.id,
            "title": self.title,
            "timestamp": self.timestamp,
            "message_count": self.message_count,
            "type": self.session_type.value,
            "starred": self.starred,
            "tags": self.tags or []
        }


@dataclass
class FileInfo:
    """File information data structure"""
    name: str
    extension: str
    size: int
    content: str
    file_type: FileType
    path: str = ""
    hash: str = ""

    def to_dict(self) -> Dict:
        """Convert to dictionary"""
        return {
            "name": self.name,
            "extension": self.extension,
            "size": self.size,
            "content": self.content,
            "type": self.file_type.value,
            "path": self.path,
            "hash": self.hash
        }


# ==================== UI THEME ====================
class UITheme:
    """Dynamic UI theme — Dark (default) và Light (ChatGPT-style)."""

    _DARK = dict(
        BG            = "#06080f",
        SURFACE       = "#0c1019",
        SURFACE_ALT   = "#111827",
        SURFACE_SOFT  = "#172032",
        BORDER        = "#1c2b40",
        BORDER_BRIGHT = "#274563",
        TEXT          = "#edf2fc",
        TEXT_DIM      = "#b8c8de",
        MUTED         = "#637a96",
        INPUT_BG      = "#111827",
        INPUT_BORDER  = "#274563",
        MSG_USER_BG   = "#0d2a5e",
        MSG_BOT_BG    = "#0c1019",
        SIDEBAR_BG    = "#080b12",
        TOPBAR_BG     = "#06080f",
        CODE_BG       = "#0f121a",
        CODE_TEXT     = "#d4d4d4",
        TAG_BG        = "#1a2840",
        TAG_TEXT      = "#6aaaff",
    )
    _LIGHT = dict(
        BG            = "#f9f9f9",
        SURFACE       = "#ffffff",
        SURFACE_ALT   = "#f0f2f5",
        SURFACE_SOFT  = "#e6e9ed",
        BORDER        = "#d8dce2",
        BORDER_BRIGHT = "#b8bfc8",
        TEXT          = "#111111",
        TEXT_DIM      = "#444444",
        MUTED         = "#888888",
        INPUT_BG      = "#ffffff",
        INPUT_BORDER  = "#c0c5cc",
        MSG_USER_BG   = "#e8f0fe",
        MSG_BOT_BG    = "#ffffff",
        SIDEBAR_BG    = "#ececec",
        TOPBAR_BG     = "#ffffff",
        CODE_BG       = "#f5f5f5",
        CODE_TEXT     = "#1e1e1e",
        TAG_BG        = "#dbe8ff",
        TAG_TEXT      = "#1a56cc",
    )
    _HACKER = dict(
        BG            = "#000000",
        SURFACE       = "#030f03",
        SURFACE_ALT   = "#061206",
        SURFACE_SOFT  = "#0a1e0a",
        BORDER        = "#0d2e0d",
        BORDER_BRIGHT = "#1a5c1a",
        TEXT          = "#00ff41",
        TEXT_DIM      = "#00c832",
        MUTED         = "#007a20",
        INPUT_BG      = "#050f05",
        INPUT_BORDER  = "#1a5c1a",
        MSG_USER_BG   = "#061a06",
        MSG_BOT_BG    = "#030f03",
        SIDEBAR_BG    = "#020a02",
        TOPBAR_BG     = "#000000",
        CODE_BG       = "#000000",
        CODE_TEXT     = "#00ff41",
        TAG_BG        = "#0a2e0a",
        TAG_TEXT      = "#00ff41",
    )
    ACCENT        = "#4a90ff"
    ACCENT_HOVER  = "#3070e0"
    ACCENT_LIGHT  = "#6aaaff"
    ACCENT_GLOW   = "#1a5fff"
    ACCENT_SUBTLE = "#0d2a5e"
    VIOLET        = "#8b6aff"
    VIOLET_LIGHT  = "#ae96ff"
    VIOLET_DARK   = "#5e3fcc"
    CYAN          = "#00e0ff"
    TEAL          = "#00c9a7"
    PINK          = "#ff6eb4"
    SUCCESS       = "#00c97a"
    SUCCESS_DIM   = "#007a52"
    WARNING       = "#ffbe00"
    WARNING_DIM   = "#7a5900"
    DANGER        = "#ff4d6a"
    DANGER_DIM    = "#7a001a"
    INFO          = "#00d4ff"
    GRADIENT_START = "#4a90ff"
    GRADIENT_END   = "#8b6aff"
    GRADIENT_MID   = "#6a7fff"
    GLASS         = "#ffffff0a"
    GLASS_BORDER  = "#ffffff18"
    GLASS_HOVER   = "#ffffff14"
    SHADOW_DARK   = "#02040a"
    SHADOW_MID    = "#05070d"
    SHADOW_SOFT   = "#090c14"
    PIN_COLOR     = "#ffbe00"
    BG            = "#06080f"
    SURFACE       = "#0c1019"
    SURFACE_ALT   = "#111827"
    SURFACE_SOFT  = "#172032"
    BORDER        = "#1c2b40"
    BORDER_BRIGHT = "#274563"
    TEXT          = "#edf2fc"
    TEXT_DIM      = "#b8c8de"
    MUTED         = "#637a96"
    INPUT_BG      = "#111827"
    INPUT_BORDER  = "#274563"
    MSG_USER_BG   = "#0d2a5e"
    MSG_BOT_BG    = "#0c1019"
    SIDEBAR_BG    = "#080b12"
    TOPBAR_BG     = "#06080f"
    CODE_BG       = "#0f121a"
    CODE_TEXT     = "#d4d4d4"
    TAG_BG        = "#1a2840"
    TAG_TEXT      = "#6aaaff"
    _current_mode = "dark"

    @classmethod
    def apply(cls, mode):
        if mode == "system":
            try:
                import platform, winreg
                if platform.system() == "Windows":
                    key = winreg.OpenKey(winreg.HKEY_CURRENT_USER,
                        r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize")
                    val, _ = winreg.QueryValueEx(key, "AppsUseLightTheme")
                    mode = "light" if val == 1 else "dark"
                else:
                    mode = "dark"
            except Exception:
                mode = "dark"
        if mode == "light":
            palette = cls._LIGHT
        elif mode == "hacker":
            palette = cls._HACKER
        else:
            palette = cls._DARK
        for attr, val in palette.items():
            setattr(cls, attr, val)
        cls._current_mode = mode
        # Override accent colours per mode
        if mode == "hacker":
            cls.ACCENT        = "#00ff41"
            cls.ACCENT_HOVER  = "#00cc33"
            cls.ACCENT_LIGHT  = "#33ff66"
            cls.ACCENT_GLOW   = "#00aa2a"
            cls.ACCENT_SUBTLE = "#061a06"
        elif mode == "light":
            cls.ACCENT        = "#4a90d9"
            cls.ACCENT_HOVER  = "#3070b9"
            cls.ACCENT_LIGHT  = "#6aaaff"
            cls.ACCENT_GLOW   = "#1a5fff"
            cls.ACCENT_SUBTLE = "#dbe8ff"
        else:
            cls.ACCENT        = "#4a90ff"
            cls.ACCENT_HOVER  = "#3070e0"
            cls.ACCENT_LIGHT  = "#6aaaff"
            cls.ACCENT_GLOW   = "#1a5fff"
            cls.ACCENT_SUBTLE = "#0d2a5e"

    @classmethod
    def is_light(cls):
        return cls._current_mode == "light"

    @classmethod
    def is_hacker(cls):
        return cls._current_mode == "hacker"


def add_shadow_on_canvas(canvas: "tk.Canvas", x: int, y: int, w: int, h: int, radius: int = 18, tag: str = "shadow"):
    """Vẽ bóng nhẹ lên tk.Canvas bằng nhiều lớp rectangle mờ dần.
    Gọi trước khi vẽ nội dung để bóng nằm phía dưới.
    """
    layers = [
        (7, "#030508"),
        (6, "#04060b"),
        (5, "#06080e"),
        (4, "#080b12"),
        (3, "#0a0d15"),
        (2, "#0c1018"),
        (1, "#0e131c"),
    ]
    for off, col in layers:
        canvas.create_rectangle(
            x + off, y + off, x + w + off, y + h + off,
            fill=col, outline="", tags=tag
        )
    canvas.tag_lower(tag)


# ==================== UTILITY CLASSES ====================
class NetworkChecker:
    """Network connectivity checker"""
    
    @staticmethod
    def check_connection(timeout: int = 5) -> bool:
        """
        Check internet connectivity
        
        Args:
            timeout: Connection timeout in seconds
            
        Returns:
            bool: True if connected, False otherwise
        """
        try:
            # ✅ FIX: dùng HEAD (không tải body) + timeout tuple để tránh treo TCP
            requests.head("https://www.google.com", timeout=(3, timeout), allow_redirects=True)
            return True
        except Exception:
            return False
    
    @staticmethod
    def check_api_status(url: str, timeout: int = 10) -> bool:
        """
        Check if API endpoint is reachable
        
        Args:
            url: API endpoint URL
            timeout: Connection timeout in seconds
            
        Returns:
            bool: True if reachable, False otherwise
        """
        try:
            response = requests.head(url, timeout=timeout)
            return response.status_code < 500
        except Exception:
            return False


class SecurityManager:
    """Security and encryption utilities"""
    
    @staticmethod
    def hash_password(password: str) -> str:
        """
        Hash password using SHA-256
        
        Args:
            password: Plain text password
            
        Returns:
            str: Hashed password
        """
        return hashlib.sha256(password.encode()).hexdigest()
    
    @staticmethod
    def generate_session_id() -> str:
        """
        Generate unique session ID
        
        Returns:
            str: Unique session ID
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        random_hash = hashlib.md5(str(time.time()).encode()).hexdigest()[:8]
        return f"{timestamp}_{random_hash}"
    
    @staticmethod
    def calculate_file_hash(content: str) -> str:
        """
        Calculate hash of file content
        
        Args:
            content: File content
            
        Returns:
            str: MD5 hash of content
        """
        return hashlib.md5(content.encode()).hexdigest()


# ==================== DATA PATHS ====================
class DataPaths:
    """
    Quản lý toàn bộ đường dẫn file/thư mục của app.

    Cấu trúc:
        data/
        ├── auth-login/          ← thông tin đăng nhập (mã hóa)
        │   └── session.dat
        ├── auth-check/          ← cache kết quả verify server
        │   └── verify.dat
        ├── history-side/        ← danh sách sessions sidebar
        │   └── {username}/
        │       └── sessions.dat
        └── history-chat/        ← nội dung từng đoạn chat
            └── {username}/
                └── {session_id}.gromapp
    """

    @classmethod
    def _get_root(cls) -> str:
        """Tính ROOT lúc runtime — dùng LOCALAPPDATA (chuẩn Windows) để có quyền ghi.
        
        - LOCALAPPDATA ưu tiên: tránh lỗi permission khi cài vào Program Files
        - Fallback: cạnh exe/script nếu không có biến môi trường
        """
        local_app = os.environ.get("LOCALAPPDATA") or os.environ.get("APPDATA") or ""
        if local_app:
            return os.path.join(local_app, "Gromapp", "data")
        if getattr(sys, 'frozen', False):
            base = os.path.dirname(sys.executable)
        else:
            try:
                base = os.path.dirname(os.path.abspath(__file__))
            except NameError:
                base = os.path.dirname(os.path.abspath(sys.argv[0]))
        return os.path.join(base, "data")

    # Khởi tạo ROOT ngay khi class được load (tránh ROOT = "" gây lỗi path)
    ROOT: str = os.path.join(
        os.environ.get("LOCALAPPDATA") or os.environ.get("APPDATA") or (
            os.path.dirname(sys.executable) if getattr(sys, 'frozen', False)
            else os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals()
            else os.path.dirname(os.path.abspath(sys.argv[0]))
        ),
        "Gromapp", "data"
    )
    _EK     = b"GrPT_DtPths_X0R_k3y!v2#2026$sec"   # XOR key 32b
    _HK     = b"GrPT_DtPths_HMAC_k3y!v2#2026$sec"  # HMAC key

    # ── Thư mục gốc ─────────────────────────────────────────
    @classmethod
    def auth_login_dir(cls) -> str:
        return os.path.join(cls.ROOT, "auth-login")

    @classmethod
    def auth_check_dir(cls) -> str:
        return os.path.join(cls.ROOT, "auth-check")

    @classmethod
    def history_side_dir(cls, username: str) -> str:
        return os.path.join(cls.ROOT, "history-side", username)

    @classmethod
    def history_chat_dir(cls, username: str) -> str:
        return os.path.join(cls.ROOT, "history-chat", username)

    # ── File cụ thể ──────────────────────────────────────────
    @classmethod
    def auth_login_file(cls) -> str:
        return os.path.join(cls.auth_login_dir(), "session.dat")

    @classmethod
    def auth_check_file(cls) -> str:
        return os.path.join(cls.auth_check_dir(), "verify.dat")

    @classmethod
    def sessions_index_file(cls, username: str) -> str:
        return os.path.join(cls.history_side_dir(username), "sessions.dat")

    @classmethod
    def chat_file(cls, username: str, session_id: str) -> str:
        safe_id = session_id.replace("/", "_").replace("\\", "_")
        return os.path.join(cls.history_chat_dir(username), f"{safe_id}.gromapp")

    # ── Ensure dirs ──────────────────────────────────────────
    @classmethod
    def ensure_dirs(cls, username: str = ""):
        # Cập nhật ROOT mỗi lần gọi — đảm bảo đúng trong EXE
        cls.ROOT = cls._get_root()
        os.makedirs(cls.auth_login_dir(),  exist_ok=True)
        os.makedirs(cls.auth_check_dir(),  exist_ok=True)
        if username:
            os.makedirs(cls.history_side_dir(username), exist_ok=True)
            os.makedirs(cls.history_chat_dir(username), exist_ok=True)

    # ── XOR + HMAC encryption ────────────────────────────────
    @classmethod
    def _xor(cls, data: bytes, key: bytes) -> bytes:
        return bytes(b ^ key[i % len(key)] for i, b in enumerate(data))

    @classmethod
    def _hmac(cls, data: bytes) -> str:
        import hmac as _hmac
        return _hmac.new(cls._HK, data, hashlib.sha256).hexdigest()

    @classmethod
    def encrypt(cls, obj: dict) -> bytes:
        raw = json.dumps(obj, separators=(",", ":")).encode("utf-8")
        enc = cls._xor(raw, cls._EK)
        b64 = base64.b64encode(enc)
        mac = cls._hmac(b64).encode()
        return mac + b":" + b64

    @classmethod
    def decrypt(cls, blob: bytes) -> dict:
        sep  = blob.index(b":")
        mac  = blob[:sep].decode()
        b64  = blob[sep + 1:]
        if cls._hmac(b64) != mac:
            raise ValueError("Integrity check failed")
        raw = cls._xor(base64.b64decode(b64), cls._EK)
        return json.loads(raw.decode("utf-8"))

    @classmethod
    def write(cls, path: str, obj: dict):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as f:
            f.write(cls.encrypt(obj))

    @classmethod
    def read(cls, path: str) -> dict:
        with open(path, "rb") as f:
            return cls.decrypt(f.read())

    # ── Delete helpers ───────────────────────────────────────
    @classmethod
    def delete_chat_file(cls, username: str, session_id: str):
        """Xóa file chat của 1 session"""
        p = cls.chat_file(username, session_id)
        if os.path.exists(p):
            os.remove(p)

    @classmethod
    def delete_user_history(cls, username: str):
        """Xóa toàn bộ history của user (khi logout / tài khoản không hợp lệ)"""
        import shutil
        for d in [cls.history_side_dir(username), cls.history_chat_dir(username)]:
            if os.path.exists(d):
                shutil.rmtree(d, ignore_errors=True)

    @classmethod
    def delete_auth(cls):
        """Xóa auth-login và auth-check"""
        for p in [cls.auth_login_file(), cls.auth_check_file()]:
            if os.path.exists(p):
                try:
                    os.remove(p)
                except Exception:
                    pass


class CacheManager:
    """Simple in-memory cache manager"""

    def __init__(self, max_size: int = 100, ttl: int = 3600):
        """
        Initialize cache manager
        
        Args:
            max_size: Maximum cache size
            ttl: Time to live in seconds
        """
        self.cache: Dict[str, Tuple[Any, float]] = {}
        self.max_size = max_size
        self.ttl = ttl
        self.access_times: deque = deque()
    
    def get(self, key: str) -> Optional[Any]:
        """
        Get value from cache
        
        Args:
            key: Cache key
            
        Returns:
            Cached value or None if not found/expired
        """
        if key in self.cache:
            value, timestamp = self.cache[key]
            if time.time() - timestamp < self.ttl:
                return value
            else:
                del self.cache[key]
        return None
    
    def set(self, key: str, value: Any):
        """
        Set value in cache
        
        Args:
            key: Cache key
            value: Value to cache
        """
        # Remove oldest if cache is full
        if len(self.cache) >= self.max_size:
            oldest_key = self.access_times.popleft()
            if oldest_key in self.cache:
                del self.cache[oldest_key]
        
        self.cache[key] = (value, time.time())
        self.access_times.append(key)
    
    def clear(self):
        """Clear all cache"""
        self.cache.clear()
        self.access_times.clear()


def can_launch_gui() -> bool:
    """
    Kiểm tra môi trường có hỗ trợ GUI không
    
    Returns:
        bool: True nếu có thể chạy GUI
    """
    # Windows luôn hỗ trợ GUI
    if platform.system() == "Windows" or os.name == "nt":
        return True
    
    # macOS luôn hỗ trợ GUI
    if platform.system() == "Darwin":
        return True
    
    # Linux cần kiểm tra DISPLAY hoặc WAYLAND_DISPLAY
    if platform.system() == "Linux":
        return bool(os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY"))
    
    # Trường hợp khác, thử chạy
    return True


# ==================== AUTHENTICATION MANAGER ====================
class AuthManager:
    """User authentication manager — v2 Enhanced"""

    # ── Bảo mật: giới hạn số lần đăng nhập sai ──────────────────
    MAX_FAILED_ATTEMPTS = 5          # Tối đa 5 lần sai liên tiếp
    LOCKOUT_DURATION_SEC = 300       # Khóa 5 phút sau khi vượt giới hạn
    SESSION_TIMEOUT_SEC = 86400 * 7  # Session hết hạn sau 7 ngày

    def __init__(self):
        """Initialize authentication manager"""
        DataPaths.ensure_dirs()
        self.user_data: Optional[Dict] = None
        self.cache = CacheManager(max_size=50, ttl=1800)

        # ── Rate limiting state (in-memory) ──
        self._failed_attempts: int = 0
        self._lockout_until: float = 0.0   # timestamp Unix

        self.load_auth()
    
    def load_auth(self) -> bool:
        """Load authentication data from auth-login/session.dat"""
        try:
            p = DataPaths.auth_login_file()
            if os.path.exists(p):
                self.user_data = DataPaths.read(p)
                if self.user_data and "username" in self.user_data and "password" in self.user_data:
                    return True
        except Exception as e:
            pass
        self.user_data = None
        return False

    def save_auth(self, username: str, password: str, user_info: Dict) -> bool:
        """Save authentication data to auth-login/session.dat (mã hóa)"""
        try:
            data = {
                "username": username,
                "password": password,
                "user_info": user_info,
                "last_login": datetime.now().isoformat(),
            }
            DataPaths.ensure_dirs(username)
            DataPaths.write(DataPaths.auth_login_file(), data)
            self.user_data = data
            return True
        except Exception as e:
            pass
            return False

    def save_auth_check(self, verified: bool, info: dict):
        """Lưu kết quả verify vào auth-check/verify.dat"""
        try:
            DataPaths.write(DataPaths.auth_check_file(), {
                "verified": verified,
                "username": self.get_username(),
                "info": info,
                "ts": datetime.now().isoformat(),
            })
        except Exception:
            pass

    def load_auth_check(self) -> Optional[dict]:
        """Đọc cache verify từ auth-check/verify.dat"""
        try:
            p = DataPaths.auth_check_file()
            if os.path.exists(p):
                d = DataPaths.read(p)
                # Chỉ tin cậy nếu cùng username
                if d.get("username") == self.get_username():
                    return d
        except Exception:
            pass
        return None

    def clear_auth(self, delete_history: bool = True):
        """Xóa auth files. Nếu delete_history=True, xóa luôn history user"""
        username = self.get_username()
        DataPaths.delete_auth()
        if delete_history and username:
            DataPaths.delete_user_history(username)
        self.user_data = None
        self.cache.clear()
    
    def is_logged_in(self) -> bool:
        """
        Check if user is logged in
        
        Returns:
            bool: True if logged in, False otherwise
        """
        if not self.user_data:
            return False
        username = self.user_data.get("username", "")
        password = self.user_data.get("password", "")
        return bool(username and password)
    
    def get_username(self) -> str:
        """
        Get current username
        
        Returns:
            str: Username or empty string
        """
        return self.user_data.get("username", "") if self.user_data else ""
    
    def login(self, username: str, password: str) -> Tuple[bool, str]:
        """Login user — với rate limiting chống brute-force"""
        # ── Kiểm tra lockout ──
        if self._lockout_until > time.time():
            remaining = int(self._lockout_until - time.time())
            mins = remaining // 60
            secs = remaining % 60
            return False, f"⛔ Tài khoản tạm khóa {mins:02d}:{secs:02d} do đăng nhập sai nhiều lần. Thử lại sau."

        try:
            DataPaths.delete_auth()
            response = requests.post(
                f"{KEYBOX_BASE_URL}/user.php",
                json={"action": "login", "username": username, "password": password},
                timeout=(3, 6),  # ✅ FIX: tuple timeout
                allow_redirects=True,
            )
            try:
                data = response.json()
            except Exception:
                data = {}
            if data.get("success"):
                # ── Reset rate limit khi đăng nhập thành công ──
                self._failed_attempts = 0
                self._lockout_until = 0.0
                self.save_auth(username, password, data.get("user_info", {}))
                # ✅ Xóa cache cũ để get_user_info/check_pro_status lấy dữ liệu mới
                self.cache.clear()
                return True, "Đăng nhập thành công!"

            # ── Đăng nhập thất bại → tăng counter ──
            self._failed_attempts += 1
            remaining_tries = max(0, self.MAX_FAILED_ATTEMPTS - self._failed_attempts)

            if self._failed_attempts >= self.MAX_FAILED_ATTEMPTS:
                self._lockout_until = time.time() + self.LOCKOUT_DURATION_SEC
                self._failed_attempts = 0  # reset để lockout timer chạy
                return False, f"⛔ Đăng nhập sai quá {self.MAX_FAILED_ATTEMPTS} lần. Tài khoản bị khóa 5 phút."

            msg = data.get("message") or data.get("error") or ""
            warn = f" ({remaining_tries} lần thử còn lại)" if remaining_tries < 3 else ""
            if msg:
                return False, f"{msg}{warn}"
            if response.status_code == 200:
                return False, f"Tên đăng nhập hoặc mật khẩu không đúng{warn}"
            return False, f"Lỗi kết nối server (HTTP {response.status_code})"
        except requests.exceptions.ConnectionError:
            return False, "Không thể kết nối tới server. Kiểm tra mạng internet."
        except requests.exceptions.Timeout:
            return False, "Server phản hồi quá chậm. Thử lại sau."
        except Exception as e:
            return False, f"Lỗi: {str(e)}"

    def get_lockout_remaining(self) -> int:
        """Trả về số giây còn lại bị khóa (0 nếu không bị khóa)"""
        if self._lockout_until > time.time():
            return int(self._lockout_until - time.time())
        return 0

    def get_failed_attempts(self) -> int:
        """Trả về số lần đăng nhập sai hiện tại"""
        return self._failed_attempts
    
    def auto_login(self) -> Tuple[bool, str]:
        """Automatically login using saved credentials"""
        if not self.is_logged_in():
            return False, "Chưa có thông tin đăng nhập"
        username = self.user_data.get("username")
        password = self.user_data.get("password")
        if not username or not password:
            return False, "Thông tin đăng nhập không đầy đủ"
        try:
            response = requests.post(
                f"{KEYBOX_BASE_URL}/user.php",
                json={"action": "login", "username": username, "password": password},
                timeout=(3, 6),  # ✅ FIX: tuple timeout
                allow_redirects=True,
            )
            try:
                data = response.json()
            except Exception:
                data = {}
            if data.get("success"):
                self.user_data["user_info"] = data.get("user_info", {})
                self.user_data["last_login"] = datetime.now().isoformat()
                DataPaths.write(DataPaths.auth_login_file(), self.user_data)
                return True, "Tự động đăng nhập thành công!"
            # Chỉ clear session khi server CHÍNH XÁC từ chối (status 200 + success=false)
            # Nếu status != 200 hoặc data rỗng → lỗi mạng tạm thời, giữ session
            if response.status_code == 200 and data.get("success") is False:
                self.clear_auth()
                return False, data.get("message") or "Phiên đăng nhập hết hạn"
            return False, "Không thể kết nối server tạm thời"
        except requests.exceptions.ConnectionError:
            return False, "Không thể kết nối tới server"
        except requests.exceptions.Timeout:
            return False, "Server phản hồi quá chậm"
        except Exception as e:
            return False, f"Lỗi: {str(e)}"
    
    def get_user_info(self) -> Optional[Dict]:
        """
        Get user information — ✅ FIX: ưu tiên local data, không block trên startup path
        """
        if not self.user_data:
            return None

        # 1. Trả về local user_info ngay nếu có (không gọi network)
        local_info = self.user_data.get("user_info")
        if local_info:
            return local_info

        # 2. Check memory cache
        cached = self.cache.get("user_info")
        if cached:
            return cached

        # 3. Fallback: gọi network (chỉ khi thực sự không có gì)
        try:
            response = requests.post(
                f"{KEYBOX_BASE_URL}/user.php",
                json={"action": "get_info", "username": self.user_data.get("username")},
                timeout=(3, 6),  # ✅ FIX: tuple timeout
            )

            if response.status_code == 200:
                data = response.json()
                if data.get("success"):
                    user_info = data.get("user_info")
                    self.cache.set("user_info", user_info)
                    return user_info
        except Exception as e:
            pass

        return {}
    
    def check_pro_status(self) -> Dict:
        """
        Kiểm tra trạng thái Pro/Free từ server qua API mới
        
        Returns:
            Dictionary với thông tin Pro status
        """
        username = self.get_username()
        if not username:
            return {
                'success': False,
                'is_pro': False,
                'plan': 'free',
                'message': 'Not logged in'
            }
        
        # Check cache first (cache 5 phút)
        cache_key = f"pro_status_{username}"
        cached = self.cache.get(cache_key)
        if cached:
            return cached
        
        try:
            # Gọi API mới app.php
            response = requests.post(
                f"{KEYBOX_BASE_URL}/app.php",
                json={"action": "check_pro", "username": username},
                timeout=(3, 6),  # ✅ FIX: tuple timeout
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get("success"):
                    result = {
                        'success': True,
                        'is_pro': data.get('user', {}).get('is_pro', False),
                        'plan': data.get('user', {}).get('plan', 'free'),
                        'tokens_used': data.get('user', {}).get('tokens_used', 0),
                        'tokens_limit': data.get('user', {}).get('tokens_limit', 1000000),
                        'tokens_percent': data.get('user', {}).get('tokens_percent', 0),
                        'plan_expire_date': data.get('user', {}).get('plan_expire_date'),
                        'days_remaining': data.get('user', {}).get('days_remaining'),
                        'features': data.get('features', {}),
                        'warnings': data.get('warnings', {}),
                        'message': 'Success'
                    }
                    
                    # Cache result for 5 minutes (ttl handled by CacheManager default)
                    self.cache.set(cache_key, result)
                    return result
                else:
                    return {
                        'success': False,
                        'is_pro': False,
                        'plan': 'free',
                        'message': data.get('message', 'Check failed')
                    }
            
            return {
                'success': False,
                'is_pro': False,
                'plan': 'free',
                'message': f'HTTP Error {response.status_code}'
            }
            
        except Exception as e:
            _err_msg = str(e)   # lưu trước khi Python xóa biến exception
            # Fallback to local check
            user_info = self.get_user_info()
            if user_info:
                plan = user_info.get('plan', 'free')
                is_pro = plan.lower() == 'pro' or user_info.get('is_pro', False)
                return {
                    'success': True,
                    'is_pro': is_pro,
                    'plan': plan,
                    'message': 'Using cached data',
                    'fallback': True
                }
            return {
                'success': False,
                'is_pro': False,
                'plan': 'free',
                'message': _err_msg,
                'fallback': True
            }


    def check_ban(self, use_cache: bool = True) -> dict:
        """Kiểm tra tài khoản có bị ban không"""
        username = self.get_username()
        if not username:
            return {'is_banned': False}

        # Cache nhẹ cho lần gửi tin nhắn (use_cache=True)
        # Realtime loop (use_cache=False) luôn gọi server thật
        now = time.time()
        if use_cache:
            cached = getattr(self, '_ban_cache', None)
            if cached:
                cache_result, cache_time = cached
                if cache_result.get('is_banned'):
                    return cache_result  # Đã bị ban → trả về ngay không cần check
                if now - cache_time < 30:
                    return cache_result  # Cache còn hạn 30s

        try:
            resp = requests.post(
                BAN_URL,
                json={"action": "check_ban", "username": username},
                timeout=(2, 4),  # ✅ FIX: tuple timeout
                allow_redirects=True,
            )
            if resp.status_code == 200:
                data = resp.json()
                # Nhận kết quả kể cả khi thiếu "success" field
                if isinstance(data, dict) and 'is_banned' in data:
                    result = {
                        'is_banned':  bool(data.get('is_banned', False)),
                        'ban_reason': data.get('ban_reason') or data.get('reason', ''),
                        'banned_at':  data.get('banned_at', ''),
                    }
                    self._ban_cache = (result, now)
                    return result
                # Fallback: success=true cũ
                if data.get("success"):
                    result = {
                        'is_banned':  bool(data.get('is_banned', False)),
                        'ban_reason': data.get('ban_reason') or data.get('reason', ''),
                        'banned_at':  data.get('banned_at', ''),
                    }
                    self._ban_cache = (result, now)
                    return result
        except Exception as e:
            pass
        return {'is_banned': False}


# ==================== SEARCH LIMIT MANAGER ====================
class SearchLimitManager:
    """
    Theo dõi giới hạn tìm kiếm web cho tài khoản Free.
    - Free: 20 lượt/ngày, reset lúc 00:00 theo giờ thực
    - Pro: không giới hạn
    - File local được mã hóa XOR+base64 + HMAC, không đọc/sửa được bằng mắt thường
    """
    FREE_DAILY_LIMIT = 20
    # FIX: _DATA_FILE là property để lấy đúng path sau khi DataPaths.ROOT được khởi tạo
    @property
    def _data_file(self) -> str:
        DataPaths.ensure_dirs()
        return os.path.join(DataPaths.ROOT, "search_limit.dat")
    # Key mã hóa cố định (obfuscated, không lưu plaintext)
    _ENC_KEY  = b"Gr0mGPT_s3cR3t_L1m1t_K3y_v2!@#$"
    _HMAC_KEY = b"Gr0mGPT_HM4C_v2_s@lt_K3y!secret#"

    def __init__(self, auth_manager):
        self.auth_manager = auth_manager
        self._data = self._load()

    # ── Public ───────────────────────────────────────────────

    def can_search(self) -> bool:
        if self._is_pro():
            return True
        self._reset_if_new_day()
        return self._data["count"] < self.FREE_DAILY_LIMIT

    def consume(self):
        if self._is_pro():
            return
        self._reset_if_new_day()
        self._data["count"] = min(self._data["count"] + 1, self.FREE_DAILY_LIMIT)
        self._save()

    def remaining(self) -> int:
        if self._is_pro():
            return 99999
        self._reset_if_new_day()
        return max(0, self.FREE_DAILY_LIMIT - self._data["count"])

    def reset_time_str(self) -> str:
        tomorrow = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0) + timedelta(days=1)
        delta = tomorrow - datetime.now()
        h, rem = divmod(int(delta.total_seconds()), 3600)
        m = rem // 60
        return f"{h:02d}:{m:02d}"

    # ── Private ───────────────────────────────────────────────

    def _is_pro(self) -> bool:
        try:
            info = self.auth_manager.get_user_info()
            return bool(info and (
                info.get("is_pro", False)
                or str(info.get("plan", "")).lower() == "pro"
            ))
        except Exception:
            return False

    def _today_str(self) -> str:
        return datetime.now().strftime("%Y-%m-%d")

    def _reset_if_new_day(self):
        today = self._today_str()
        if self._data.get("date") != today:
            self._data = {"date": today, "count": 0}
            self._save()

    # ── Mã hóa XOR + base64 + HMAC ───────────────────────────

    def _xor_bytes(self, data: bytes, key: bytes) -> bytes:
        """XOR cipher lặp key"""
        return bytes(b ^ key[i % len(key)] for i, b in enumerate(data))

    def _make_hmac(self, data: bytes) -> str:
        """HMAC-SHA256 để xác thực toàn vẹn"""
        import hmac as _hmac
        return _hmac.new(self._HMAC_KEY, data, hashlib.sha256).hexdigest()

    def _encrypt(self, obj: dict) -> bytes:
        """dict → JSON → XOR → base64"""
        raw = json.dumps(obj, separators=(",", ":")).encode("utf-8")
        enc = self._xor_bytes(raw, self._ENC_KEY)
        b64 = base64.b64encode(enc)
        mac = self._make_hmac(b64).encode("utf-8")
        # Format: MAC:BASE64
        return mac + b":" + b64

    def _decrypt(self, blob: bytes) -> dict:
        """base64 → XOR → JSON → dict, xác thực HMAC"""
        sep = blob.index(b":")
        mac_stored = blob[:sep].decode("utf-8")
        b64 = blob[sep + 1:]
        # Xác thực
        if self._make_hmac(b64) != mac_stored:
            raise ValueError("HMAC mismatch — file bị chỉnh sửa")
        enc = base64.b64decode(b64)
        raw = self._xor_bytes(enc, self._ENC_KEY)
        return json.loads(raw.decode("utf-8"))

    def _load(self) -> dict:
        try:
            if not os.path.exists(self._data_file):
                return {"date": self._today_str(), "count": 0}
            with open(self._data_file, "rb") as f:
                blob = f.read()
            return self._decrypt(blob)
        except Exception:
            # File hỏng hoặc bị giả mạo → reset về 0 (an toàn hơn là block user)
            self._save()  # ghi lại file mới sạch
            return {"date": self._today_str(), "count": 0}

    def _save(self):
        try:
            blob = self._encrypt(self._data)
            with open(self._data_file, "wb") as f:
                f.write(blob)
        except Exception as e:
            pass


# ==================== TOKEN MANAGER ====================
class TokenManager:
    """Token usage manager"""
    
    def __init__(self, auth_manager: AuthManager):
        """
        Initialize token manager
        
        Args:
            auth_manager: Authentication manager instance
        """
        self.auth_manager = auth_manager
        self.max_tokens = 100000000
        self.current_tokens = 0
        self.usage_history: List[Dict] = []
        self.load_token_count()
    
    def load_token_count(self):
        """Load token count from user info"""
        user_info = self.auth_manager.get_user_info()
        if user_info:
            self.current_tokens = user_info.get("tokens_used", 0)
            self.max_tokens = user_info.get("tokens_limit", 100000000)
    
    def can_chat(self) -> bool:
        """
        Check if user can send more messages
        Pro users không bị giới hạn
        
        Returns:
            bool: True if can chat, False otherwise
        """
        # Check if Pro user
        user_info = self.auth_manager.get_user_info()
        if user_info:
            is_pro = user_info.get("is_pro", False) or user_info.get("plan", "").lower() == "pro"
            if is_pro:
                return True  # Pro users không giới hạn
        
        return self.current_tokens < self.max_tokens
    
    def get_remaining_tokens(self) -> int:
        """
        Get remaining token count
        
        Returns:
            int: Remaining tokens
        """
        return max(0, self.max_tokens - self.current_tokens)
    
    def get_usage_percentage(self) -> float:
        """
        Get usage percentage
        
        Returns:
            float: Usage percentage (0-100)
        """
        return (self.current_tokens / self.max_tokens) * 100 if self.max_tokens > 0 else 0
    
    def add_usage(self, tokens_used: int):
        """
        Add token usage
        
        Args:
            tokens_used: Number of tokens used
        """
        self.current_tokens += tokens_used
        
        # Record usage
        self.usage_history.append({
            "timestamp": datetime.now().isoformat(),
            "tokens": tokens_used,
            "total": self.current_tokens
        })
        
        # Keep only last 100 records
        if len(self.usage_history) > 100:
            self.usage_history = self.usage_history[-100:]
        
        # Update server (background thread để không block UI)
        def _sync_tokens(total=self.current_tokens):
            try:
                import requests as _req
                _req.post(
                    f"{KEYBOX_BASE_URL}/user.php",
                    json={
                        "action": "update_tokens",
                        "username": self.auth_manager.get_username(),
                        "tokens_used": total,
                    },
                    timeout=(2, 4),  # ✅ FIX: tuple timeout
                )
            except Exception:
                pass
        import threading as _thr
        _thr.Thread(target=_sync_tokens, daemon=True).start()


# ==================== API KEY MANAGER ====================
class APIKeyManager:
    """API key management with caching and rotation"""
    
    def __init__(self):
        """Initialize API key manager — ✅ FIX: không fetch network trong constructor (lazy load)"""
        self.current_key: Optional[str] = None
        self.key_cache = CacheManager(max_size=10, ttl=3600)
        # Chỉ load từ cache local, KHÔNG gọi network ở đây
        # fetch_new_key() sẽ được gọi lần đầu khi thực sự cần key
        cached_key = self.key_cache.get("api_key")
        if cached_key:
            self.current_key = cached_key
    
    def fetch_new_key(self) -> bool:
        """
        Fetch new API key from server
        
        Returns:
            bool: True if successful, False otherwise
        """
        # Check cache first
        cached_key = self.key_cache.get("api_key")
        if cached_key:
            self.current_key = cached_key
            return True
        
        try:
            response = requests.get(f"{KEYBOX_LINK}/key.php", timeout=(3, 6))  # ✅ FIX: tuple timeout
            if response.status_code == 200:
                data = response.json()
                if data.get("success"):
                    self.current_key = data.get("api_key")
                    self.key_cache.set("api_key", self.current_key)
                    return True
        except Exception as e:
            pass
        
        return False
    
    def get_key(self) -> Optional[str]:
        """
        Get current API key
        
        Returns:
            API key or None
        """
        if not self.current_key:
            self.fetch_new_key()
        return self.current_key
    
    def refresh_key(self) -> bool:
        """
        Force refresh API key
        
        Returns:
            bool: True if successful, False otherwise
        """
        self.key_cache.clear()
        return self.fetch_new_key()


# ==================== SETTINGS MANAGER ====================
class SettingsManager:
    """Application settings manager"""
    
    def __init__(self):
        """Initialize settings manager"""
        # FIX: Dùng DataPaths.ROOT để đảm bảo settings.json cùng thư mục với data khác
        # Gọi ensure_dirs() để ROOT được khởi tạo đúng
        DataPaths.ensure_dirs()
        self.settings_file = os.path.join(DataPaths.ROOT, "settings.json")
        os.makedirs(DataPaths.ROOT, exist_ok=True)
        self.settings = self.load_settings()
    
    def load_settings(self) -> Dict:
        """
        Load settings from file
        
        Returns:
            Settings dictionary
        """
        default_settings = {
            "provider": DEFAULT_PROVIDER,
            "custom_models": {},
            "theme": "dark",
            "language": "vi",
            "auto_save": True,
            "show_timestamps": False,
            "enable_sounds": False,
            "max_context_messages": 50,
            "streaming_enabled": True,
            "code_highlighting": True,
            "auto_scroll": True,
            "pollinations_api_key": "",   # API key Pollinations.ai (tuỳ chọn)
        }
        
        if os.path.exists(self.settings_file):
            try:
                with open(self.settings_file, "rb") as f:
                    blob = f.read()
                # Thử đọc mã hóa trước, fallback plain JSON (migration cũ)
                try:
                    loaded = DataPaths.decrypt(blob)
                except Exception:
                    loaded = json.loads(blob.decode("utf-8", errors="replace"))
                default_settings.update(loaded)
            except Exception as e:
                pass
        
        return default_settings
    
    def save_settings(self) -> bool:
        """
        Save settings to file
        
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            DataPaths.write(self.settings_file, self.settings)
            return True
        except Exception as e:
            pass
            return False
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        Get setting value
        
        Args:
            key: Setting key
            default: Default value if key not found
            
        Returns:
            Setting value
        """
        return self.settings.get(key, default)
    
    def set(self, key: str, value: Any):
        """
        Set setting value
        
        Args:
            key: Setting key
            value: Setting value
        """
        self.settings[key] = value
        self.save_settings()
    
    def get_provider(self) -> str:
        """
        Get current AI provider
        
        Returns:
            Provider ID
        """
        return self.settings.get("provider", DEFAULT_PROVIDER)

    def set_provider(self, provider_id: str):
        """Set current AI provider"""
        self.settings["provider"] = provider_id
        self.save_settings()


# ==================== FILE MANAGER ====================
class WebSearchEngine:
    """
    Web search engine dùng DuckDuckGo HTML (không cần API key).
    Scrape nhẹ, không làm lag máy, chạy trong thread riêng.
    """

    SEARCH_URL  = "https://html.duckduckgo.com/html/"
    FETCH_TIMEOUT = 8    # giây mỗi request
    MAX_RESULTS  = 5     # số kết quả tối đa
    MAX_CONTENT  = 2000  # ký tự tối đa mỗi trang

    # Từ khóa báo hiệu cần tìm kiếm web
    TRIGGER_KEYWORDS = [
        "hiện tại", "mới nhất", "hôm nay", "năm nay", "tháng này",
        "gần đây", "vừa ra mắt", "latest", "current", "today", "recently",
        "2024", "2025", "2026", "tin tức", "news", "update", "cập nhật",
        "giá", "price", "tỷ giá", "thời tiết", "weather", "bao nhiêu",
        "kết quả", "result", "who is", "ai là", "tìm kiếm", "search",
        "tra cứu", "lookup", "thông tin về", "info about", "wiki",
        "theo báo", "theo nguồn", "theo trang web",
    ]

    def __init__(self):
        self._session = requests.Session()
        self._session.headers.update({
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Safari/537.36"
            ),
            "Accept-Language": "vi-VN,vi;q=0.9,en-US;q=0.8,en;q=0.7",
        })

    # ── Public API ──────────────────────────────────────────────

    def should_search(self, message: str) -> bool:
        """Quyết định có cần tìm web không dựa trên từ khóa"""
        lower = message.lower()
        return any(kw in lower for kw in self.TRIGGER_KEYWORDS)

    def search_and_summarize(self, query: str,
                              on_status=None) -> str:
        """
        Tìm kiếm DuckDuckGo → lấy snippet → trả về context string.
        on_status(text): callback cập nhật trạng thái (gọi từ thread phụ).
        """
        try:
            if on_status:
                on_status("🔍 Đang tìm kiếm web...")

            results = self._ddg_search(query)
            if not results:
                return ""

            if on_status:
                on_status(f"🌐 Đang đọc {len(results)} nguồn...")

            context_parts = []
            for i, r in enumerate(results[:self.MAX_RESULTS]):
                snippet = r.get("snippet", "").strip()
                title   = r.get("title",   "").strip()
                url     = r.get("url",     "").strip()

                # Thử fetch trang để lấy thêm nội dung (nhẹ nhàng)
                full = self._light_fetch(url)

                part = f"[Nguồn {i+1}] {title}\nURL: {url}\n"
                if full:
                    part += f"Nội dung: {full[:self.MAX_CONTENT]}"
                elif snippet:
                    part += f"Tóm tắt: {snippet}"
                context_parts.append(part)

            if on_status:
                on_status("✅ Đã thu thập xong, đang phân tích...")

            return (
                "=== KẾT QUẢ TÌM KIẾM WEB ===\n"
                + "\n\n".join(context_parts)
                + "\n=== HẾT KẾT QUẢ ===\n"
                + "Hãy dùng thông tin trên để trả lời chính xác và đầy đủ."
            )

        except Exception as e:
            pass
            return ""

    # ── Private helpers ─────────────────────────────────────────

    def _ddg_search(self, query: str) -> list:
        """Scrape DuckDuckGo HTML, trả về list {title, url, snippet}"""
        results = []
        try:
            resp = self._session.post(
                self.SEARCH_URL,
                data={"q": query, "b": "", "kl": "vn-vi"},
                timeout=self.FETCH_TIMEOUT,
            )
            if resp.status_code != 200:
                return results

            html = resp.text
            # Parse thô bằng regex (không cần BeautifulSoup)
            # Tìm các result block
            pattern_title = re.compile(
                r'<a[^>]+class="result__a"[^>]*href="([^"]+)"[^>]*>(.*?)</a>',
                re.DOTALL
            )
            pattern_snippet = re.compile(
                r'<a[^>]+class="result__snippet"[^>]*>(.*?)</a>',
                re.DOTALL
            )
            titles   = pattern_title.findall(html)
            snippets = [re.sub(r"<[^>]+>", "", s).strip()
                        for s in pattern_snippet.findall(html)]

            for idx, (url, title) in enumerate(titles[:self.MAX_RESULTS]):
                clean_title = re.sub(r"<[^>]+>", "", title).strip()
                # Decode DuckDuckGo redirect URL
                real_url = self._extract_real_url(url)
                results.append({
                    "title":   clean_title,
                    "url":     real_url,
                    "snippet": snippets[idx] if idx < len(snippets) else "",
                })

        except Exception as e:
            pass

        return results

    def _extract_real_url(self, ddg_url: str) -> str:
        """Lấy URL thật từ redirect của DuckDuckGo"""
        try:
            if "uddg=" in ddg_url:
                import urllib.parse
                parsed = urllib.parse.parse_qs(urllib.parse.urlparse(ddg_url).query)
                return urllib.parse.unquote(parsed.get("uddg", [ddg_url])[0])
        except Exception:
            pass
        return ddg_url

    def _light_fetch(self, url: str) -> str:
        """Fetch trang web, trích xuất text thuần — nhẹ, không làm lag"""
        try:
            if not url.startswith("http"):
                return ""
            # Chỉ fetch text (không tải ảnh, css)
            resp = self._session.get(
                url,
                timeout=self.FETCH_TIMEOUT,
                stream=False,
                headers={"Accept": "text/html"},
            )
            if resp.status_code != 200:
                return ""
            # Lấy tối đa 50KB để tránh lag
            html = resp.text[:50000]
            # Xóa script/style/html tags
            html = re.sub(r"<script[^>]*>.*?</script>", "", html, flags=re.DOTALL)
            html = re.sub(r"<style[^>]*>.*?</style>",  "", html, flags=re.DOTALL)
            html = re.sub(r"<[^>]+>", " ", html)
            # Dọn whitespace thừa
            text = re.sub(r"\s{3,}", "\n", html).strip()
            return text[:self.MAX_CONTENT]
        except Exception:
            return ""


class FileManager:
    """File upload and management"""
    
    def __init__(self):
        """Initialize file manager"""
        self.uploaded_files: List[FileInfo] = []
        self.max_files = 10
        self.max_file_size = 50 * 1024 * 1024  # 50MB
        
        self.supported_image_extensions = {
            ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".ico", ".svg",
            ".tiff", ".tif", ".avif", ".heic", ".heif",
        }
        
        # Các extension đọc được dưới dạng text
        self.text_extensions = {
            ".txt", ".py", ".js", ".html", ".htm", ".css", ".json", ".md",
            ".csv", ".java", ".cpp", ".c", ".h", ".php", ".rb", ".go", ".rs",
            ".swift", ".kt", ".ts", ".jsx", ".tsx", ".xml", ".yaml", ".yml",
            ".sql", ".sh", ".bat", ".ps1", ".r", ".m", ".scala", ".dart",
            ".log", ".ini", ".cfg", ".conf", ".toml", ".env", ".gitignore",
            ".dockerfile", ".tf", ".vue", ".svelte", ".lua", ".ex", ".exs",
            ".cs", ".vb", ".asm", ".s", ".f90", ".f95", ".jl", ".pl", ".pm",
            ".hs", ".elm", ".clj", ".coffee", ".sass", ".scss", ".less",
        }
    
    def read_file(self, filepath: str) -> Tuple[Optional[FileInfo], Optional[str]]:
        """Read ANY file — text, image, or binary"""
        try:
            file_path = Path(filepath)
            file_extension = file_path.suffix.lower()
            file_name = file_path.name
            file_size = os.path.getsize(filepath)
            
            # Check file size
            if file_size > self.max_file_size:
                return None, f"❌ File quá lớn (tối đa {self.max_file_size // 1024 // 1024}MB)"
            
            # ── Ảnh ──
            if file_extension in self.supported_image_extensions:
                with open(filepath, "rb") as f:
                    image_data = base64.b64encode(f.read()).decode("utf-8")
                return FileInfo(
                    name=file_name, extension=file_extension,
                    size=file_size, content=image_data,
                    file_type=FileType.IMAGE, path=filepath,
                    hash=SecurityManager.calculate_file_hash(image_data),
                ), None
            
            # ── Text / Code ──
            if file_extension in self.text_extensions or file_extension == "":
                try:
                    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
                        content = f.read()
                    file_type = FileType.CODE if file_extension in {
                        ".py", ".js", ".ts", ".jsx", ".tsx", ".java", ".cpp",
                        ".c", ".h", ".cs", ".go", ".rs", ".php", ".rb", ".swift",
                        ".kt", ".scala", ".dart", ".lua", ".sh", ".bat", ".ps1",
                    } else FileType.TEXT
                    return FileInfo(
                        name=file_name, extension=file_extension,
                        size=file_size, content=content,
                        file_type=file_type, path=filepath,
                        hash=SecurityManager.calculate_file_hash(content),
                    ), None
                except Exception:
                    pass  # fallback to binary
            
            # ── Thử đọc text cho bất kỳ extension nào (fallback) ──
            try:
                with open(filepath, "r", encoding="utf-8", errors="strict") as f:
                    content = f.read()
                return FileInfo(
                    name=file_name, extension=file_extension,
                    size=file_size, content=content,
                    file_type=FileType.TEXT, path=filepath,
                    hash=SecurityManager.calculate_file_hash(content),
                ), None
            except Exception:
                pass
            
            # ── Binary — đọc dưới dạng base64 ──
            with open(filepath, "rb") as f:
                raw = f.read()
            b64 = base64.b64encode(raw).decode("utf-8")
            # Thử decode một phần để mô tả
            preview = ""
            try:
                preview = raw[:2000].decode("utf-8", errors="replace")
            except Exception:
                preview = f"(binary, {len(raw)} bytes)"
            
            content = f"[BINARY FILE - base64 preview]\n{preview}"
            return FileInfo(
                name=file_name, extension=file_extension,
                size=file_size, content=content,
                file_type=FileType.TEXT, path=filepath,
                hash=SecurityManager.calculate_file_hash(b64),
            ), None
        
        except Exception as e:
            return None, f"❌ Lỗi đọc file: {str(e)}"
    
    def add_file(self, file_info: FileInfo):
        """
        Add file to uploaded files list
        
        Args:
            file_info: File information
        """
        # Remove oldest if limit reached
        if len(self.uploaded_files) >= self.max_files:
            self.uploaded_files.pop(0)
        
        self.uploaded_files.append(file_info)
    
    def clear_files(self):
        """Clear all uploaded files"""
        self.uploaded_files.clear()
    
    def format_file_for_ai(self, file_info: FileInfo) -> str:
        """Format file content for AI processing — supports all file types"""
        ext = file_info.extension.lstrip(".")
        size_kb = file_info.size / 1024
        
        if file_info.file_type == FileType.IMAGE:
            return (
                f"🖼️ **Ảnh: {file_info.name}**\n"
                f"📊 Thông tin: .{ext} | {size_kb:.1f} KB\n\n"
                "Hãy phân tích ảnh này và mô tả những gì bạn thấy."
            )
        
        content = file_info.content
        lines = content.count("\n") + 1
        lang = ext if ext else "text"
        
        # Giới hạn nội dung gửi AI nếu file quá lớn (>100KB)
        max_chars = 80000
        truncated = ""
        if len(content) > max_chars:
            content = content[:max_chars]
            truncated = f"\n\n⚠️ *File bị cắt bớt — chỉ hiển thị {max_chars} ký tự đầu*"
        
        return (
            f"📄 **File: {file_info.name}**\n"
            f"📊 Thông tin: .{ext} | {lines} dòng | {size_kb:.1f} KB\n\n"
            f"```{lang}\n{content}\n```"
            f"{truncated}\n\n"
            "Hãy phân tích file này và đưa ra nhận xét, gợi ý cải thiện nếu có."
        )
    
    def load_file(self, filepath: str) -> Optional[FileInfo]:
        """
        Load a text/code file
        
        Args:
            filepath: Path to file
            
        Returns:
            FileInfo object or None if error
        """
        file_info, error = self.read_file(filepath)
        if error:
            pass
            return None
        return file_info
    
    def load_image(self, filepath: str) -> Optional[FileInfo]:
        """
        Load an image file
        
        Args:
            filepath: Path to image file
            
        Returns:
            FileInfo object or None if error
        """
        file_info, error = self.read_file(filepath)
        if error:
            pass
            return None
        
        # Verify it's an image
        if file_info and file_info.file_type != FileType.IMAGE:
            pass
            return None
        
        return file_info


# ==================== CONVERSATION MEMORY ====================
class ConversationMemory:
    """Conversation memory manager with persistence"""
    
    def __init__(self, auth_manager: AuthManager):
        """
        Initialize conversation memory
        
        Args:
            auth_manager: Authentication manager instance
        """
        self.auth_manager = auth_manager
        self.conversation_history: List[ChatMessage] = []
        self.user_preferences: Dict = {}
        self.code_improvements: List[str] = []
        self.chat_sessions: List[ChatSession] = []
        self.current_session_id: Optional[str] = None
        self.all_sessions_data: Dict[str, Dict] = {}
        self.max_sessions = 100
        self.max_context_messages = 50
        
        # Pagination for server sync
        self.current_page = 0
        self.page_size = 10
        self.has_more_sessions = True
        self.is_loading = False
        
        self.load_memory()
    
    # ══════════════════════════════════════════════════════════
    # CREDENTIALS HELPER
    # ══════════════════════════════════════════════════════════
    def _credentials(self) -> Tuple[str, str]:
        """Trả (username, password) từ auth_manager"""
        u = self.auth_manager.get_username()
        p = self.auth_manager.user_data.get("password", "") \
            if self.auth_manager.user_data else ""
        return u, p

    # ══════════════════════════════════════════════════════════
    # ĐẾM SESSION TRÊN SERVER (dùng checkuser.php)
    # ══════════════════════════════════════════════════════════
    def count_server_sessions(self) -> int:
        """Gọi checkuser.php để lấy số session đang có trên server.
        Trả về -1 nếu lỗi kết nối."""
        u, p = self._credentials()
        if not u or not p:
            return -1
        try:
            resp = requests.post(
                CHECKUSER_URL,
                json={"username": u, "password": p},
                timeout=(2, 4),  # ✅ FIX: tuple timeout
            )
            if resp.status_code == 200:
                d = resp.json()
                if d.get("success"):
                    return int(d.get("session_count", 0))
            return -1
        except Exception as e:
            pass
            return -1

    # ══════════════════════════════════════════════════════════
    # ĐẾM SESSION LOCAL (history-side)
    # ══════════════════════════════════════════════════════════
    def count_local_sessions(self) -> int:
        """Đọc sessions.dat và đếm số session đang lưu local.
        Trả về 0 nếu file không tồn tại hoặc rỗng."""
        u = self.auth_manager.get_username()
        if not u:
            return 0
        idx = DataPaths.sessions_index_file(u)
        if not os.path.exists(idx):
            return 0
        try:
            d = DataPaths.read(idx)
            if d.get("owner") != u:
                return 0
            return len(d.get("sessions", []))
        except Exception:
            return 0

    # ══════════════════════════════════════════════════════════
    # KÉO TOÀN BỘ DỮ LIỆU TỪ SERVER VỀ LOCAL
    # ══════════════════════════════════════════════════════════
    def get_server_session_ids(self) -> list:
        """Lấy danh sách session_id đang có trên server"""
        u, p = self._credentials()
        if not u or not p:
            return []
        try:
            resp = requests.post(
                DONGBO_URL,
                json={"action": "get_all_sessions", "username": u, "password": p},
                timeout=(3, 6),  # ✅ FIX: tuple timeout
            )
            if resp.status_code == 200:
                d = resp.json()
                if d.get("success"):
                    return [s.get("id") for s in d.get("sessions", []) if s.get("id")]
        except Exception as e:
            pass
        return []

    def push_missing_to_server(self, on_progress=None) -> Tuple[int, int]:
        """
        So sánh local vs server — push các session local mà server chưa có.
        Trả về (pushed_count, total_local).
        """
        u, p = self._credentials()
        if not u or not p:
            return 0, 0

        # Đọc danh sách sessions local
        idx_path = DataPaths.sessions_index_file(u)
        if not os.path.exists(idx_path):
            return 0, 0
        try:
            idx = DataPaths.read(idx_path)
            local_sessions = idx.get("sessions", [])
        except Exception:
            return 0, 0

        if not local_sessions:
            return 0, 0

        # Lấy danh sách session_id trên server
        server_ids = set(self.get_server_session_ids())

        pushed = 0
        for sess_dict in local_sessions:
            sid = sess_dict.get("id")
            if not sid or sid in server_ids:
                continue  # Server đã có, bỏ qua

            # Đọc nội dung chat từ file .gromapp
            chat_path = DataPaths.chat_file(u, sid)
            if not os.path.exists(chat_path):
                continue
            try:
                chat_data = DataPaths.read(chat_path)
            except Exception:
                continue

            # Kiểm tra có bot reply không
            history = chat_data.get("history", [])
            has_assistant = any(m.get("role") == "assistant" for m in history)
            if not has_assistant:
                continue

            if on_progress:
                on_progress(f"📤 Uploading {pushed + 1} session lên server...")

            try:
                resp = requests.post(
                    DONGBO_URL,
                    json={
                        "action":   "save_session",
                        "username": u,
                        "password": p,
                        "session":  sess_dict,
                        "data":     chat_data,
                    },
                    timeout=(3, 10),  # ✅ FIX: tuple timeout
                )
                if resp.status_code == 200 and resp.json().get("success"):
                    pushed += 1
                else:
                    pass
            except Exception as e:
                pass

        return pushed, len(local_sessions)

    def pull_all_from_server(self, on_progress=None) -> Tuple[bool, str]:
        """
        Kéo toàn bộ sessions + nội dung chat từ dongbo.php về đĩa.
        Chỉ gọi khi phát hiện local thiếu so với server.
        on_progress(msg): callback cập nhật label UI (optional).
        """
        u, p = self._credentials()
        print(f"[PULL] user={u}, pass={'***' if p else 'EMPTY'}")
        if not u or not p:
            print("[PULL] Thiếu credentials, abort")
            return False, "Thiếu thông tin đăng nhập"

        # ── Bước 1: lấy danh sách session ─────────────────────
        if on_progress:
            on_progress("📋 Đang lấy danh sách đoạn chat...")
        try:
            print(f"[PULL] Gọi {DONGBO_URL} action=get_all_sessions...")
            resp = requests.post(
                DONGBO_URL,
                json={"action": "get_all_sessions", "username": u, "password": p},
                timeout=(3, 12),  # ✅ FIX: tuple timeout
            )
            print(f"[PULL] HTTP status: {resp.status_code}")
            if resp.status_code != 200:
                return False, f"Lỗi HTTP {resp.status_code}"
            rdata = resp.json()
            print(f"[PULL] Server response: success={rdata.get('success')}, sessions={len(rdata.get('sessions',[]))}")
            if not rdata.get("success"):
                print(f"[PULL] Server lỗi: {rdata.get('message')}")
                return False, rdata.get("message", "Lỗi server")
            remote_sessions = rdata.get("sessions", [])
        except Exception as e:
            print(f"[PULL] Exception: {e}")
            return False, f"Lỗi kết nối: {e}"

        if not remote_sessions:
            print("[PULL] Server trả về 0 sessions")
            return True, "Server không có dữ liệu"

        total = len(remote_sessions)
        if on_progress:
            on_progress(f"📥 Đang tải {total} đoạn chat...")

        # ── Bước 2: merge session list (không ghi đè cái local đã có) ─
        DataPaths.ensure_dirs(u)
        existing_map = {s.id: s for s in self.chat_sessions}
        new_remote = [s for s in remote_sessions if s["id"] not in existing_map]
        # Session đã có local nhưng server có nhiều tin hơn → cũng cần re-download
        stale_remote = [
            s for s in remote_sessions
            if s["id"] in existing_map
            and s.get("message_count", 0) > existing_map[s["id"]].message_count
        ]

        # Thêm session mới vào đầu danh sách
        new_session_objs = [
            ChatSession(
                id=s["id"],
                title=s["title"],
                timestamp=s["timestamp"],
                message_count=s.get("message_count", 0),
                session_type=SessionType(s.get("type", "general")),
                starred=s.get("starred", False),
                tags=s.get("tags", [])
            )
            for s in new_remote
        ]
        self.chat_sessions = new_session_objs + self.chat_sessions

        # Cập nhật message_count cho session cũ bị stale
        for s in stale_remote:
            local_sess = existing_map.get(s["id"])
            if local_sess:
                local_sess.message_count = s.get("message_count", 0)

        # ── Bước 3: tải nội dung session MỚI + session OUTDATED ──────────
        downloaded = 0
        sessions_to_download = [
            s for s in self.chat_sessions
            if s.id in {x["id"] for x in new_remote + stale_remote}
        ]
        for i, sess in enumerate(sessions_to_download):
            if on_progress:
                on_progress(f"📥 Đang tải {i+1}/{len(sessions_to_download)} đoạn chat...")
            try:
                r2 = requests.post(
                    DONGBO_URL,
                    json={
                        "action":     "get_session_data",
                        "username":   u,
                        "password":   p,
                        "session_id": sess.id,
                    },
                    timeout=(3, 12),  # ✅ FIX: tuple timeout
                )
                if r2.status_code == 200:
                    d2 = r2.json()
                    if d2.get("success"):
                        chat_data = d2.get("data", {})
                        chat_data["owner"] = u
                        DataPaths.write(DataPaths.chat_file(u, sess.id), chat_data)
                        self.all_sessions_data[sess.id] = chat_data
                        downloaded += 1
            except Exception as e2:
                pass

        # ── Bước 4: lưu index xuống đĩa ───────────────────────
        try:
            DataPaths.write(
                DataPaths.sessions_index_file(u),
                {
                    "owner":           u,
                    "sessions":        [s.to_dict() for s in self.chat_sessions],
                    "last_session_id": None,
                    "preferences":     self.user_preferences,
                    "last_updated":    datetime.now().isoformat(),
                }
            )
        except Exception as e:
            pass

        msg = f"Đã đồng bộ {downloaded}/{len(sessions_to_download)} đoạn chat mới từ server"
        return True, msg

    # ══════════════════════════════════════════════════════════
    # PUSH 1 SESSION LÊN SERVER (nền, sau mỗi lần chat)
    # ══════════════════════════════════════════════════════════
    def manual_sync_from_server(self, on_done=None):
        """Buộc pull toàn bộ sessions từ server về local, bất kể số lượng.
        Dùng cho nút đồng bộ thủ công. on_done(ok, msg) callback."""
        u, p = self._credentials()
        if not u or not p:
            if on_done: on_done(False, "Chưa đăng nhập")
            return
        def _run():
            ok, msg = self.pull_all_from_server()
            if on_done:
                on_done(ok, msg)
        threading.Thread(target=_run, daemon=True).start()

    def _push_session_bg(self, session_id: str):
        """Đẩy 1 session lên dongbo.php trong background — không block UI"""
        # Snapshot data ngay tại đây (main thread) để tránh race condition
        data_snapshot = self.all_sessions_data.get(session_id, {})
        history = data_snapshot.get("history", [])
        has_assistant = any(m.get("role") == "assistant" for m in history)
        if not has_assistant:
            return  # Chưa có bot reply → không push

        def _run():
            try:
                u, p = self._credentials()
                if not u or not p:
                    return
                session = next((s for s in self.chat_sessions if s.id == session_id), None)
                if not session:
                    return
                resp = requests.post(
                    DONGBO_URL,
                    json={
                        "action":   "save_session",
                        "username": u,
                        "password": p,
                        "session":  session.to_dict(),
                        "data":     data_snapshot,
                    },
                    timeout=(3, 10),  # ✅ FIX: tuple timeout
                )
                if resp.status_code == 200 and resp.json().get("success"):
                    pass
                else:
                    pass
            except Exception as e:
                pass
        threading.Thread(target=_run, daemon=True).start()

    # ══════════════════════════════════════════════════════════
    # TẢI 1 SESSION TỪ SERVER (khi click session bị mất local)
    # ══════════════════════════════════════════════════════════
    def download_session_data(self, session_id: str) -> Tuple[bool, str]:
        """Tải nội dung 1 session từ dongbo.php về local.
        Thử đĩa cục bộ trước — chỉ gọi server nếu không có."""
        if not self.auth_manager.is_logged_in():
            return False, "Chưa đăng nhập"

        u = self.auth_manager.get_username()
        # Thử đọc từ đĩa trước
        if u and self.load_session_data(session_id):
            return True, "Đã tải từ bộ nhớ cục bộ"

        u, p = self._credentials()
        if not u or not p:
            return False, "Thiếu thông tin đăng nhập"

        try:
            resp = requests.post(
                DONGBO_URL,
                json={
                    "action":     "get_session_data",
                    "username":   u,
                    "password":   p,
                    "session_id": session_id,
                },
                timeout=(3, 12),  # ✅ FIX: tuple timeout
            )
            raw = resp.text.strip()
            if not raw:
                return False, "Server trả về dữ liệu rỗng"
            try:
                data = resp.json()
            except Exception:
                return False, "Dữ liệu server không hợp lệ"

            if data.get("success"):
                session_data = data.get("data", {})
                session_data["owner"] = u
                DataPaths.ensure_dirs(u)
                DataPaths.write(DataPaths.chat_file(u, session_id), session_data)
                self.all_sessions_data[session_id] = session_data
                return True, "Đã tải session từ server"
            return False, data.get("message", "Download thất bại")

        except requests.exceptions.ConnectionError:
            return False, "Không có kết nối mạng"
        except requests.exceptions.Timeout:
            return False, "Kết nối server bị timeout"
        except Exception as e:
            pass
            return False, f"Lỗi: {e}"
    
    def load_memory(self):
        """Load sessions index từ history-side/{user}/sessions.dat (index) + history-chat/*.gromapp (chat)
           Cách ly hoàn toàn theo username — không bao giờ load data của user khác."""
        if not self.auth_manager.is_logged_in():
            return

        username = getattr(self, 'auth_manager', None) and self.auth_manager.get_username() or ''
        DataPaths.ensure_dirs(username)

        idx_file = DataPaths.sessions_index_file(username)
        if not os.path.exists(idx_file):
            return

        try:
            data = DataPaths.read(idx_file)

            # Bảo vệ: chỉ load data đúng chủ sở hữu
            if data.get("owner") != username:
                pass
                return

            self.chat_sessions = [
                ChatSession(
                    id=s["id"],
                    title=s["title"],
                    timestamp=s["timestamp"],
                    message_count=s.get("message_count", 0),
                    session_type=SessionType(s.get("type", "general")),
                    starred=s.get("starred", False),
                    tags=s.get("tags", [])
                )
                for s in data.get("sessions", [])
            ]

            # Load last active session từ history-chat
            last_id = data.get("last_session_id")
            if last_id:
                self._load_chat_file(username, last_id)

            self.user_preferences = data.get("preferences", {})

        except Exception as e:
            pass
            self.chat_sessions = []
            self.all_sessions_data = {}

    def _load_chat_file(self, username: str, session_id: str):
        """Đọc nội dung chat từ history-chat/{user}/{session_id}.gromapp"""
        chat_path = DataPaths.chat_file(username, session_id)
        if not os.path.exists(chat_path):
            return
        try:
            d = DataPaths.read(chat_path)
            if d.get("owner") != username:
                return
            self.current_session_id = session_id
            self.all_sessions_data[session_id] = d
            self.conversation_history = [
                ChatMessage(
                    role=MessageRole(m["role"]),
                    content=m["content"],
                    timestamp=m["timestamp"],
                    metadata=m.get("metadata", {}),
                )
                for m in d.get("history", [])
            ]
        except Exception as e:
            pass

    def save_memory(self) -> bool:
        """Lưu sessions index vào history-side, chat vào history-chat — mã hóa"""
        if not self.auth_manager.is_logged_in():
            pass
            return False

        username = getattr(self, 'auth_manager', None) and self.auth_manager.get_username() or ''
        DataPaths.ensure_dirs(username)

        try:
            # Lưu nội dung chat hiện tại (luôn lưu, không cần kiểm tra chat_sessions)
            if self.current_session_id and self.conversation_history:
                pass
                chat_data = {
                    "owner": username,
                    "session_id": self.current_session_id,
                    "history": [m.to_dict() for m in self.conversation_history],
                    "timestamp": datetime.now().isoformat(),
                }
                DataPaths.write(
                    DataPaths.chat_file(username, self.current_session_id),
                    chat_data,
                )
                # Cập nhật cache memory để load_session_data không cần đọc đĩa lần 2
                self.all_sessions_data[self.current_session_id] = chat_data

            # Lưu index sessions
            DataPaths.write(
                DataPaths.sessions_index_file(username),
                {
                    "owner": username,
                    "sessions": [s.to_dict() for s in self.chat_sessions],
                    "last_session_id": self.current_session_id,
                    "preferences": self.user_preferences,
                    "last_updated": datetime.now().isoformat(),
                }
            )

            # Đẩy session hiện tại lên server trong nền (sau mỗi lần chat/tạo session)
            if self.current_session_id:
                self._push_session_bg(self.current_session_id)

            return True

        except Exception as e:
            pass
            return False

    def add_message(self, role: MessageRole, content: str, metadata: Dict = None):
        """
        Add message to conversation history
        
        Args:
            role: Message role
            content: Message content
            metadata: Optional metadata
        """
        message = ChatMessage(
            role=role,
            content=content,
            timestamp=datetime.now().isoformat(),
            metadata=metadata or {}
        )
        
        self.conversation_history.append(message)
        
        # Create new session if first message
        if len(self.conversation_history) == 1 and role == MessageRole.USER and not self.current_session_id:
            self.create_new_session(content)
        
        self.save_memory()
    
    def create_new_session(self, first_message: str):
        """
        Create new chat session
        
        Args:
            first_message: First message content for title
        """
        title = first_message[:50] + "..." if len(first_message) > 50 else first_message
        session_id = SecurityManager.generate_session_id()
        
        session = ChatSession(
            id=session_id,
            title=title,
            timestamp=datetime.now().isoformat(),
            message_count=1,
            session_type=SessionType.GENERAL
        )
        
        self.chat_sessions.insert(0, session)
        self.current_session_id = session_id
        self.save_memory()
    
    def update_session_count(self):
        """Update message count for current session"""
        if self.current_session_id:
            for session in self.chat_sessions:
                if session.id == self.current_session_id:
                    session.message_count = len(self.conversation_history)
                    self.save_memory()
                    break
    
    def start_new_session(self):
        """Start a new empty session"""
        # Lưu session hiện tại ra đĩa TRƯỚC khi reset
        if self.current_session_id and self.conversation_history:
            # Flush vào cache
            username = getattr(self, 'auth_manager', None) and self.auth_manager.get_username() or ''
            chat_data = {
                "owner": username,
                "session_id": self.current_session_id,
                "history": [msg.to_dict() for msg in self.conversation_history],
                "timestamp": datetime.now().isoformat(),
            }
            self.all_sessions_data[self.current_session_id] = chat_data
            # Ghi ra file đĩa ngay (không async)
            try:
                DataPaths.write(
                    DataPaths.chat_file(username, self.current_session_id),
                    chat_data,
                )
            except Exception as e:
                pass

        # Reset current session
        self.current_session_id = None
        self.conversation_history = []
        self.save_memory()
    
    def force_reload_session_data(self, session_id: str) -> bool:
        """Buộc đọc lại từ đĩa, bỏ qua guard 'đang active' — dùng sau khi auto-sync ghi file mới."""
        username = getattr(self, 'auth_manager', None) and self.auth_manager.get_username() or ''
        if not username:
            return False
        chat_path = DataPaths.chat_file(username, session_id)
        if not os.path.exists(chat_path):
            return False
        try:
            d = DataPaths.read(chat_path)
            if d.get("owner") and d.get("owner") != username:
                return False
            history = d.get("history", [])
            self.conversation_history = [
                ChatMessage(
                    role=MessageRole(msg["role"]),
                    content=msg["content"],
                    timestamp=msg["timestamp"],
                    metadata=msg.get("metadata", {})
                )
                for msg in history
            ]
            self.current_session_id = session_id
            self.all_sessions_data[session_id] = d
            return True
        except Exception:
            return False

    def load_session_data(self, session_id: str) -> bool:
        """
        Load session data — đọc từ memory hoặc từ file .dat trên đĩa.

        Args:
            session_id: Session ID

        Returns:
            bool: True if successful, False otherwise
        """
        # 0) Nếu đang load đúng session hiện tại VÀ có conversation_history → dùng luôn
        #    Tránh mất bot message đang stream hoặc vừa xong chưa kịp flush vào cache
        if session_id == self.current_session_id and self.conversation_history:
            pass
            return True  # conversation_history đã đúng, không cần làm gì

        # 1) Nếu đã có trong memory thì dùng luôn
        if session_id in self.all_sessions_data:
            self.current_session_id = session_id
            history = self.all_sessions_data[session_id].get("history", [])
            try:
                self.conversation_history = [
                    ChatMessage(
                        role=MessageRole(msg["role"]),
                        content=msg["content"],
                        timestamp=msg["timestamp"],
                        metadata=msg.get("metadata", {})
                    )
                    for msg in history
                ]
            except Exception as e:
                pass
                self.conversation_history = []
            return True

        # 2) Thử đọc từ file .gromapp trên đĩa (history-chat/{user}/{id}.gromapp)
        username = getattr(self, 'auth_manager', None) and self.auth_manager.get_username() or ''
        if not username:
            return False

        chat_path = DataPaths.chat_file(username, session_id)
        if not os.path.exists(chat_path):
            pass
            return False

        try:
            d = DataPaths.read(chat_path)
            # Kiểm tra owner
            if d.get("owner") and d.get("owner") != username:
                pass
                return False

            history = d.get("history", [])
            self.conversation_history = [
                ChatMessage(
                    role=MessageRole(msg["role"]),
                    content=msg["content"],
                    timestamp=msg["timestamp"],
                    metadata=msg.get("metadata", {})
                )
                for msg in history
            ]
            self.current_session_id = session_id
            # Cache vào memory để lần sau không phải đọc đĩa
            self.all_sessions_data[session_id] = d
            return True

        except Exception as e:
            pass
            return False
    
    def delete_session(self, session_id: str):
        """Delete session — xóa local + xóa trên server"""
        username = getattr(self, 'auth_manager', None) and self.auth_manager.get_username() or ''

        self.chat_sessions = [s for s in self.chat_sessions if s.id != session_id]
        self.all_sessions_data.pop(session_id, None)

        # Xóa file chat vật lý local
        if username:
            DataPaths.delete_chat_file(username, session_id)

        # Reset state TRƯỚC KHI save
        if self.current_session_id == session_id:
            self.current_session_id = None
            self.conversation_history = []

        self.save_memory()

        # Xóa trên server (nền — không block UI)
        def _delete_server():
            try:
                u, p = self._credentials()
                if not u or not p:
                    return
                resp = requests.post(
                    DONGBO_URL,
                    json={
                        "action":     "delete_session",
                        "username":   u,
                        "password":   p,
                        "session_id": session_id,
                    },
                    timeout=(3, 6),  # ✅ FIX: tuple timeout
                )
                if resp.status_code == 200 and resp.json().get("success"):
                    pass
                else:
                    pass
            except Exception as e:
                pass
        threading.Thread(target=_delete_server, daemon=True).start()
    
    def get_context_for_api(self, max_messages: Optional[int] = None,
                             pro_mode: bool = False) -> List[Dict]:
        """
        Get conversation context for API.
        Pro mode: gửi toàn bộ lịch sử, nếu quá dài thì tóm tắt phần cũ.

        Args:
            max_messages: Maximum messages (Free mode)
            pro_mode: True = dùng toàn bộ lịch sử với smart memory

        Returns:
            List of message dictionaries
        """
        history = self.conversation_history

        if not history:
            return []

        # ── FREE: chỉ lấy N tin gần nhất ──────────────────────────
        if not pro_mode:
            max_msg = max_messages or self.max_context_messages
            recent = history[-max_msg:]
            return [{"role": msg.role.value, "content": msg.content}
                    for msg in recent]

        # ── PRO: gửi toàn bộ, tóm tắt phần cũ nếu cần ────────────
        RECENT_KEEP  = 40   # Luôn giữ nguyên 40 tin mới nhất
        SUMMARY_THRESHOLD = 60  # Nếu tổng > 60 tin → tóm tắt phần đầu

        if len(history) <= SUMMARY_THRESHOLD:
            # Còn ngắn, gửi hết
            return [{"role": msg.role.value, "content": msg.content}
                    for msg in history]

        # Phần cũ cần tóm tắt
        old_msgs  = history[:-RECENT_KEEP]
        new_msgs  = history[-RECENT_KEEP:]

        # Tạo bản tóm tắt từ các tin cũ
        summary_lines = []
        for msg in old_msgs:
            role_label = "Người dùng" if msg.role == MessageRole.USER else "AI"
            short = msg.content[:200].replace("\n", " ")
            if len(msg.content) > 200:
                short += "…"
            summary_lines.append(f"[{role_label}]: {short}")

        summary_text = (
            "=== TÓM TẮT LỊCH SỬ HỘI THOẠI TRƯỚC ===\n"
            + "\n".join(summary_lines)
            + "\n=== KẾT THÚC TÓM TẮT — CÁC TIN NHẮN GẦN ĐÂY TIẾP THEO ==="
        )

        # Đưa summary vào đầu dưới dạng tin nhắn system phụ
        result = [{"role": "system", "content": summary_text}]
        result += [{"role": msg.role.value, "content": msg.content}
                   for msg in new_msgs]
        return result
    
    def get_last_assistant_message(self) -> Optional[str]:
        """
        Get last assistant message
        
        Returns:
            Message content or None
        """
        for msg in reversed(self.conversation_history):
            if msg.role == MessageRole.ASSISTANT:
                return msg.content
        return None


# ==================== UI COMPONENTS ====================

class MessageFrame(CTkFrame):
    """Message bubble frame component"""
    
    def __init__(
        self,
        master,
        text: str = "",
        is_user: bool = False,
        show_review_button: bool = False,
        on_review=None,
        show_timestamp: bool = False,
        timestamp: str = "",
        on_edit=None,
        on_reload=None,
        **kwargs
    ):
        super().__init__(
            master,
            corner_radius=18,
            fg_color=(UITheme.SURFACE_SOFT if is_user else "transparent"),
            border_width=(1 if is_user else 0),
            border_color="#0a0d14" if is_user else "#0a0d14",
            **kwargs,
        )
        
        self.master_width = 800
        self.text = text
        self.is_user = is_user
        self._on_edit = on_edit
        self._on_reload = on_reload
        self._action_bar = None
        self._edit_frame = None
        
        def _icon_btn(parent, icon, command):
            btn = CTkButton(
                parent, text=icon,
                width=28, height=28,
                font=ctk.CTkFont("Segoe UI", 13),
                fg_color="transparent",
                hover_color=UITheme.SURFACE_ALT,
                text_color=UITheme.MUTED,
                corner_radius=6,
                command=command,
            )
            btn.pack(side="left", padx=2)
            return btn

        if is_user:
            # ── User message ──────────────────────────────
            # Entire layout is a vertical column inside self:
            #   [file chips (nếu có)]
            #   [bubble label (nếu có text)]
            #   [action_bar: copy | edit]   ← below, right-aligned
            
            # Tách file chips và text thường
            import re as _re_msg
            lines = text.split("\n")
            chip_lines = []
            text_lines = []
            for line in lines:
                # Nhận diện dòng file/ảnh chip: "📄 filename | ..." hoặc "🖼️ filename | ..."
                is_chip = (line.startswith("📄") or line.startswith("🖼️")) and "|" in line
                if is_chip:
                    chip_lines.append(line)
                else:
                    text_lines.append(line)
            
            pure_text = "\n".join(text_lines).strip()
            
            # Render file chips
            if chip_lines:
                chips_container = CTkFrame(self, fg_color="transparent")
                chips_container.pack(fill="x", padx=12, pady=(10, 4))
                for chip_text in chip_lines:
                    # Parse tên file và thông tin
                    parts = chip_text.split("|", 1)
                    file_part = parts[0].strip()
                    info_part = parts[1].strip() if len(parts) > 1 else ""
                    
                    # Icon và tên
                    if file_part.startswith("🖼️"):
                        icon = "🖼️"
                        fname = file_part.replace("🖼️", "").strip()
                    else:
                        icon = "📄"
                        fname = file_part.replace("📄", "").strip()
                    
                    # Xác định loại file để chọn màu
                    ext = fname.rsplit(".", 1)[-1].lower() if "." in fname else ""
                    code_exts = {"py", "js", "ts", "jsx", "tsx", "java", "cpp", "c", "cs", "go", "rs", "php", "rb", "swift", "kt"}
                    if ext in code_exts:
                        chip_bg = "#1e2d1e"
                        chip_border = "#2d5a2d"
                        icon_color = "#5dba5d"
                    elif ext in {"png", "jpg", "jpeg", "gif", "webp", "bmp", "svg"}:
                        chip_bg = "#1e1e2d"
                        chip_border = "#2d2d5a"
                        icon_color = "#5d5dba"
                    elif ext in {"pdf", "doc", "docx", "txt", "md"}:
                        chip_bg = "#2d1e1e"
                        chip_border = "#5a2d2d"
                        icon_color = "#ba5d5d"
                    else:
                        chip_bg = "#1e232d"
                        chip_border = "#2d3a4a"
                        icon_color = UITheme.MUTED
                    
                    chip = CTkFrame(
                        chips_container,
                        fg_color=chip_bg,
                        corner_radius=10,
                        border_width=1,
                        border_color=chip_border,
                    )
                    chip.pack(anchor="e", pady=(0, 4), ipady=2)
                    
                    inner = CTkFrame(chip, fg_color="transparent")
                    inner.pack(padx=10, pady=6)
                    
                    CTkLabel(
                        inner,
                        text=icon,
                        font=ctk.CTkFont("Segoe UI", 20),
                        text_color=icon_color,
                        width=28,
                    ).pack(side="left", padx=(0, 8))
                    
                    info_col = CTkFrame(inner, fg_color="transparent")
                    info_col.pack(side="left")
                    
                    CTkLabel(
                        info_col,
                        text=fname,
                        font=ctk.CTkFont("Segoe UI", 13, "bold"),
                        text_color=UITheme.TEXT,
                        anchor="w",
                    ).pack(anchor="w")
                    
                    if info_part:
                        CTkLabel(
                            info_col,
                            text=info_part,
                            font=ctk.CTkFont("Segoe UI", 10),
                            text_color=UITheme.MUTED,
                            anchor="w",
                        ).pack(anchor="w")
            
            # Render text thường (nếu có)
            if pure_text:
                self.label = CTkLabel(
                    self,
                    text=self.format_long_text(pure_text),
                    wraplength=540,
                    justify="left",
                    font=ctk.CTkFont("Segoe UI", 14),
                    text_color=UITheme.TEXT,
                    anchor="w",
                )
                self.label.pack(padx=16, pady=(8 if chip_lines else 12, 6), fill="x")
            else:
                # Tạo label ẩn để các method khác không bị lỗi khi truy cập self.label
                self.label = CTkLabel(self, text="", width=0, height=0)
                if not chip_lines:
                    self.label.pack(padx=16, pady=(12, 6), fill="x")  # Tăng padding cho thoải mái
            
            if show_timestamp and timestamp:
                CTkLabel(
                    self, text=timestamp,
                    font=ctk.CTkFont("Segoe UI", 9),
                    text_color=UITheme.MUTED, anchor="e",
                ).pack(fill="x", padx=16, pady=(0, 4))
            
            # Action bar inside bubble, below text, right-aligned
            self._action_bar = CTkFrame(self, fg_color="transparent")
            self._action_bar.pack(anchor="e", padx=8, pady=(0, 6))
            _icon_btn(self._action_bar, "📋", self._copy_text)
            if on_edit:
                _icon_btn(self._action_bar, "✏", lambda: self._toggle_edit_mode(on_edit))
            
            # Store refs for edit mode
            self._on_edit_cb = on_edit
            self._edit_container = None
        
        else:
            # ── Bot message ──────────────────────────────
            container = CTkFrame(self, fg_color="transparent")
            container.pack(fill="x", expand=True)

            content_frame = CTkFrame(container, fg_color="transparent")
            content_frame.pack(side="left", fill="both", expand=True)

            # Render text với full Markdown + clickable URLs
            self.label = self._make_bot_text_widget(content_frame, text)
            self.label.pack(padx=(0, 20), pady=(6, 8), anchor="w", fill="both", expand=True)
            
            if show_timestamp and timestamp:
                CTkLabel(
                    content_frame, text=timestamp,
                    font=ctk.CTkFont("Segoe UI", 9),
                    text_color=UITheme.MUTED, anchor="w",
                ).pack(fill="x", pady=(0, 4))
            
            if show_review_button and on_review:
                review_frame = CTkFrame(content_frame, fg_color="transparent")
                review_frame.pack(fill="x", pady=(0, 8))
                CTkButton(
                    review_frame, text="🔍 Xem xét & Sửa lỗi",
                    width=170, height=32,
                    font=ctk.CTkFont("Segoe UI", 10, "bold"),
                    fg_color=UITheme.WARNING, hover_color="#ff9a1f",
                    text_color="#171717", command=on_review,
                ).pack(side="left", padx=5)
            
            # Action bar BELOW text — copy + reload
            self._action_bar = CTkFrame(content_frame, fg_color="transparent")
            self._action_bar.pack(anchor="w", pady=(0, 4))
            _icon_btn(self._action_bar, "📋", self._copy_text)
            if on_reload:
                _icon_btn(self._action_bar, "🔄", on_reload)
    
    def hide_actions(self):
        """Hide action bar"""
        if self._action_bar and self._action_bar.winfo_exists():
            self._action_bar.pack_forget()
    
    def show_actions(self):
        """Show action bar"""
        if self._action_bar and self._action_bar.winfo_exists():
            if self.is_user:
                self._action_bar.pack(anchor="e", padx=8, pady=(0, 6))
            else:
                self._action_bar.pack(anchor="w", pady=(0, 4))

    def _toggle_edit_mode(self, on_edit_cb):
        """Show edit textbox below bubble, hide action bar"""
        # Hide action bar
        self._action_bar.pack_forget()
        
        # Build edit container inside self (below label)
        self._edit_container = CTkFrame(
            self,
            fg_color=UITheme.SURFACE_SOFT,
            corner_radius=10,
        )
        self._edit_container.pack(fill="x", padx=8, pady=(0, 8))
        
        edit_box = CTkTextbox(
            self._edit_container,
            height=70,
            font=ctk.CTkFont("Segoe UI", 13),
            fg_color="transparent",
            text_color=UITheme.TEXT,
            border_width=0,
            wrap="word",
        )
        edit_box.pack(fill="both", expand=True, padx=10, pady=(8, 4))
        edit_box.insert("1.0", self.text)
        edit_box.focus_set()
        
        btn_row = CTkFrame(self._edit_container, fg_color="transparent")
        btn_row.pack(fill="x", padx=10, pady=(0, 8))
        
        def _cancel():
            self._edit_container.destroy()
            self._edit_container = None
            # Re-show action bar
            self._action_bar.pack(anchor="e", padx=8, pady=(0, 6))
        
        def _send():
            new_text = edit_box.get("1.0", "end").strip()
            if not new_text:
                return
            self._edit_container.destroy()
            self._edit_container = None
            if on_edit_cb:
                on_edit_cb(new_text)
        
        # Gửi button (left of Hủy bỏ — matches Image 4 layout: Gửi | Hủy bỏ on right)
        CTkButton(
            btn_row, text=_t("BTN_CANCEL2"),
            width=80, height=32,
            font=ctk.CTkFont("Segoe UI", 11),
            fg_color=UITheme.SURFACE_ALT,
            hover_color=UITheme.BORDER,
            text_color=UITheme.TEXT,
            corner_radius=8,
            command=_cancel,
        ).pack(side="right", padx=(4, 0))
        
        CTkButton(
            btn_row, text=_t("BTN_SEND"),
            width=70, height=32,
            font=ctk.CTkFont("Segoe UI", 11, "bold"),
            fg_color=UITheme.ACCENT,
            hover_color=UITheme.ACCENT_HOVER,
            text_color="white",
            corner_radius=8,
            command=_send,
        ).pack(side="right")
        
        edit_box.bind("<Escape>", lambda e: _cancel())

    def _attach_user_action_bar(self, wrapper):
        """Legacy stub — action bar is now inside the bubble itself"""
        pass

    def _copy_text(self):
        """Copy message text to clipboard"""
        try:
            self.clipboard_clear()
            self.clipboard_append(self.text)
            self.update()
        except Exception as e:
            pass
    
    def _make_bot_text_widget(self, parent, text: str):
        """Tạo tk.Text widget cho bot message — render Markdown đầy đủ + click URL."""
        import re as _re

        # Lấy bg color từ parent
        try:
            bg_color = parent.cget("fg_color")
            if isinstance(bg_color, (list, tuple)):
                bg_color = bg_color[0]
            if bg_color in ("transparent", ""):
                bg_color = UITheme.BG
        except Exception:
            bg_color = UITheme.BG

        txt = tk.Text(
            parent,
            font=("Segoe UI", 14),
            foreground=UITheme.TEXT,
            background=bg_color,
            selectbackground=UITheme.SURFACE_ALT,
            selectforeground=UITheme.TEXT,
            relief="flat",
            bd=0,
            highlightthickness=0,
            cursor="arrow",
            wrap="word",
            width=60,
            height=1,
            state="normal",
            padx=0,
            pady=2,
            spacing3=4,
        )

        # ── Tags ──
        txt.tag_config("bold",    font=("Segoe UI", 14, "bold"))
        txt.tag_config("italic",  font=("Segoe UI", 14, "italic"))
        txt.tag_config("bold_italic", font=("Segoe UI", 14, "bold italic"))
        txt.tag_config("h1",      font=("Segoe UI", 18, "bold"), spacing1=6, spacing3=4)
        txt.tag_config("h2",      font=("Segoe UI", 16, "bold"), spacing1=4, spacing3=2)
        txt.tag_config("h3",      font=("Segoe UI", 15, "bold"), spacing1=2, spacing3=2)
        txt.tag_config("code_inline",
            font=("Consolas", 12),
            background=UITheme.CODE_BG,
            foreground=UITheme.CODE_TEXT,
        )
        txt.tag_config("link",    foreground="#4ea1f3", underline=True)
        txt.tag_config("bullet",  lmargin1=12, lmargin2=24)
        txt.tag_config("numlist", lmargin1=12, lmargin2=28)
        txt.tag_config("blockquote",
            lmargin1=16, lmargin2=16,
            foreground=UITheme.MUTED,
        )
        txt.tag_config("hr",      foreground=UITheme.BORDER)

        link_idx = [0]

        def _insert_link(label, url, extra_tags=()):
            tag = f"lnk_{link_idx[0]}"
            link_idx[0] += 1
            txt.insert("end", label, ("link", tag) + tuple(extra_tags))
            txt.tag_config(tag, foreground="#4ea1f3", underline=True)
            txt.tag_bind(tag, "<Enter>",
                lambda e, t=tag: (txt.tag_config(t, foreground="#80bdff"), txt.configure(cursor="hand2")))
            txt.tag_bind(tag, "<Leave>",
                lambda e, t=tag: (txt.tag_config(t, foreground="#4ea1f3"), txt.configure(cursor="arrow")))
            txt.tag_bind(tag, "<Button-1>",
                lambda e, u=url: webbrowser.open(u))

        # ── Inline parser: xử lý 1 đoạn text (không chứa newline) với tags bổ sung ──
        _INLINE = _re.compile(
            r'\*\*\*(.+?)\*\*\*'      # ***bold italic***
            r'|___(.+?)___'            # ___bold italic___
            r'|\*\*(.+?)\*\*'          # **bold**
            r'|__(.+?)__'              # __bold__
            r'|\*(.+?)\*'              # *italic*
            r'|_(.+?)_'               # _italic_
            r'|`(.+?)`'               # `code`
            r'|\[([^\]]+)\]\((https?://[^\s\)]+)\)'  # [label](url)
            r'|(https?://[^\s\)\]\>\"\']+)'           # plain url
        )

        def _render_inline(segment: str, base_tags: tuple = ()):
            pos = 0
            for m in _INLINE.finditer(segment):
                if m.start() > pos:
                    txt.insert("end", segment[pos:m.start()], base_tags)
                if m.group(1) or m.group(2):  # ***bold italic*** or ___bold italic___
                    inner = m.group(1) or m.group(2)
                    txt.insert("end", inner, base_tags + ("bold_italic",))
                elif m.group(3) or m.group(4):  # **bold** or __bold__
                    inner = m.group(3) or m.group(4)
                    txt.insert("end", inner, base_tags + ("bold",))
                elif m.group(5) or m.group(6):  # *italic* or _italic_
                    inner = m.group(5) or m.group(6)
                    txt.insert("end", inner, base_tags + ("italic",))
                elif m.group(7):  # `code`
                    txt.insert("end", m.group(7), base_tags + ("code_inline",))
                elif m.group(8):  # [label](url)
                    _insert_link(m.group(8), m.group(9), extra_tags=base_tags)
                elif m.group(10):  # plain url
                    url = m.group(10).rstrip(".,;:!?)")
                    _insert_link(url, url, extra_tags=base_tags)
                pos = m.end()
            if pos < len(segment):
                txt.insert("end", segment[pos:], base_tags)

        # ── Line-level parser ──
        _MD_LINK_ONLY = _re.compile(r'^\[([^\]]+)\]\((https?://[^\s\)]+)\)$')

        lines = text.split("\n")
        i = 0
        first_line = True

        while i < len(lines):
            line = lines[i]

            # Newline separator giữa các dòng
            if not first_line:
                txt.insert("end", "\n")
            first_line = False

            stripped = line.strip()

            # HR: --- hoặc *** hoặc ___
            if _re.match(r'^[-*_]{3,}$', stripped):
                txt.insert("end", "─" * 60, ("hr",))
                i += 1
                continue

            # Blockquote: > text
            if stripped.startswith("> "):
                _render_inline(stripped[2:], ("blockquote",))
                i += 1
                continue

            # Headings: # ## ###
            h_m = _re.match(r'^(#{1,3})\s+(.*)', stripped)
            if h_m:
                level = len(h_m.group(1))
                tag = f"h{level}"
                _render_inline(h_m.group(2), (tag,))
                i += 1
                continue

            # Bullet list: - / * / + 
            bul_m = _re.match(r'^[-*+]\s+(.*)', stripped)
            if bul_m:
                txt.insert("end", "  • ", ("bullet",))
                _render_inline(bul_m.group(1), ("bullet",))
                i += 1
                continue

            # Numbered list: 1. / 2. etc
            num_m = _re.match(r'^(\d+)\.\s+(.*)', stripped)
            if num_m:
                txt.insert("end", f"  {num_m.group(1)}. ", ("numlist",))
                _render_inline(num_m.group(2), ("numlist",))
                i += 1
                continue

            # Empty line → extra spacing (chèn \n đã có ở đầu loop)
            if stripped == "":
                # thêm 1 dòng trống nhỏ
                i += 1
                continue

            # Dòng thường
            _render_inline(stripped)
            i += 1

        txt.configure(state="disabled")

        # Auto-resize height dựa trên số dòng HIỂN THỊ thực tế (có tính word-wrap)
        def _auto_resize(event=None):
            try:
                txt.update_idletasks()
                # displaylines = số dòng thực sau word-wrap (không phải số \n)
                result = txt.count("1.0", "end", "displaylines")
                if result:
                    n = result[0]
                    txt.configure(height=max(1, n))
            except Exception:
                pass

        txt.bind("<Configure>", _auto_resize, add=True)
        txt.after(80, _auto_resize)   # sau khi pack xong mới đo
        txt.after(400, _auto_resize)  # đo lại lần 2 đảm bảo đúng sau render đầy đủ
        return txt

    def format_long_text(self, text: str, max_word_length: int = 60) -> str:
        """
        Format text with long word wrapping and list formatting
        
        Args:
            text: Input text
            max_word_length: Maximum word length before wrapping
            
        Returns:
            Formatted text
        """
        if not text:
            return text
        
        # Xử lý từng dòng
        lines = text.split('\n')
        formatted_lines = []
        
        for line in lines:
            line = line.strip()
            
            # Nếu dòng bắt đầu bằng dấu - (list item)
            if line.startswith('- '):
                # Thay - bằng bullet point •
                line = '• ' + line[2:]
            elif line.startswith('-'):
                # Trường hợp không có space sau -
                line = '• ' + line[1:].strip()
            
            # Xử lý từ quá dài
            words = line.split()
            formatted_words = []
            
            for word in words:
                if len(word) > max_word_length:
                    chunks = [
                        word[i : i + max_word_length]
                        for i in range(0, len(word), max_word_length)
                    ]
                    formatted_words.extend(chunks)
                else:
                    formatted_words.append(word)
            
            formatted_lines.append(" ".join(formatted_words))
        
        return "\n".join(formatted_lines)
    
    def update_text(self, text: str):
        """Update message text"""
        self.text = text
        if isinstance(self.label, tk.Text):
            # tk.Text widget — rebuild với markdown parser (raw text, không format)
            new_widget = self._make_bot_text_widget(self.label.master, text)
            info = self.label.pack_info()
            self.label.destroy()
            self.label = new_widget
            self.label.pack(**info)
        else:
            self.label.configure(text=self.format_long_text(text))


class CodeBlock(CTkFrame):
    """Code block component with syntax highlighting"""
    
    def __init__(
        self,
        master,
        code: str = "",
        language: str = "python",
        **kwargs
    ):
        """
        Initialize code block
        
        Args:
            master: Parent widget
            code: Code content
            language: Programming language
        """
        super().__init__(
            master,
            corner_radius=12,
            fg_color="#0f121a",
            border_width=1,
            border_color=UITheme.BORDER,
            **kwargs,
        )
        
        self.code = code
        self.language = language
        
        # Header
        header_frame = CTkFrame(self, fg_color="transparent")
        header_frame.pack(fill="x", padx=12, pady=(10, 0))
        
        CTkLabel(
            header_frame,
            text=language.upper(),
            font=ctk.CTkFont("Consolas", 9, "bold"),
            text_color=UITheme.MUTED,
        ).pack(side="left")
        
        # Copy button
        self.copy_btn = CTkButton(
            header_frame,
            text="📋 Copy",
            width=80,
            height=28,
            font=ctk.CTkFont("Segoe UI", 9, "bold"),
            fg_color=UITheme.SURFACE_ALT,
            hover_color=UITheme.SURFACE_SOFT,
            command=self.copy_to_clipboard,
        )
        self.copy_btn.pack(side="right")
        
        # Code display
        code_height = min(len(code.splitlines()) * 20 + 20, 600)
        self.code_textbox = CTkTextbox(
            self,
            font=("Consolas", 12),
            fg_color="#0f121a",
            text_color="#d4d4d4",
            wrap="none",
            height=code_height,
        )
        self.code_textbox.pack(fill="both", expand=True, padx=12, pady=(6, 12))
        self.code_textbox.insert("1.0", code.strip())
        self.code_textbox.configure(state="disabled")
    
    def copy_to_clipboard(self):
        """Copy code to clipboard"""
        root = self.master.winfo_toplevel()
        root.clipboard_clear()
        root.clipboard_append(self.code.strip())
        root.update()
        
        # Visual feedback
        original_text = self.copy_btn.cget("text")
        self.copy_btn.configure(text="✅ Copied!", fg_color=UITheme.SUCCESS)
        self.after(
            1500,
            lambda: self.copy_btn.configure(
                text=original_text, 
                fg_color=UITheme.SURFACE_ALT
            ),
        )


# ==================== LATEX RENDERING ====================

def _latex_clean_for_mathtext(expr: str) -> str:
    """
    Chuyển đổi LaTeX thô thành chuỗi mathtext matplotlib hợp lệ.
    matplotlib mathtext chỉ hiểu $...$ — không hiểu \\[...\\] hay \\(...\\).
    """
    s = expr.strip()

    # Bỏ \\[ ... \\] → lấy nội dung bên trong
    if s.startswith("\\[") and s.endswith("\\]"):
        s = s[2:-2].strip()
    # Bỏ \\( ... \\) → lấy nội dung bên trong
    elif s.startswith("\\(") and s.endswith("\\)"):
        s = s[2:-2].strip()
    # Bỏ $$ ... $$
    elif s.startswith("$$") and s.endswith("$$"):
        s = s[2:-2].strip()
    # Bỏ $ ... $
    elif s.startswith("$") and s.endswith("$") and len(s) >= 2:
        s = s[1:-1].strip()

    # Bọc lại trong $...$  cho matplotlib mathtext
    return f"${s}$"


def render_latex_to_image(latex_expr: str, fontsize: int = 15, dpi: int = 150) -> "Optional[Image.Image]":
    """
    Render một biểu thức LaTeX thành PIL Image bằng matplotlib mathtext.
    Không cần cài LaTeX ngoài — dùng built-in mathtext engine.
    Trả về PIL Image hoặc None nếu lỗi.
    """
    if not MATPLOTLIB_AVAILABLE or not PIL_AVAILABLE:
        return None

    expr = _latex_clean_for_mathtext(latex_expr)

    try:
        # Dùng bbox_inches='tight' + fig.text để auto-size
        _bg_col = UITheme.CODE_BG
        _txt_col = UITheme.TEXT
        fig = plt.figure(facecolor=_bg_col)

        text_obj = fig.text(
            0.5, 0.5, expr,
            fontsize=fontsize,
            color=_txt_col,
            usetex=False,           # mathtext built-in, không cần LaTeX system
            ha="center",
            va="center",
            fontfamily="DejaVu Sans",
        )

        # Render một lần để đo kích thước thực tế
        fig.canvas.draw()
        try:
            renderer = fig.canvas.get_renderer()
        except AttributeError:
            # Fallback cho một số backend
            from matplotlib.backends.backend_agg import FigureCanvasAgg
            canvas = FigureCanvasAgg(fig)
            canvas.draw()
            renderer = canvas.get_renderer()

        bbox = text_obj.get_window_extent(renderer=renderer)

        # Tính lại figure size từ bbox thực tế
        pad_px = 24
        w_px = max(bbox.width + pad_px * 2, 80)
        h_px = max(bbox.height + pad_px * 2, 40)
        fig.set_size_inches(w_px / dpi, h_px / dpi)

        # Re-center text_obj trong figure mới
        text_obj.set_position((0.5, 0.5))

        buf = BytesIO()
        fig.savefig(
            buf, format="png", dpi=dpi,
            bbox_inches="tight",
            facecolor=_bg_col,
            edgecolor="none",
            pad_inches=0.15,
        )
        plt.close(fig)

        buf.seek(0)
        img = Image.open(buf).convert("RGBA")
        return img

    except Exception as e:
        pass
        try:
            plt.close("all")
        except Exception:
            pass
        return None


def detect_latex_segments(text: str) -> list:
    """
    Phân tích text và trả về list các segment:
    [("text", "..."), ("latex_block", "..."), ("latex_inline", "..."), ...]

    Hỗ trợ:
    - Block  : $$...$$  và  \\[...\\]
    - Inline : $...$    và  \\(...\\)
    """
    segments = []

    # Thứ tự ưu tiên: block trước inline để tránh nhầm $$ bị tách thành hai $
    pattern = re.compile(
        r'(\$\$[\s\S]+?\$\$'          # $$...$$  block
        r'|\\\[[\s\S]+?\\\]'           # \[...\]  block
        r'|\$(?!\$)[^$\n]+?\$'         # $...$    inline (không phải $$)
        r'|\\\([^\)]+?\\\))',           # \(...\)  inline
        re.DOTALL
    )

    last = 0
    for m in pattern.finditer(text):
        if m.start() > last:
            plain = text[last:m.start()]
            if plain:
                segments.append(("text", plain))
        raw = m.group(0)
        if raw.startswith("$$") or raw.startswith("\\["):
            segments.append(("latex_block", raw))
        else:
            segments.append(("latex_inline", raw))
        last = m.end()

    if last < len(text):
        trailing = text[last:]
        if trailing:
            segments.append(("text", trailing))

    return segments


def has_latex(text: str) -> bool:
    """Kiểm tra nhanh xem text có chứa ký hiệu LaTeX không."""
    return bool(re.search(r'\$|\\\[|\\\(', text))



class LaTeXBlock(CTkFrame):
    """
    Widget hiển thị một biểu thức LaTeX được render thành ảnh bằng matplotlib.
    Có nút copy biểu thức gốc.
    """

    def __init__(
        self,
        master,
        latex_expr: str = "",
        is_block: bool = True,
        **kwargs,
    ):
        """
        Args:
            master:      Widget cha.
            latex_expr:  Chuỗi LaTeX (bao gồm dấu $/$$ hoặc không).
            is_block:    True = hiển thị dạng block (có viền, nền đậm),
                         False = inline (nhỏ gọn).
        """
        bg = UITheme.SURFACE if is_block else "transparent"
        border = 1 if is_block else 0
        super().__init__(
            master,
            corner_radius=10,
            fg_color=bg,
            border_width=border,
            border_color=UITheme.BORDER,
            **kwargs,
        )

        self.latex_expr = latex_expr
        self.is_block = is_block
        self._photo = None  # giữ reference để không bị GC

        self._build_ui()

    # ------------------------------------------------------------------
    def _build_ui(self):
        if self.is_block:
            # Header bar
            header = CTkFrame(self, fg_color="transparent")
            header.pack(fill="x", padx=10, pady=(8, 2))

            CTkLabel(
                header,
                text="∑ LaTeX",
                font=ctk.CTkFont("Segoe UI", 9, "bold"),
                text_color=UITheme.ACCENT,
            ).pack(side="left")

            CTkButton(
                header,
                text="📋 Copy",
                width=76,
                height=26,
                font=ctk.CTkFont("Segoe UI", 9, "bold"),
                fg_color=UITheme.SURFACE_ALT,
                hover_color=UITheme.SURFACE_SOFT,
                command=self._copy_latex,
            ).pack(side="right")

        # Ảnh render
        self._image_label = CTkLabel(self, text="", image=None)
        self._image_label.pack(
            padx=12 if self.is_block else 4,
            pady=(4, 10) if self.is_block else 2,
        )

        # Render trong thread riêng để không block UI
        threading.Thread(target=self._render_async, daemon=True).start()

    # ------------------------------------------------------------------
    def _render_async(self):
        """Render LaTeX trong background thread rồi cập nhật UI."""
        fontsize = 15 if self.is_block else 13
        img = render_latex_to_image(self.latex_expr, fontsize=fontsize, dpi=150)

        if img is None:
            # Fallback: hiển thị text gốc khi không render được
            self.after(0, self._show_fallback)
            return

        # Chuyển PIL Image → CTkImage — size phải là tuple int
        try:
            w, h = img.size
            ctk_img = ctk.CTkImage(
                light_image=img,
                dark_image=img,
                size=(int(w), int(h)),
            )
            self._photo = ctk_img
            def _apply():
                try:
                    if self._image_label.winfo_exists():
                        self._image_label.configure(image=ctk_img, text="")
                except Exception:
                    pass
            self.after(0, _apply)
        except Exception as e:
            pass
            self.after(0, self._show_fallback)

    # ------------------------------------------------------------------
    def _show_fallback(self):
        """Khi matplotlib không khả dụng hoặc render lỗi — hiển thị text thuần."""
        try:
            if self._image_label.winfo_exists():
                cleaned = _latex_clean_for_mathtext(self.latex_expr)
                self._image_label.configure(
                    text=cleaned,
                    font=ctk.CTkFont("Consolas", 12),
                    text_color=UITheme.ACCENT_LIGHT,
                    wraplength=560,
                )
        except Exception:
            pass

    # ------------------------------------------------------------------
    def _copy_latex(self):
        """Copy biểu thức LaTeX gốc vào clipboard."""
        try:
            root = self.winfo_toplevel()
            root.clipboard_clear()
            root.clipboard_append(self.latex_expr)
            root.update()
        except Exception:
            pass



# ==================== CIRCULAR SPINNER ====================
class SpinnerWidget(tk.Canvas):
    """Circular spinner voi gradient tail - xoay thuan CW.
    bg phai truyen dung mau nen card (tk.Canvas khong transparent tren Windows).
    """
    def __init__(self, parent, size=64, color="#4a90ff",
                 thickness=5, speed=4, bg="#0e1928", **kwargs):
        super().__init__(
            parent, width=size, height=size,
            bg=bg, highlightthickness=0, bd=0,
        )
        self._size, self._color, self._bg = size, color, bg
        self._thickness, self._speed = thickness, speed
        self._angle   = 90
        self._running = False
        self._job     = None
        self._segments = 12
        self._seg_deg  = 22
        self._arc_ids  = []
        self.after_idle(self._first_draw)

    def _hex_to_rgb(self, h):
        h = h.lstrip("#")
        return int(h[0:2],16), int(h[2:4],16), int(h[4:6],16)

    def _rgb_to_hex(self, r, g, b):
        return f"#{int(r):02x}{int(g):02x}{int(b):02x}"

    def _first_draw(self):
        self.update_idletasks()
        self._redraw()

    def _redraw(self):
        s, t = self._size, self._thickness
        pad  = t + 3
        self.delete("all")
        self.create_oval(pad, pad, s-pad, s-pad, outline="#1e3050", width=t)
        r0,g0,b0 = self._hex_to_rgb(self._bg)
        r1,g1,b1 = self._hex_to_rgb(self._color)
        n, deg   = self._segments, self._seg_deg
        self._arc_ids = []
        for i in range(n):
            frac = i / (n-1)
            col  = self._rgb_to_hex(r0+(r1-r0)*frac, g0+(g1-g0)*frac, b0+(b1-b0)*frac)
            seg_start = (self._angle - i * deg) % 360
            self._arc_ids.append(self.create_arc(
                pad, pad, s-pad, s-pad,
                start=seg_start, extent=deg+1,
                outline=col, width=t, style="arc",
            ))

    def _tick(self):
        if not self._running:
            return
        self._angle = (self._angle + self._speed) % 360
        if not self._arc_ids:
            self._redraw()
        else:
            n, deg = self._segments, self._seg_deg
            for i, aid in enumerate(self._arc_ids):
                try:
                    self.itemconfigure(aid, start=(self._angle - i*deg) % 360)
                except Exception:
                    self._redraw(); break
        self._job = self.after(16, self._tick)

    def start(self):
        if self._running: return
        self._running = True
        if not self._arc_ids: self._redraw()
        self._tick()

    def stop(self):
        self._running = False
        if self._job:
            try: self.after_cancel(self._job)
            except Exception: pass
            self._job = None



class LoadingScreen(CTkFrame):
    """Loading screen thích nghi theo theme (dark / light / hacker).
    Nhúng trực tiếp vào cửa sổ chính, không dùng Toplevel.
    """

    # ── Màu nền spinner theo từng theme ──────────────────────
    _SPINNER_BG = {
        "dark":   "#0c1019",
        "light":  "#ffffff",
        "hacker": "#030f03",
    }
    # ── Các dots loading ─────────────────────────────────────
    _DOT_DELAY = 420   # ms mỗi bước

    def __init__(self, parent):
        super().__init__(parent, fg_color=UITheme.BG, corner_radius=0)
        self.pack(fill="both", expand=True)
        self._dot_state   = 0
        self._dot_job     = None
        self._pulse_job   = None
        self._pulse_state = 0
        self._build_ui()

    def _build_ui(self):
        mode = UITheme._current_mode

        # ── Chọn màu sắc theo theme ───────────────────────────
        if mode == "light":
            bg_main   = "#f4f6fb"
            bg_card   = "#ffffff"
            border_c  = UITheme.ACCENT
            bar_track = "#dde3ef"
            dot_color = UITheme.MUTED
        elif mode == "hacker":
            bg_main   = "#000000"
            bg_card   = "#030f03"
            border_c  = UITheme.ACCENT   # green
            bar_track = "#0a1e0a"
            dot_color = UITheme.MUTED
        else:  # dark (default)
            bg_main   = "#06080f"
            bg_card   = "#0c1019"
            border_c  = UITheme.ACCENT
            bar_track = "#1c2b40"
            dot_color = UITheme.MUTED

        self.configure(fg_color=bg_main)

        # ── Outer frame căn giữa ──────────────────────────────
        outer = CTkFrame(self, fg_color="transparent")
        outer.place(relx=0.5, rely=0.5, anchor="center")

        # ── Card ─────────────────────────────────────────────
        card = CTkFrame(
            outer,
            fg_color=bg_card,
            corner_radius=28,
            border_width=1,
            border_color=border_c,
            width=340,
        )
        card.pack()
        card.pack_propagate(False)

        inner = CTkFrame(card, fg_color="transparent")
        inner.pack(padx=40, pady=(44, 36))

        # ── Logo circle ───────────────────────────────────────
        logo_ring = CTkFrame(
            inner,
            width=96, height=96,
            fg_color=UITheme.ACCENT_SUBTLE if mode != "light" else "#dbe8ff",
            corner_radius=48,
            border_width=2,
            border_color=border_c,
        )
        logo_ring.pack(pady=(0, 20))
        logo_ring.pack_propagate(False)

        CTkLabel(
            logo_ring,
            text="G",
            font=ctk.CTkFont("Segoe UI", 44, "bold"),
            text_color=UITheme.ACCENT,
        ).place(relx=0.5, rely=0.5, anchor="center")

        # Pulse animation trên viền logo
        self._logo_ring = logo_ring
        self._pulse_colors = self._make_pulse_colors(border_c, bg_card, mode)
        self._start_pulse()

        # ── App name ─────────────────────────────────────────
        CTkLabel(
            inner,
            text=APP_NAME,
            font=ctk.CTkFont("Segoe UI", 22, "bold"),
            text_color=UITheme.TEXT,
        ).pack(pady=(0, 4))

        CTkLabel(
            inner,
            text=f"v{CURRENT_VERSION}",
            font=ctk.CTkFont("Segoe UI", 10),
            text_color=UITheme.MUTED,
        ).pack(pady=(0, 24))

        # ── Spinner ───────────────────────────────────────────
        spinner_bg = self._SPINNER_BG.get(mode, "#0c1019")
        self.spinner = SpinnerWidget(
            inner,
            size=56,
            color=UITheme.ACCENT,
            thickness=5,
            speed=5,
            bg=spinner_bg,
        )
        self.spinner.pack(pady=(0, 18))
        self.spinner.start()

        # ── Status label với animated dots ───────────────────
        self.status_label = CTkLabel(
            inner,
            text=_t("LOGIN_CHECKING"),
            font=ctk.CTkFont("Segoe UI", 11),
            text_color=UITheme.ACCENT,
        )
        self.status_label.pack(pady=(0, 8))
        self._status_base = _t("LOGIN_CHECKING")

        # ── Shimmer bar ───────────────────────────────────────
        bar_outer = CTkFrame(
            inner,
            fg_color=bar_track,
            corner_radius=4,
            height=4,
            width=200,
        )
        bar_outer.pack(pady=(4, 0))
        bar_outer.pack_propagate(False)

        self._shimmer_bar = CTkFrame(
            bar_outer,
            fg_color=UITheme.ACCENT,
            corner_radius=4,
            height=4,
            width=0,
        )
        self._shimmer_bar.place(x=0, rely=0, relheight=1)
        self._bar_width  = 200
        self._bar_pos    = 0
        self._bar_dir    = 1
        self._start_shimmer()

        # ── Copyright ─────────────────────────────────────────
        CTkLabel(
            inner,
            text=f"by {DEVELOPER}",
            font=ctk.CTkFont("Segoe UI", 9),
            text_color=dot_color,
        ).pack(pady=(16, 0))

        self._start_dots()

    # ── Pulse logo border ────────────────────────────────────
    def _make_pulse_colors(self, accent, base, mode):
        """Tạo danh sách màu xen kẽ accent ↔ dim cho pulse."""
        dim = UITheme.ACCENT_SUBTLE if mode != "light" else "#b8d0f8"
        return [accent, dim, accent, dim, accent]

    def _start_pulse(self):
        self._pulse_state = 0
        self._do_pulse()

    def _do_pulse(self):
        try:
            if not self.winfo_exists():
                return
            colors = self._pulse_colors
            c = colors[self._pulse_state % len(colors)]
            self._logo_ring.configure(border_color=c)
            self._pulse_state += 1
            self._pulse_job = self.after(600, self._do_pulse)
        except Exception:
            pass

    # ── Animated dots: "đang kiểm tra" → "đang kiểm tra." → ".." → "..." ──
    def _start_dots(self):
        self._dot_state = 0
        self._do_dots()

    def _do_dots(self):
        try:
            if not self.winfo_exists():
                return
            dots = ["", ".", "..", "..."]
            self.status_label.configure(
                text=self._status_base + dots[self._dot_state % 4]
            )
            self._dot_state += 1
            self._dot_job = self.after(self._DOT_DELAY, self._do_dots)
        except Exception:
            pass

    # ── Shimmer bar (ping-pong) ───────────────────────────────
    def _start_shimmer(self):
        self._do_shimmer()

    def _do_shimmer(self):
        try:
            if not self.winfo_exists():
                return
            BAR_W = 60   # chiều dài thanh con
            self._bar_pos += self._bar_dir * 6
            if self._bar_pos + BAR_W >= self._bar_width:
                self._bar_dir = -1
            elif self._bar_pos <= 0:
                self._bar_dir = 1
                self._bar_pos = 0
            self._shimmer_bar.place(x=max(0, self._bar_pos), rely=0, relheight=1, width=BAR_W)
            self.after(16, self._do_shimmer)
        except Exception:
            pass

    # ── Public API ────────────────────────────────────────────
    def update_status(self, text: str):
        """Cập nhật text trạng thái (dots sẽ tự append)."""
        self._status_base = text
        try:
            self.status_label.configure(text=text)
        except Exception:
            pass

    def close(self):
        """Dừng animation và đóng loading screen."""
        # Hủy tất cả jobs
        for job_attr in ("_dot_job", "_pulse_job"):
            job = getattr(self, job_attr, None)
            if job:
                try: self.after_cancel(job)
                except Exception: pass
        try:
            self.spinner.stop()
        except Exception:
            pass
        self.pack_forget()
        self.destroy()


# ==================== LOGIN SCREEN (embedded frame) ====================
class LoginWindow(ctk.CTkToplevel):
    """Login screen - CTkToplevel của cửa sổ chính, không tạo thêm root window"""

    def __init__(self, parent, auth_manager: AuthManager, on_success):
        super().__init__(parent)

        self.auth_manager = auth_manager
        self.on_success = on_success
        self._parent = parent

        # Cấu hình cửa sổ login
        self.title(APP_NAME)
        self.geometry("1100x680")
        self.minsize(900, 600)
        self.configure(fg_color=UITheme.BG)
        self.resizable(True, True)
        self.overrideredirect(False)

        # Căn giữa màn hình
        self.update_idletasks()
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        self.geometry(f"1100x680+{(sw-1100)//2}+{(sh-680)//2}")

        # Khi đóng login → thoát app
        self.protocol("WM_DELETE_WINDOW", self._on_close)

        self.create_ui()
        self.focus_force()
    
    def create_ui(self):
        """Create login UI - glassmorphism C+ style with animated overlay"""
        
        # ── BACKGROUND CANVAS with grid overlay ──
        # Use a tk.Frame as root container for proper layout
        root_frame = tk.Frame(self, bg="#060a12")
        root_frame.pack(fill="both", expand=True)
        
        bg_canvas = tk.Canvas(root_frame, bg="#060a12", highlightthickness=0)
        bg_canvas.place(relx=0, rely=0, relwidth=1, relheight=1)
        self._canvas_ref = bg_canvas
        bg_canvas.after(50, lambda: self._draw_grid_overlay(bg_canvas))
        
        self._particles = []
        bg_canvas.after(80, lambda: self._init_particles(bg_canvas))
        bg_canvas.after(120, lambda: self._animate_particles(bg_canvas))
        
        # ──── LEFT PANEL  ────────────────────────────────────────────────────
        left_panel = CTkFrame(root_frame, fg_color="#0b1120", width=420, corner_radius=0)
        left_panel.pack(side="left", fill="y")
        left_panel.pack_propagate(False)
        # Edge gradient strip
        edge_canvas = tk.Canvas(left_panel, width=2, bg="#060a12", highlightthickness=0)
        edge_canvas.place(relx=1.0, rely=0, relheight=1, x=-2)
        edge_canvas.after(150, lambda: self._draw_edge_gradient(edge_canvas))
        
        # Brand container — centered
        brand_container = CTkFrame(left_panel, fg_color="transparent")
        brand_container.place(relx=0.5, rely=0.44, anchor="center")
        
        # Logo — double ring
        logo_outer = CTkFrame(
            brand_container, width=160, height=160,
            fg_color="#0d1625", corner_radius=80,
            border_width=2, border_color=UITheme.BORDER_BRIGHT,
        )
        logo_outer.pack(pady=(0, 6))
        logo_outer.pack_propagate(False)
        
        logo_inner = CTkFrame(
            logo_outer, width=128, height=128,
            fg_color=UITheme.ACCENT, corner_radius=64,
        )
        logo_inner.place(relx=0.5, rely=0.5, anchor="center")
        logo_inner.pack_propagate(False)
        
        CTkLabel(logo_inner, text="G",
                 font=ctk.CTkFont("Segoe UI", 68, "bold"),
                 text_color="white").place(relx=0.5, rely=0.5, anchor="center")
        
        self._pulse_logo_frame = logo_outer
        self._logo_pulse_state = 0
        self.after(200, self._do_logo_pulse)
        
        # App name
        CTkLabel(brand_container, text=APP_NAME,
                 font=ctk.CTkFont("Segoe UI", 26, "bold"),
                 text_color=UITheme.TEXT).pack(pady=(18, 4))
        
        # Tagline
        tagline_row = CTkFrame(brand_container, fg_color="transparent")
        tagline_row.pack(pady=(0, 24))
        CTkLabel(tagline_row, text="●", font=ctk.CTkFont("Segoe UI", 8),
                 text_color=UITheme.CYAN, width=14).pack(side="left", padx=(0,6))
        self._login_tagline_lbl = CTkLabel(tagline_row, text=_t("APP_TAGLINE"),
                 font=ctk.CTkFont("Segoe UI", 12),
                 text_color=UITheme.MUTED)
        self._login_tagline_lbl.pack(side="left")
        CTkLabel(tagline_row, text="●", font=ctk.CTkFont("Segoe UI", 8),
                 text_color=UITheme.CYAN, width=14).pack(side="left", padx=(6,0))
        
        # Divider
        CTkFrame(brand_container, height=1, width=200, fg_color=UITheme.BORDER).pack(pady=(0, 18))
        
        # Features
        features = [
            ("✦", UITheme.ACCENT,   "Trả lời thông minh, chính xác"),
            ("✦", UITheme.VIOLET,   "Hỗ trợ code & phân tích file"),
            ("✦", UITheme.CYAN,     "Nhớ lịch sử hội thoại"),
            ("✦", UITheme.SUCCESS,  "Cập nhật liên tục"),
        ]
        for icon, color, text in features:
            fr = CTkFrame(brand_container, fg_color="transparent")
            fr.pack(anchor="w", pady=3, padx=12)
            CTkLabel(fr, text=icon, font=ctk.CTkFont("Segoe UI", 10),
                     text_color=color, width=18).pack(side="left", padx=(0,8))
            CTkLabel(fr, text=text, font=ctk.CTkFont("Segoe UI", 11),
                     text_color=UITheme.MUTED, anchor="w").pack(side="left")
        
        # Credits
        CTkLabel(left_panel, text=f"© 2025 GromGPT Enhanced  •  by {DEVELOPER}",
                 font=ctk.CTkFont("Segoe UI", 9),
                 text_color=UITheme.BORDER_BRIGHT).place(relx=0.5, rely=0.96, anchor="center")
        
        ver_badge = CTkFrame(left_panel, fg_color=UITheme.SURFACE_SOFT, corner_radius=10)
        ver_badge.place(relx=0.5, rely=0.91, anchor="center")
        CTkLabel(ver_badge, text=f"  v{CURRENT_VERSION}  ",
                 font=ctk.CTkFont("Segoe UI", 9),
                 text_color=UITheme.ACCENT_LIGHT).pack(padx=4, pady=2)
        
        # ──── RIGHT PANEL — Glass card form ─────────────────────────────────
        right_panel = tk.Frame(root_frame, bg="#060a12")
        right_panel.pack(side="left", fill="both", expand=True)

        # Shadow dưới glass_card
        shadow_canvas_login = tk.Canvas(right_panel, bg="#060a12", highlightthickness=0, bd=0)
        shadow_canvas_login.place(relx=0.5, rely=0.5, anchor="center", width=440, height=620)
        shadow_canvas_login.after(10, lambda: add_shadow_on_canvas(shadow_canvas_login, 0, 0, 420, 600, radius=20))

        glass_card = CTkFrame(right_panel,
                               fg_color="#0e1928", corner_radius=20,
                               border_width=1, border_color="#1e3050",
                               width=420, height=600)
        glass_card.place(relx=0.5, rely=0.5, anchor="center")
        glass_card.pack_propagate(False)
        
        # Glow strip at top of card
        glow_strip = tk.Canvas(glass_card, height=3, bg="#0e1928", highlightthickness=0)
        glow_strip.place(x=0, y=0, relwidth=1)
        glow_strip.after(250, lambda: self._draw_glow_strip(glow_strip))
        
        form_container = CTkFrame(glass_card, fg_color="transparent")
        form_container.pack(fill="both", expand=True, padx=36, pady=36)
        
        # Title row
        title_row = CTkFrame(form_container, fg_color="transparent")
        title_row.pack(fill="x", pady=(0, 4))
        CTkLabel(title_row, text=_t("LOGIN_TITLE"),
                 font=ctk.CTkFont("Segoe UI", 30, "bold"),
                 text_color=UITheme.TEXT, anchor="w").pack(side="left")
        CTkLabel(title_row, text="  🔐",
                 font=ctk.CTkFont("Segoe UI", 18)).pack(side="left", pady=(6,0))
        
        self._login_subtitle_lbl = CTkLabel(form_container,
                 text=_t("LOGIN_SUBTITLE"),
                 font=ctk.CTkFont("Segoe UI", 12),
                 text_color=UITheme.MUTED, anchor="w")
        self._login_subtitle_lbl.pack(fill="x", pady=(0, 24))
        
        # Username
        CTkLabel(form_container, text=_t("LOGIN_USERNAME"),
                 font=ctk.CTkFont("Segoe UI", 11, "bold"),
                 text_color="#5a7ca0", anchor="w").pack(fill="x", pady=(0, 7))
        
        uname_wrapper = CTkFrame(form_container, fg_color="#0a1220",
                                  corner_radius=12, border_width=1,
                                  border_color=UITheme.BORDER_BRIGHT, height=50)
        uname_wrapper.pack(fill="x", pady=(0, 18))
        uname_wrapper.pack_propagate(False)
        CTkLabel(uname_wrapper, text="👤", font=ctk.CTkFont("Segoe UI", 14),
                 width=36).pack(side="left", padx=(10, 0))
        self.username_entry = CTkEntry(uname_wrapper,
                                        placeholder_text=_t("LOGIN_USERNAME_PH"),
                                        font=ctk.CTkFont("Segoe UI", 13),
                                        fg_color="transparent", border_width=0,
                                        text_color=UITheme.TEXT)
        self.username_entry.pack(side="left", fill="both", expand=True, padx=(6, 12), pady=8)
        
        def _uf(e): uname_wrapper.configure(border_color=UITheme.ACCENT)
        def _ub(e): uname_wrapper.configure(border_color=UITheme.BORDER_BRIGHT)
        self.username_entry.bind("<FocusIn>", _uf)
        self.username_entry.bind("<FocusOut>", _ub)
        
        # Password
        CTkLabel(form_container, text=_t("LOGIN_PASSWORD"),
                 font=ctk.CTkFont("Segoe UI", 11, "bold"),
                 text_color="#5a7ca0", anchor="w").pack(fill="x", pady=(0, 7))
        
        pw_wrapper = CTkFrame(form_container, fg_color="#0a1220",
                               corner_radius=12, border_width=1,
                               border_color=UITheme.BORDER_BRIGHT, height=50)
        pw_wrapper.pack(fill="x", pady=(0, 24))
        pw_wrapper.pack_propagate(False)
        
        # Pack icon LEFT, then show/hide btn RIGHT (must pack right BEFORE expand=True)
        CTkLabel(pw_wrapper, text="🔑", font=ctk.CTkFont("Segoe UI", 14),
                 width=36).pack(side="left", padx=(10, 0))
        
        self.password_visible = False
        self.show_password_btn = CTkButton(
            pw_wrapper, text="👁", font=ctk.CTkFont("Segoe UI", 16),
            width=36, height=36, fg_color="transparent",
            hover_color=UITheme.SURFACE_SOFT, text_color=UITheme.MUTED,
            corner_radius=8, command=self.toggle_password_visibility)
        self.show_password_btn.pack(side="right", padx=(0, 8))
        
        self.password_entry = CTkEntry(pw_wrapper,
                                        placeholder_text=_t("LOGIN_PASSWORD_PH"),
                                        font=ctk.CTkFont("Segoe UI", 13),
                                        show="●", fg_color="transparent",
                                        border_width=0, text_color=UITheme.TEXT)
        self.password_entry.pack(side="left", fill="both", expand=True, padx=(6, 4), pady=8)
        
        def _pf(e): pw_wrapper.configure(border_color=UITheme.ACCENT)
        def _pb(e): pw_wrapper.configure(border_color=UITheme.BORDER_BRIGHT)
        self.password_entry.bind("<FocusIn>", _pf)
        self.password_entry.bind("<FocusOut>", _pb)
        
        try:
            def validate_password(new_value):
                if new_value == "":
                    return True
                try:
                    for char in new_value:
                        if ord(char) > 127:
                            return False
                    return True
                except:
                    return False
            vcmd = (self.password_entry.register(validate_password), '%P')
            self.password_entry._entry.configure(validate='key', validatecommand=vcmd)
            self.password_entry._entry.configure(show="●")
            def ensure_show():
                try:
                    self.password_entry._entry.configure(show="●")
                except:
                    pass
            self.after(100, ensure_show)
        except Exception as e:
            pass
        
        # ── Nút chuyển ngôn ngữ trong login ──
        _lm_login = LangManager()
        _lang_row = CTkFrame(form_container, fg_color="transparent")
        _lang_row.pack(fill="x", pady=(0, 12))
        self._login_lang_btn = CTkButton(
            _lang_row,
            text=("🇻🇳 T.V" if _lm_login.lang == "vi" else "🇺🇸 T.A"),
            width=72, height=28,
            font=ctk.CTkFont("Segoe UI", 10, "bold"),
            fg_color=UITheme.SURFACE_ALT,
            hover_color=UITheme.BORDER,
            text_color=UITheme.TEXT,
            corner_radius=14,
            command=self._login_toggle_lang,
        )
        self._login_lang_btn.pack(side="right")

        # Login button
        self.login_btn = CTkButton(form_container,
                                    text="  Đăng nhập  →",
                                    font=ctk.CTkFont("Segoe UI", 14, "bold"),
                                    height=50, fg_color=UITheme.ACCENT,
                                    hover_color=UITheme.ACCENT_HOVER,
                                    corner_radius=12, text_color="#FFFFFF",
                                    command=self.do_login)
        self.login_btn.pack(fill="x", pady=(0, 16))
        
        # Divider
        divider_row = CTkFrame(form_container, fg_color="transparent")
        divider_row.pack(fill="x", pady=(0, 12))
        CTkFrame(divider_row, height=1, fg_color=UITheme.BORDER).pack(
            side="left", fill="x", expand=True, pady=8)
        CTkLabel(divider_row, text=" hoặc ",
                 font=ctk.CTkFont("Segoe UI", 10),
                 text_color=UITheme.MUTED).pack(side="left")
        CTkFrame(divider_row, height=1, fg_color=UITheme.BORDER).pack(
            side="left", fill="x", expand=True, pady=8)
        
        # Register
        register_frame = CTkFrame(form_container, fg_color="transparent")
        register_frame.pack(fill="x")
        CTkLabel(register_frame, text=_t("LOGIN_NO_ACCOUNT"),
                 font=ctk.CTkFont("Segoe UI", 12),
                 text_color=UITheme.MUTED).pack(side="left")
        CTkButton(register_frame, text=_t("LOGIN_REGISTER"),
                  font=ctk.CTkFont("Segoe UI", 12, "bold"),
                  fg_color="transparent", hover_color="#0e1928",
                  text_color=UITheme.ACCENT_LIGHT,
                  width=160, height=32,
                  command=self.open_register).pack(side="left", padx=6)
        
        # ── Error / ban info box ─────────────────────────────────
        self._error_box = CTkFrame(form_container, fg_color="transparent",
                                   corner_radius=10, border_width=0)
        self._error_box.pack(fill="x", pady=(10, 0))
        self.error_label = CTkLabel(self._error_box, text="",
                                    font=ctk.CTkFont("Segoe UI", 11),
                                    text_color=UITheme.DANGER, wraplength=360,
                                    justify="left", anchor="w")
        self.error_label.pack(padx=10, pady=6, fill="x")
        
        self.username_entry.bind("<Return>", lambda e: self.password_entry.focus())
        self.password_entry.bind("<Return>", lambda e: self.do_login())
        self.username_entry.focus()

    def _draw_grid_overlay(self, canvas):
        """Draw subtle grid lines on background"""
        try:
            canvas.update_idletasks()
            w = canvas.winfo_width() or 1100
            h = canvas.winfo_height() or 680
            for i in range(0, h, 44):
                canvas.create_line(0, i, w, i, fill="#0d1a2a", width=1)
            for i in range(0, w, 66):
                canvas.create_line(i, 0, i, h, fill="#0d1a2a", width=1)
            canvas.create_oval(-80, -80, 280, 280, fill="#041630", outline="")
            canvas.create_oval(w-180, h-180, w+80, h+80, fill="#08092a", outline="")
        except Exception:
            pass

    def _draw_edge_gradient(self, canvas):
        """Draw vertical gradient on left panel right edge"""
        try:
            canvas.update_idletasks()
            h = canvas.winfo_height() or 680
            colors = ["#3d82ff", "#7c5cff", "#00d4ff", "#3d82ff"]
            seg = h // len(colors)
            for i, col in enumerate(colors):
                canvas.create_rectangle(0, i*seg, 2, (i+1)*seg, fill=col, outline="")
        except Exception:
            pass

    def _draw_glow_strip(self, canvas):
        """Draw horizontal gradient glow strip at top of card"""
        try:
            canvas.update_idletasks()
            w = canvas.winfo_width() or 460
            steps = 20
            for i in range(steps):
                ratio = i / steps
                r = int(0x3d + (0x7c - 0x3d) * ratio)
                g = int(0x82 + (0x5c - 0x82) * ratio)
                b = 0xff
                col = f"#{r:02x}{g:02x}{b:02x}"
                x0 = int(w * i / steps)
                x1 = int(w * (i+1) / steps)
                canvas.create_rectangle(x0, 0, x1, 3, fill=col, outline="")
        except Exception:
            pass

    def _init_particles(self, canvas):
        """Initialize floating particles"""
        import random
        try:
            canvas.update_idletasks()
            w = canvas.winfo_width() or 1100
            h = canvas.winfo_height() or 680
            self._particles = []
            for _ in range(22):
                x = random.randint(0, w)
                y = random.randint(0, h)
                size = random.uniform(1, 2.5)
                vx = random.uniform(-0.25, 0.25)
                vy = random.uniform(-0.25, 0.25)
                color = random.choice([UITheme.ACCENT, UITheme.VIOLET, UITheme.CYAN, "#334466"])
                dot = canvas.create_oval(x-size, y-size, x+size, y+size,
                                         fill=color, outline="")
                self._particles.append({"id": dot, "x": x, "y": y,
                                         "vx": vx, "vy": vy, "size": size,
                                         "w": w, "h": h})
        except Exception:
            pass

    def _animate_particles(self, canvas):
        """Animate particles floating"""
        try:
            if getattr(self, '_stop_animations', False):
                return
            if not canvas.winfo_exists():
                return
        except Exception:
            return
        for p in self._particles:
            p["x"] += p["vx"]
            p["y"] += p["vy"]
            if p["x"] < 0: p["x"] = p["w"]
            elif p["x"] > p["w"]: p["x"] = 0
            if p["y"] < 0: p["y"] = p["h"]
            elif p["y"] > p["h"]: p["y"] = 0
            s = p["size"]
            try:
                canvas.coords(p["id"], p["x"]-s, p["y"]-s, p["x"]+s, p["y"]+s)
            except Exception:
                pass
        canvas.after(50, lambda: self._animate_particles(canvas))

    def _do_logo_pulse(self):
        """Animate pulsing glow border on logo"""
        import math
        try:
            if not hasattr(self, '_pulse_logo_frame') or not self._pulse_logo_frame.winfo_exists():
                return
        except Exception:
            return
        self._logo_pulse_state = getattr(self, '_logo_pulse_state', 0) + 1
        step = self._logo_pulse_state % 60
        brightness = 0.5 + 0.5 * math.sin(step * 2 * math.pi / 60)
        r = int(0x1e + (0x3d - 0x1e) * brightness)
        g = int(0x30 + (0x82 - 0x30) * brightness)
        b = int(0x50 + (0xff - 0x50) * brightness)
        try:
            self._pulse_logo_frame.configure(border_color=f"#{r:02x}{g:02x}{b:02x}")
        except Exception:
            pass
        self.after(33, self._do_logo_pulse)


    def _login_toggle_lang(self):
        """Chuyển ngôn ngữ từ màn hình đăng nhập."""
        lm = LangManager()
        lm.toggle()
        # Cập nhật nút
        try:
            icon = "🇻🇳" if lm.lang == "vi" else "🇺🇸"
            label = "T.V" if lm.lang == "vi" else "T.A"
            self._login_lang_btn.configure(text=f"{icon} {label}")
        except Exception:
            pass
        # Cập nhật các label
        try:
            self._login_subtitle_lbl.configure(text=lm.t("LOGIN_SUBTITLE"))
        except Exception:
            pass
        try:
            self._login_tagline_lbl.configure(text=lm.t("APP_TAGLINE"))
        except Exception:
            pass
        try:
            self.username_entry.configure(placeholder_text=lm.t("LOGIN_USERNAME_PH"))
            self.password_entry.configure(placeholder_text=lm.t("LOGIN_PASSWORD_PH"))
        except Exception:
            pass
        try:
            self.login_btn.configure(text=lm.t("LOGIN_BTN"))
        except Exception:
            pass

    def toggle_password_visibility(self):
        """Toggle hiển thị/ẩn mật khẩu"""
        if self.password_visible:
            # Ẩn mật khẩu
            self.password_entry.configure(show="●")
            try:
                self.password_entry._entry.configure(show="●")
            except:
                pass
            self.show_password_btn.configure(text="👁")
            self.password_visible = False
        else:
            # Hiển thị mật khẩu
            self.password_entry.configure(show="")
            try:
                self.password_entry._entry.configure(show="")
            except:
                pass
            self.show_password_btn.configure(text="🙈")
            self.password_visible = True
    
    def do_login(self):
        """Perform login"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        
        if not username or not password:
            self.error_label.configure(text="⚠️ Vui lòng nhập đầy đủ thông tin")
            return
        
        self.login_btn.configure(state="disabled", text=_t("LOGIN_LOADING"))
        self._clear_error_box()
        
        def login_thread():
            success, message = self.auth_manager.login(username, password)

            if success:
                # Kiểm tra ban ngay sau khi login thành công
                ban_info = self.auth_manager.check_ban(use_cache=False)
                if ban_info.get('is_banned'):
                    reason   = ban_info.get('ban_reason') or 'Vi phạm điều khoản sử dụng'
                    banned_at = ban_info.get('banned_at', '')
                    self.after(0, lambda r=reason, b=banned_at: self._show_error_ban(r, b))
                    self.after(0, lambda: self.login_btn.configure(state="normal", text=_t("LOGIN_BTN")))
                else:
                    self.after(0, lambda: self._on_success_and_destroy())
            else:
                self.after(0, lambda m=message: self._show_error_wrong(m))
                self.after(0, lambda: self.login_btn.configure(state="normal", text=_t("LOGIN_BTN")))

        threading.Thread(target=login_thread, daemon=True).start()
    
    def _show_ban_popup(self, reason: str = ""):
        """Hiện popup thông báo bị ban — kiểu game, đẹp, rõ ràng"""
        popup = ctk.CTkToplevel(self)
        popup.title("")
        popup.resizable(False, False)
        popup.transient(self)
        popup.grab_set()
        popup.attributes("-topmost", True)

        # Kích thước đủ lớn để hiện đủ nội dung + nút
        pw, ph = 500, 380
        popup.update_idletasks()
        sw = popup.winfo_screenwidth()
        sh = popup.winfo_screenheight()
        popup.geometry(f"{pw}x{ph}+{(sw-pw)//2}+{(sh-ph)//2}")
        popup.configure(fg_color="#1a1a2e")

        # ── Viền ngoài ──
        outer = ctk.CTkFrame(popup, fg_color="#16213e", corner_radius=14,
                             border_width=2, border_color="#e74c3c")
        outer.pack(fill="both", expand=True, padx=2, pady=2)

        # ── Thanh tiêu đề màu đỏ ──
        header = ctk.CTkFrame(outer, fg_color="#c0392b", corner_radius=0, height=50)
        header.pack(fill="x")
        header.pack_propagate(False)
        ctk.CTkLabel(
            header,
            text="⛔  TÀI KHOẢN BỊ KHÓA",
            font=ctk.CTkFont("Segoe UI", 14, "bold"),
            text_color="white",
        ).pack(side="left", padx=18, pady=14)

        # ── Nội dung — KHÔNG expand để không đẩy btn_row xuống ngoài ──
        body = ctk.CTkFrame(outer, fg_color="transparent")
        body.pack(fill="x", padx=28, pady=(20, 0))

        ctk.CTkLabel(
            body,
            text=_t("BAN_DESC"),
            font=ctk.CTkFont("Segoe UI", 15, "bold"),
            text_color="#ff6b6b",
        ).pack(anchor="w", pady=(0, 10))

        reason_text = reason if reason else "Vi phạm điều khoản sử dụng."
        ctk.CTkLabel(
            body,
            text=f"🔴  Lý do: {reason_text}",
            font=ctk.CTkFont("Segoe UI", 12),
            text_color="#e0e0e0",
            wraplength=430,
            justify="left",
        ).pack(anchor="w", pady=(0, 8))

        # Divider
        ctk.CTkFrame(body, fg_color="#2c3e50", height=1).pack(fill="x", pady=(4, 10))

        ctk.CTkLabel(
            body,
            text="Nếu bạn cho rằng đây là nhầm lẫn,\nvui lòng liên hệ quản trị viên để được hỗ trợ.",
            font=ctk.CTkFont("Segoe UI", 11),
            text_color="#888888",
            justify="left",
        ).pack(anchor="w")

        # ── Nút — luôn hiển thị, pack sau body ──
        btn_row = ctk.CTkFrame(outer, fg_color="transparent")
        btn_row.pack(pady=(20, 22))

        def _back_to_login():
            popup.destroy()
            try:
                for widget in self.winfo_children():
                    try:
                        widget.destroy()
                    except Exception:
                        pass
                self.create_ui()
            except Exception:
                pass

        ctk.CTkButton(
            btn_row,
            text=_t("BACK_TO_LOGIN"),
            width=160, height=42,
            font=ctk.CTkFont("Segoe UI", 12, "bold"),
            fg_color="#c0392b",
            hover_color="#96281b",
            text_color="white",
            corner_radius=8,
            command=_back_to_login,
        ).pack(side="left", padx=(0, 12))

        ctk.CTkButton(
            btn_row,
            text="💬  Liên hệ hỗ trợ",
            width=160, height=42,
            font=ctk.CTkFont("Segoe UI", 12),
            fg_color="#1a2744",
            hover_color="#2c3e50",
            border_width=1, border_color="#3d5a80",
            text_color="#a8c4e0",
            corner_radius=8,
            command=lambda: webbrowser.open("https://gromapp.x10.mx"),
        ).pack(side="left")

    def _clear_error_box(self):
        """Reset error box về transparent"""
        try:
            self._error_box.configure(fg_color="transparent", border_width=0)
            self.error_label.configure(text="")
        except Exception:
            pass

    def _show_error_wrong(self, message: str):
        """Hiện lỗi sai tài khoản/mật khẩu — hộp vàng nhạt"""
        try:
            self._error_box.configure(
                fg_color="#2a1f00",
                border_width=1,
                border_color="#ffbe00",
            )
            # Luôn hiện rõ: sai tên hoặc mật khẩu
            if "khóa" in message or "lockout" in message.lower():
                icon = "🔒"
            else:
                icon = "⚠️"
            self.error_label.configure(
                text=f"{icon}  {message}",
                text_color="#ffbe00",
            )
        except Exception:
            pass

    def _show_error_ban(self, reason: str, banned_at: str = ""):
        """Hiện thông tin bị ban ngay trong form — hộp đỏ nổi bật"""
        try:
            self._error_box.configure(
                fg_color="#2a0000",
                border_width=1,
                border_color="#ff4d6a",
            )
            lines = ["⛔  Tài khoản của bạn đã bị khóa"]
            if reason:
                lines.append(f"🔴  Lý do: {reason}")
            if banned_at:
                lines.append(f"📅  Thời điểm: {banned_at}")
            lines.append("💬  Liên hệ hỗ trợ để khiếu nại")
            self.error_label.configure(
                text="\n".join(lines),
                text_color="#ff8fa0",
            )
        except Exception:
            pass

    def _on_success_and_destroy(self):
        """Đóng login, hiện lại cửa sổ chính, gọi callback"""
        cb = self.on_success
        parent = self._parent
        # Withdraw trước để tkinter cancel pending callbacks (focus/state)
        # tránh lỗi "bad window path name .!ctktoplevel"
        try:
            self.withdraw()
        except Exception:
            pass
        parent.deiconify()
        parent.after(80, lambda: self._safe_destroy(cb))

    def _safe_destroy(self, cb):
        """Destroy LoginWindow an toàn sau khi đã withdraw"""
        try:
            self.destroy()
        except Exception:
            pass
        try:
            cb()
        except Exception:
            pass

    def _on_close(self):
        """Đóng login = thoát toàn bộ app"""
        try:
            self._parent.destroy()
        except Exception:
            pass
        try:
            self.destroy()
        except Exception:
            pass
    
    def open_register(self):
        """Open registration page in browser"""
        webbrowser.open(REGISTER_URL)



# ==================== MATRIX RAIN EFFECT ====================
class MatrixRain:
    """Matrix digital rain — nen mo phia sau UI, noi dung van thay duoc.
    Canvas nam phia DUOI tat ca widget (lower), chi ve chu xanh mo.
    """
    CHARS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789@#$%^&*()_+-=[]{}|;:,.<>?"

    COLOR_HEAD = "#00ff41"
    COLOR_MID  = "#00aa2a"
    COLOR_TAIL = "#005014"
    COLOR_DIM  = "#002a0a"

    def __init__(self, parent_widget):
        import random as _r
        self._r = _r
        self.parent = parent_widget
        self.canvas = tk.Canvas(
            parent_widget,
            bg="#000000",
            highlightthickness=0,
            bd=0,
        )
        self._running = False
        self._job = None
        self.drops = []
        self.cols = []
        self.col_w = 16
        self.font_size = 12
        self._h = 600
        self._w = 800

    def start(self):
        if self._running:
            return
        self._running = True
        self.canvas.place(relx=0, rely=0, relwidth=1, relheight=1)
        # Canvas o phia DUOI widget UI — UI hien len tren
        try:
            self.canvas.lower()
        except Exception:
            pass
        self.parent.after(100, self._init_and_tick)

    def stop(self):
        self._running = False
        if self._job:
            try:
                self.parent.after_cancel(self._job)
            except Exception:
                pass
            self._job = None
        try:
            self.canvas.place_forget()
        except Exception:
            pass

    def destroy(self):
        self.stop()
        try:
            self.canvas.destroy()
        except Exception:
            pass

    def _init_and_tick(self):
        self._init_drops()
        self._tick()

    def _init_drops(self):
        r = self._r
        w = max(self.canvas.winfo_width(), 800)
        h = max(self.canvas.winfo_height(), 600)
        n = max(1, w // self.col_w)
        self.cols = [i * self.col_w for i in range(n)]
        self._h = h
        self._w = w
        self.drops = [
            {
                "row":   r.randint(-50, 0),
                "tail":  r.randint(10, 28),
                "speed": r.choice([1, 1, 1, 2]),
                "chars": [r.choice(self.CHARS) for _ in range(40)],
            }
            for _ in range(n)
        ]

    def _tick(self):
        if not self._running:
            return
        r = self._r
        c = self.canvas
        try:
            w = c.winfo_width()
            h = c.winfo_height()
        except Exception:
            return
        if w <= 1 or h <= 1:
            self._job = self.parent.after(70, self._tick)
            return
        if len(self.drops) != len(self.cols) or abs(w - self._w) > self.col_w * 3:
            self._init_drops()

        c.delete("all")
        # Nen den — canvas da la bg="#000000"

        cw       = self.col_w
        fnt_bold = ("Courier", self.font_size, "bold")
        fnt_norm = ("Courier", self.font_size)

        for i, x in enumerate(self.cols):
            d     = self.drops[i]
            head  = d["row"]
            tail  = d["tail"]
            chars = d["chars"]

            # Trail mo dan tu duoi len dau
            for t in range(tail, 0, -1):
                row = head - t
                if row < 0:
                    continue
                y = row * cw
                if y > h:
                    break
                frac = t / tail
                if frac > 0.80:
                    col  = self.COLOR_DIM
                    fnt  = fnt_norm
                    stip = "gray12"
                elif frac > 0.55:
                    col  = self.COLOR_TAIL
                    fnt  = fnt_norm
                    stip = "gray25"
                elif frac > 0.30:
                    col  = self.COLOR_MID
                    fnt  = fnt_norm
                    stip = "gray50"
                else:
                    col  = self.COLOR_MID
                    fnt  = fnt_norm
                    stip = ""
                ch = chars[(head - t) % len(chars)]
                if stip:
                    c.create_text(x + cw // 2, y, text=ch,
                                  fill=col, font=fnt, anchor="n", stipple=stip)
                else:
                    c.create_text(x + cw // 2, y, text=ch,
                                  fill=col, font=fnt, anchor="n")

            # Dau drop — sang nhat, flicker
            y_head = head * cw
            if 0 <= y_head <= h:
                if r.random() < 0.35:
                    chars[head % len(chars)] = r.choice(self.CHARS)
                c.create_text(
                    x + cw // 2, y_head,
                    text=chars[head % len(chars)],
                    fill=self.COLOR_HEAD,
                    font=fnt_bold,
                    anchor="n",
                )

            d["row"] += d["speed"]
            if (d["row"] - d["tail"]) * cw > h + cw * 4:
                d["row"]   = r.randint(-50, -5)
                d["tail"]  = r.randint(10, 30)
                d["speed"] = r.choice([1, 1, 1, 2])

        self._job = self.parent.after(55, self._tick)


# ==================== MAIN APPLICATION ====================
# Always use CTk (drag-drop disabled)
BaseWindow = ctk.CTk

class GromgptApp(BaseWindow):
    """Main application class"""
    
    def __init__(self):
        """Initialize main application"""
        super().__init__()
        
        # Apply customtkinter theme — load saved theme
        try:
            _saved_theme = SettingsManager().get("theme") or "dark"
        except Exception:
            _saved_theme = "dark"
        UITheme.apply(_saved_theme)
        ctk.set_appearance_mode("dark" if _saved_theme == "hacker" else _saved_theme)
        ctk.set_default_color_theme("dark-blue")

        # Cấu hình cửa sổ chính
        self.title(f"{APP_NAME} - by {DEVELOPER}")
        self.geometry("1200x760")
        self.minsize(980, 680)
        self.configure(fg_color=UITheme.BG)

        # Mở full màn hình (maximized) khi hiện cửa sổ
        self._open_maximized = True

        # Ẩn cửa sổ chính ngay - chỉ hiện sau khi login xong
        self.withdraw()

        # System tray
        self._tray_icon = None
        self._tray_running = False
        self.protocol("WM_DELETE_WINDOW", self._on_window_close)

        # Chặn Windows System Menu (Khôi phục/Di chuyển/Đóng...)
        # bind_all KHÔNG đủ vì menu này do Windows OS xử lý ở NC (Non-Client) area
        # → Phải hook WndProc để chặn WM_NCRBUTTONDOWN và WM_SYSCOMMAND SC_KEYMENU
        def _block_menu(e):
            return "break"
        self.bind_all("<Button-3>", _block_menu, add=False)
        self.bind_class("Text",   "<Button-3>", _block_menu)
        self.bind_class("Canvas", "<Button-3>", _block_menu)

        # Hook Windows message để chặn hoàn toàn ở OS level
        self.after(200, self._install_wndproc_hook)

        # ── Thread-safety & render guards ────────────────────────
        self._is_rendering_session = False
        self._scroll_pending       = False
        self._scroll_debounce_id   = None
        # ─────────────────────────────────────────────────────────

        # Check network — chạy trong background, không block UI
        # ✅ FIX: gọi check_connection trên main thread block cửa sổ 5s trước khi hiện gì
        self._freeze_watchdog_active = True
        self._freeze_step_name = "Khởi động"
        self._freeze_step_start = time.time()
        self._freeze_notification_shown = False
        self._FREEZE_WARN_TIMEOUT = 12    # hiện cảnh báo sau 12s
        self._FREEZE_RESTART_TIMEOUT = 18 # tự restart sau 18s
        self.after(1000, self._freeze_watchdog_tick)

        def _check_net_then_init():
            ok = NetworkChecker.check_connection()
            if not ok:
                self._safe_after(0, self._show_window)
                self._safe_after(0, self.show_no_network_screen)
                return
            self._safe_after(0, self.initialize_managers)

        threading.Thread(target=_check_net_then_init, daemon=True).start()


    def _install_wndproc_hook(self):
        """Chặn Windows System Menu bằng cách xóa style WS_SYSMENU khỏi cửa sổ.
        Đây là cách an toàn nhất, không can thiệp vào message loop của Tkinter.
        """
        try:
            import ctypes
            GWL_STYLE    = -16
            WS_SYSMENU   = 0x00080000
            WS_MINIMIZEBOX = 0x00020000
            WS_MAXIMIZEBOX = 0x00010000
            hwnd = self.winfo_id()
            user32 = ctypes.windll.user32
            style = user32.GetWindowLongW(hwnd, GWL_STYLE)
            # Xóa WS_SYSMENU → bỏ icon ở title bar và system menu
            # Giữ lại min/max/close buttons bằng cách chỉ xóa SYSMENU
            style = style & ~WS_SYSMENU
            user32.SetWindowLongW(hwnd, GWL_STYLE, style)
            # Refresh frame để áp dụng
            SWP_FRAMECHANGED = 0x0020
            SWP_NOMOVE = 0x0002
            SWP_NOSIZE = 0x0001
            SWP_NOZORDER = 0x0004
            user32.SetWindowPos(hwnd, 0, 0, 0, 0, 0,
                SWP_NOMOVE | SWP_NOSIZE | SWP_NOZORDER | SWP_FRAMECHANGED)
        except Exception:
            pass  # Không phải Windows → bỏ qua


    def _show_window(self):
        """Hiện cửa sổ và tự động maximize (vừa màn hình)."""
        self.deiconify()
        try:
            self.state("zoomed")   # Windows: maximize
        except Exception:
            try:
                self.attributes("-zoomed", True)  # Linux fallback
            except Exception:
                pass


    def _toggle_language(self):
        """Chuyển đổi ngôn ngữ T.V ↔ T.A và reload toàn bộ UI text."""
        lm = LangManager()
        lm.toggle()
        self._refresh_ui_language()

    def _refresh_ui_language(self):
        """Cập nhật lại TẤT CẢ text widget theo ngôn ngữ hiện tại."""
        lm = LangManager()

        def _safe(fn):
            try: fn()
            except Exception: pass

        # ── Nút ngôn ngữ đã chuyển vào Settings > Chung ─────
        # (không còn _lang_btn riêng ở sidebar)

        # ── Chat input & entry ───────────────────────────────
        _safe(lambda: self.entry.configure(
            placeholder_text=lm.t("CHAT_INPUT_PH")
        ) if hasattr(self, 'entry') and self.entry.winfo_exists()
          and not getattr(self, '_entry_disabled', False) else None)

        # ── Footer notice ────────────────────────────────────
        _safe(lambda: self._footer_notice_lbl.configure(
            text=lm.t("APP_ERROR_NOTICE")
        ) if hasattr(self, '_footer_notice_lbl') and self._footer_notice_lbl.winfo_exists() else None)

        # ── Sidebar chats label ──────────────────────────────
        _safe(lambda: self._sidebar_chats_lbl.configure(
            text=lm.t("SIDEBAR_CHATS")
        ) if hasattr(self, '_sidebar_chats_lbl') and self._sidebar_chats_lbl.winfo_exists() else None)

        # ── Plan badge (Nâng cấp) ────────────────────────────
        try:
            if hasattr(self, 'plan_badge') and self.plan_badge.winfo_exists():
                if not self.is_pro_user():
                    self.plan_badge.configure(text=lm.t("PLAN_UPGRADE"))
        except Exception:
            pass

        # ── Welcome screen labels ─────────────────────────────
        for attr, key, extra in [
            ("_welcome_tagline_lbl",   "WELCOME_PRO_TAGLINE", None),
            ("_welcome_input_ph",      "WELCOME_INPUT_PH",    "ph"),
            ("_sidebar_new_chat_btn",  "SIDEBAR_NEW_CHAT",    "prefix:✏  "),
        ]:
            try:
                w = getattr(self, attr, None)
                if w and w.winfo_exists():
                    if extra == "ph":
                        w.configure(placeholder_text=lm.t(key))
                    elif extra and extra.startswith("prefix:"):
                        prefix = extra[len("prefix:"):]
                        w.configure(text=prefix + lm.t(key))
                    else:
                        w.configure(text=lm.t(key))
            except Exception:
                pass

        # ── Sidebar nav items ────────────────────────────────
        nav_map = getattr(self, "_nav_btn_map", {})
        for key, btn in nav_map.items():
            try:
                if btn.winfo_exists():
                    btn.configure(text=lm.t(key))
            except Exception:
                pass

        # ── Rebuild welcome screen nếu đang hiện ────────────
        try:
            if getattr(self, '_is_showing_welcome', False):
                self._is_showing_welcome = False  # reset trước để tránh loop
                self.show_welcome_screen()
        except Exception:
            pass

        # ── Gọi callbacks đã đăng ký ──────────────────────────
        for cb in list(lm._callbacks):
            try: cb()
            except Exception: pass

    def _on_window_close(self):
        """Khi nhấn X: minimize xuống taskbar, tray vẫn chạy"""
        if PYSTRAY_AVAILABLE and PIL_AVAILABLE:
            self.withdraw()
        else:
            self.destroy()

    def _make_tray_image(self):
        """Tạo icon tray đẹp — nền gradient tròn + chữ G bold"""
        if not PIL_AVAILABLE:
            return None
        try:
            from PIL import ImageDraw, ImageFilter
            SIZE = 128
            img = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
            draw = ImageDraw.Draw(img)

            # Vẽ nền tròn gradient thủ công (từ xanh sáng → tím)
            for i in range(SIZE // 2):
                ratio = i / (SIZE // 2)
                r = int(0x4a + (0x8b - 0x4a) * ratio)
                g = int(0x90 + (0x6a - 0x90) * ratio)
                b = int(0xff + (0xff - 0xff) * ratio)
                alpha = 255
                draw.ellipse(
                    [i, i, SIZE - i, SIZE - i],
                    outline=(r, g, b, alpha),
                )

            # Vẽ vòng tròn nền chính
            draw.ellipse([4, 4, SIZE-4, SIZE-4], fill="#4a90ff")

            # Chữ G lớn ở giữa — dùng font mặc định lớn nhất có thể
            try:
                from PIL import ImageFont
                font = ImageFont.truetype("arialbd.ttf", 72)
            except Exception:
                try:
                    font = ImageFont.truetype("arial.ttf", 72)
                except Exception:
                    font = ImageFont.load_default()

            # Căn giữa chữ G
            bbox = draw.textbbox((0, 0), "G", font=font)
            tw = bbox[2] - bbox[0]
            th = bbox[3] - bbox[1]
            tx = (SIZE - tw) // 2 - bbox[0]
            ty = (SIZE - th) // 2 - bbox[1] - 4
            # Bóng chữ nhẹ
            draw.text((tx+2, ty+2), "G", font=font, fill=(0, 0, 0, 80))
            # Chữ trắng
            draw.text((tx, ty), "G", font=font, fill="white")

            # Scale xuống 64x64 cho crisp
            img = img.resize((64, 64), Image.LANCZOS)
            # Chuyển sang RGB để pystray dùng
            bg = Image.new("RGB", (64, 64), "#1a1a2e")
            bg.paste(img, mask=img.split()[3])
            return bg
        except Exception:
            img = Image.new("RGB", (64, 64), "#4a90ff")
            return img

    def _start_tray(self):
        """Khởi động system tray icon trong background thread"""
        if self._tray_running:
            return
        self._tray_running = True

        def _show_app(icon, item):
            # Chỉ focus lại cửa sổ, KHÔNG dừng tray
            self.after(0, self._show_window)
            self.after(0, self.lift)
            self.after(0, self.focus_force)

        def _quit_app(icon, item):
            icon.stop()
            self._tray_running = False
            self.after(0, self.destroy)

        def _run():
            try:
                img = self._make_tray_image()
                if img is None:
                    self._tray_running = False
                    return
                menu = pystray.Menu(
                    TrayItem(f"✦ {APP_NAME}", _show_app, default=True),
                    TrayItem("Mở cửa sổ", _show_app),
                    pystray.Menu.SEPARATOR,
                    TrayItem("❌  Thoát", _quit_app),
                )
                icon = pystray.Icon(APP_NAME, img, f"✦ {APP_NAME}", menu)
                self._tray_icon = icon
                icon.run()
            except Exception:
                self._tray_running = False
                self.after(0, self._show_window)

        threading.Thread(target=_run, daemon=True).start()

    def _safe_after(self, delay: int, func, *args):
        try:
            if self.winfo_exists():
                self.after(delay, func, *args)
        except RuntimeError:
            pass
        except Exception as e:
            pass

    def _safe_scroll_to_bottom(self):
        if self._scroll_pending:
            return
        self._scroll_pending = True
        def _do():
            self._scroll_pending = False
            try:
                if hasattr(self, "chat_area") and self.chat_area.winfo_exists():
                    self.chat_area.update_idletasks()
                    self.chat_area._parent_canvas.yview_moveto(1.0)
            except Exception:
                pass
        try:
            self.after(150, _do)
        except RuntimeError:
            self._scroll_pending = False
    
    # ══════════════════════════════════════════════════════════════
    # UI FREEZE WATCHDOG
    # Phát hiện UI bị treo trong lúc khởi động → hiện cảnh báo → tự restart
    # ══════════════════════════════════════════════════════════════

    def _freeze_update_step(self, step_name: str):
        """Gọi mỗi khi bắt đầu một bước mới để reset đồng hồ watchdog."""
        self._freeze_step_name = step_name
        self._freeze_step_start = time.time()
        self._freeze_notification_shown = False
        print(f"[WATCHDOG] Bước mới: {step_name}")

    def _freeze_stop(self):
        """Gọi khi khởi động xong — tắt watchdog."""
        self._freeze_watchdog_active = False

    def _freeze_watchdog_tick(self):
        """Chạy mỗi giây, kiểm tra xem UI có đang bị treo không."""
        if not getattr(self, "_freeze_watchdog_active", False):
            return  # Đã dừng

        elapsed = time.time() - self._freeze_step_start
        step = self._freeze_step_name

        if elapsed >= self._FREEZE_RESTART_TIMEOUT:
            # ── Quá thời gian → tự restart ngay ─────────────────
            print(f"[WATCHDOG] ⚠ TREO {elapsed:.0f}s tại '{step}' → TỰ RESTART")
            self._freeze_watchdog_active = False
            self._freeze_do_restart()
            return

        elif elapsed >= self._FREEZE_WARN_TIMEOUT and not self._freeze_notification_shown:
            # ── Hiện cảnh báo lần đầu ────────────────────────────
            self._freeze_notification_shown = True
            remaining = int(self._FREEZE_RESTART_TIMEOUT - elapsed)
            print(f"[WATCHDOG] Cảnh báo treo tại '{step}' — tự restart sau {remaining}s")
            self._freeze_show_warning_overlay(step, remaining)

        elif self._freeze_notification_shown:
            # Cập nhật countdown trên overlay (nếu còn hiển thị)
            remaining = max(0, int(self._FREEZE_RESTART_TIMEOUT - elapsed))
            self._freeze_update_countdown(remaining)

        # Tick tiếp theo sau 1 giây
        self.after(1000, self._freeze_watchdog_tick)

    def _freeze_show_warning_overlay(self, step: str, remaining: int):
        """Hiển thị overlay cảnh báo UI bị kẹt lên trên màn hình loading."""
        try:
            self._show_window()

            # Tạo overlay toàn màn hình bên trên tất cả widget hiện tại
            overlay = CTkFrame(
                self,
                fg_color="#000000cc",   # giả black semi-transparent
                corner_radius=0,
            )
            overlay.place(relx=0, rely=0, relwidth=1, relheight=1)
            self._freeze_overlay = overlay

            # Card trung tâm
            card = CTkFrame(
                overlay,
                fg_color="#1a0a0a",
                corner_radius=18,
                border_width=2,
                border_color="#ff4d4d",
                width=420,
                height=260,
            )
            card.place(relx=0.5, rely=0.5, anchor="center")
            card.pack_propagate(False)

            inner = CTkFrame(card, fg_color="transparent")
            inner.place(relx=0.5, rely=0.5, anchor="center")

            # Icon
            CTkLabel(
                inner,
                text="⚠️",
                font=ctk.CTkFont("Segoe UI", 48),
            ).pack(pady=(0, 10))

            # Tiêu đề
            CTkLabel(
                inner,
                text=_t("FREEZE_TITLE"),
                font=ctk.CTkFont("Segoe UI", 18, "bold"),
                text_color="#ff6b6b",
            ).pack(pady=(0, 6))

            # Thông tin bước
            CTkLabel(
                inner,
                text=f"Bước: {step}",
                font=ctk.CTkFont("Segoe UI", 11),
                text_color="#888888",
            ).pack(pady=(0, 8))

            # Countdown
            self._freeze_countdown_label = CTkLabel(
                inner,
                text=f"Tự động khởi động lại sau {remaining}s...",
                font=ctk.CTkFont("Segoe UI", 13),
                text_color="#ffaa44",
            )
            self._freeze_countdown_label.pack()

        except Exception as e:
            print(f"[WATCHDOG] Không thể hiện overlay: {e}")

    def _freeze_update_countdown(self, remaining: int):
        """Cập nhật số giây đếm ngược trên overlay."""
        try:
            lbl = getattr(self, "_freeze_countdown_label", None)
            if lbl and lbl.winfo_exists():
                lbl.configure(text=f"Tự động khởi động lại sau {remaining}s...")
        except Exception:
            pass

    def _freeze_do_restart(self):
        """Thoát tiến trình hiện tại và khởi động lại ứng dụng ngay lập tức."""
        try:
            # Hiện thông báo cuối trước khi restart
            self._show_window()
            for widget in self.winfo_children():
                try:
                    widget.destroy()
                except Exception:
                    pass

            msg_frame = CTkFrame(self, fg_color="#060810", corner_radius=0)
            msg_frame.pack(fill="both", expand=True)

            center = CTkFrame(msg_frame, fg_color="transparent")
            center.place(relx=0.5, rely=0.5, anchor="center")

            CTkLabel(
                center,
                text="🔄",
                font=ctk.CTkFont("Segoe UI", 64),
            ).pack(pady=(0, 16))

            CTkLabel(
                center,
                text=_t("LOADING_RESTART"),
                font=ctk.CTkFont("Segoe UI", 20, "bold"),
                text_color="#edf2fc",
            ).pack(pady=(0, 8))

            CTkLabel(
                center,
                text=_t("FREEZE_DESC"),
                font=ctk.CTkFont("Segoe UI", 12),
                text_color="#637a96",
                wraplength=380,
                justify="center",
            ).pack()

            self.update()
        except Exception:
            pass

        # Chờ 1.2 giây cho user thấy thông báo rồi restart
        self.after(1200, self._freeze_exec_restart)

    def _freeze_exec_restart(self):
        """Thực hiện restart thực sự bằng cách spawn tiến trình mới rồi thoát."""
        try:
            import subprocess
            if getattr(sys, 'frozen', False):
                # Đang chạy từ file .exe (PyInstaller)
                exe = sys.executable          # chính là file .exe
                subprocess.Popen([exe] + sys.argv[1:], close_fds=True)
            else:
                # Đang chạy từ .py script
                script = sys.argv[0]
                subprocess.Popen(
                    [sys.executable, script] + sys.argv[1:],
                    close_fds=True,
                )
        except Exception as e:
            print(f"[WATCHDOG] Không thể spawn tiến trình mới: {e}")
        finally:
            os._exit(0)

    # ══════════════════════════════════════════════════════════════
    def initialize_managers(self):
        """Initialize managers and validate account -- all in background thread"""

        # Hiện loading screen ngay lập tức
        self.after(0, self.show_account_validation_screen)

        # Flag để timeout biết đã xử lý xong chưa
        self._init_done = False
        self._freeze_update_step("Khởi tạo managers")

        def _bg():
            try:
                self.auth_manager     = AuthManager()
                self.api_key_manager  = APIKeyManager()
                self.settings_manager = SettingsManager()
            except Exception as e:
                pass
                self._init_done = True
                self._freeze_stop()
                self._safe_after(0, self.on_auto_login_failed)
                return

            if not self.auth_manager.is_logged_in():
                pass
                self._init_done = True
                self._freeze_stop()
                self._safe_after(0, self.on_auto_login_failed)
                return

            username = getattr(self, 'auth_manager', None) and self.auth_manager.get_username() or ''
            password = self.auth_manager.user_data.get("password", "")
            self._safe_after(0, lambda: self._freeze_update_step(f"Xác thực tài khoản '{username}'"))

            if not username or not password:
                self.auth_manager.clear_auth(delete_history=False)
                self._init_done = True
                self._freeze_stop()
                self._safe_after(0, self.on_account_validation_failed,
                                  "Thông tin đăng nhập không đầy đủ")
                return

            success, message = self.validate_with_login(username, password)

            if not success:
                # Chỉ xóa credentials, GIỮ LẠI lịch sử chat
                # (người dùng có thể đã đổi mật khẩu trên web)
                self.auth_manager.clear_auth(delete_history=False)
                self._init_done = True
                self._freeze_stop()
                self._safe_after(0, self.on_account_validation_failed, message)
                return

            self._init_done = True
            # ✅ FIX: KHÔNG gọi _freeze_stop() ở đây — watchdog phải tiếp tục canh
            # _check_and_sync_then_start (check_ban + sync có thể treo).
            # _freeze_stop() sẽ được gọi trong initialize_app_finalize khi thực sự vào app.
            self._safe_after(0, self.on_auto_login_success)

        threading.Thread(target=_bg, daemon=True).start()

        # Timeout fallback 25 giây — chỉ kích hoạt nếu _bg chưa xử lý xong VÀ đang logged in
        def _timeout():
            if getattr(self, "_init_done", False):
                return  # Đã xử lý xong, bỏ qua
            if not hasattr(self, "auth_manager"):
                return  # Manager chưa init
            if not self.auth_manager.is_logged_in():
                return  # Không có tài khoản, không được vào app
            self._init_done = True
            def _check_ban_then_start():
                try:
                    # ✅ FIX: dung cache tranh _timeout() bi treo them 5s
                    ban_info = self.auth_manager.check_ban(use_cache=True)
                except Exception:
                    ban_info = {}
                if ban_info.get("is_banned"):
                    reason = ban_info.get("ban_reason") or "Vi pham dieu khoan su dung"
                    banned_at = ban_info.get("banned_at", "")
                    self._safe_after(0, lambda r=reason, b=banned_at: self._show_ban_screen_on_startup(r, b))
                else:
                    self._safe_after(0, self.on_auto_login_success)
            threading.Thread(target=_check_ban_then_start, daemon=True).start()

        self.after(15000, _timeout)  # ✅ FIX: tăng từ 12s lên 15s để _bg (timeout=9s) có đủ thời gian
    
    def validate_with_login(self, username: str, password: str) -> Tuple[bool, str]:
        """Validate account by attempting full login with username + password"""
        # ✅ FIX: Check cache TRƯỚC — nếu có cache hợp lệ, cho vào ngay không cần chờ server
        cached = self.auth_manager.load_auth_check()
        if cached and cached.get("verified"):
            # Có cache hợp lệ → validate server ngầm (không block UI)
            def _bg_validate():
                try:
                    resp = requests.post(
                        f"{KEYBOX_BASE_URL}/user.php",
                        json={"action": "login", "username": username, "password": password},
                        timeout=(3, 6),  # 3s connect, 6s read
                        allow_redirects=True,
                    )
                    data = resp.json() if resp.ok else {}
                    if data.get("success"):
                        user_info = data.get("user_info", {})
                        self.auth_manager.save_auth_check(True, user_info)
                        if self.auth_manager.user_data:
                            self.auth_manager.user_data["user_info"] = user_info
                            self.auth_manager.user_data["last_login"] = datetime.now().isoformat()
                            try:
                                DataPaths.write(DataPaths.auth_login_file(), self.auth_manager.user_data)
                            except Exception:
                                pass
                            try:
                                self.auth_manager.cache.clear()
                            except Exception:
                                pass
                    elif resp.ok and data and data.get("success") is False:
                        # ✅ FIX: Server xác nhận credentials sai (mật khẩu đổi) → xóa cache,
                        # lần khởi động sau sẽ yêu cầu đăng nhập lại
                        try:
                            self.auth_manager.save_auth_check(False, {})
                        except Exception:
                            pass
                except Exception:
                    pass  # Lỗi mạng → giữ cache cũ, không làm gì
            threading.Thread(target=_bg_validate, daemon=True).start()
            return True, "Using cached authentication"

        try:
            response = requests.post(
                f"{KEYBOX_BASE_URL}/user.php",
                json={"action": "login", "username": username, "password": password},
                timeout=(3, 6),  # ✅ FIX: 3s connect timeout + 6s read timeout (thay vì timeout=8 đơn)
                allow_redirects=True,
            )
            try:
                data = response.json()
            except Exception:
                data = {}
            if data.get("success"):
                user_info = data.get("user_info", {})
                if self.auth_manager.user_data:
                    self.auth_manager.user_data["user_info"] = user_info
                    self.auth_manager.user_data["last_login"] = datetime.now().isoformat()
                    # ✅ Ghi lại vào file để đồng bộ username/plan/email
                    try:
                        DataPaths.write(DataPaths.auth_login_file(), self.auth_manager.user_data)
                    except Exception:
                        pass
                    # ✅ Xóa cache cũ để UI lấy dữ liệu mới
                    try:
                        self.auth_manager.cache.clear()
                    except Exception:
                        pass
                # Lưu cache xác thực thành công
                self.auth_manager.save_auth_check(True, user_info)
                return True, "Account validated"
            if data:
                return False, "Tài khoản hoặc mật khẩu sai, hãy thử lại."
            # Server trả body rỗng — chỉ cho phép nếu đã có cache xác thực trước đó
            cached = self.auth_manager.load_auth_check()
            if cached and cached.get("verified"):
                return True, "Using cached authentication"
            return False, "Không thể xác thực tài khoản. Vui lòng đăng nhập lại."
        except (requests.exceptions.Timeout, requests.exceptions.ConnectionError):
            # Chỉ cho phép offline nếu đã xác thực thành công từ trước
            cached = self.auth_manager.load_auth_check()
            if cached and cached.get("verified"):
                return True, "Using cached authentication (offline)"
            return False, "Không có kết nối mạng và chưa có phiên đăng nhập hợp lệ."
        except Exception as e:
            cached = self.auth_manager.load_auth_check()
            if cached and cached.get("verified"):
                return True, f"Network error, using cache: {str(e)}"
            return False, "Lỗi xác thực. Vui lòng đăng nhập lại."
    
    def show_account_validation_screen(self):
        """Show beautiful full-screen loading during account validation"""
        self._show_window()
        
        for widget in self.winfo_children():
            widget.destroy()
        
        # Background
        bg = CTkFrame(self, fg_color=UITheme.BG)
        bg.pack(fill="both", expand=True)
        
        # Subtle bg canvas
        bg_canvas = tk.Canvas(bg, bg="#080b11", highlightthickness=0)
        bg_canvas.place(relx=0, rely=0, relwidth=1, relheight=1)
        bg_canvas.after(50, lambda: [
            bg_canvas.create_oval(-100, -100, 350, 350, fill="#041530", outline=""),
            bg_canvas.create_oval(bg_canvas.winfo_screenwidth()-300,
                                   bg_canvas.winfo_screenheight()-300,
                                   bg_canvas.winfo_screenwidth()+100,
                                   bg_canvas.winfo_screenheight()+100,
                                   fill="#08092a", outline="")
        ])
        
        # Shadow canvas nằm dưới card
        shadow_canvas_v = tk.Canvas(bg, bg="#080b11", highlightthickness=0, bd=0)
        shadow_canvas_v.place(relx=0.5, rely=0.5, anchor="center", width=400, height=300)
        shadow_canvas_v.after(10, lambda: add_shadow_on_canvas(shadow_canvas_v, 0, 0, 380, 280, radius=20))

        # Center card
        card = CTkFrame(bg, fg_color="#0e1928", corner_radius=20,
                        border_width=1, border_color="#1e3050",
                        width=380, height=280)
        card.place(relx=0.5, rely=0.5, anchor="center")
        card.pack_propagate(False)
        
        center = CTkFrame(card, fg_color="transparent")
        center.place(relx=0.5, rely=0.5, anchor="center")
        
        self.validation_status = CTkLabel(center,
                                           text=_t("LOADING_ACCOUNT"),
                                           font=ctk.CTkFont("Segoe UI", 16, "bold"),
                                           text_color=UITheme.TEXT)
        self.validation_status.pack(pady=(0, 10))
        
        username = getattr(self, 'auth_manager', None) and self.auth_manager.get_username() or ''
        uname_row = CTkFrame(center, fg_color="#131f30", corner_radius=8)
        uname_row.pack()
        CTkLabel(uname_row, text=f"  👤  {username}  ",
                 font=ctk.CTkFont("Segoe UI", 12),
                 text_color=UITheme.MUTED).pack(padx=8, pady=5)
        
        self._stop_animations = False  # reset flag trước khi tạo spinner mới
        spinner_v = SpinnerWidget(center, size=64,
                                   color=UITheme.ACCENT, thickness=6, speed=4,
                                   bg="#0e1928")
        spinner_v.pack(pady=(16, 0))
        spinner_v.start()
        self._validation_spinner = spinner_v  # lưu ref để dừng sau
        
        self.update()
    
    def animate_validation_icon(self):
        pass  # removed — icon da bi bo
    
    def _stop_all_validation_animations(self):
        """Dừng spinner và animations trước khi destroy widget"""
        self._stop_animations = True  # dừng _animate_particles
        try:
            if hasattr(self, '_validation_spinner') and self._validation_spinner:
                self._validation_spinner.stop()
                self._validation_spinner = None
        except Exception:
            pass
        try:
            if hasattr(self, '_canvas_ref') and self._canvas_ref:
                self._canvas_ref = None
        except Exception:
            pass

    def on_account_validation_failed(self, error_message: str):
        """Handle failed account validation - show error and go to login"""
        try:
            # ── Dừng tất cả animations trước ──────────────────────
            self._stop_all_validation_animations()

            # ── Xóa validation screen ──────────────────────────────
            for widget in self.winfo_children():
                try:
                    widget.destroy()
                except Exception:
                    pass

            # ── Hiện error screen ──────────────────────────────────
            error_frame = CTkFrame(self, fg_color="#0a0c14")
            error_frame.pack(fill="both", expand=True)

            center = CTkFrame(error_frame, fg_color="transparent")
            center.place(relx=0.5, rely=0.5, anchor="center")
        
            # Error icon - large
            CTkLabel(
                center,
                text="🔑",
                font=ctk.CTkFont("Segoe UI", 80),
                text_color="#ef4444",
            ).pack(pady=(0, 20))
            
            # Error title
            CTkLabel(
                center,
                text=_t("LOGIN_FAILED"),
                font=ctk.CTkFont("Segoe UI", 24, "bold"),
                text_color="#ffffff",
            ).pack(pady=(0, 12))
            
            # Error message
            CTkLabel(
                center,
                text=error_message,
                font=ctk.CTkFont("Segoe UI", 14),
                text_color="#9ca3af",
                wraplength=460,
                justify="center"
            ).pack(pady=(0, 8))

            # Hint cho trường hợp đổi mật khẩu
            CTkLabel(
                center,
                text="Nếu bạn vừa đổi mật khẩu trên web, hãy đăng nhập lại.",
                font=ctk.CTkFont("Segoe UI", 12),
                text_color="#6b7280",
                wraplength=420,
                justify="center"
            ).pack(pady=(0, 28))
            
            # Countdown label
            self.redirect_countdown = 3
            self.countdown_label = CTkLabel(
                center,
                text=f"Chuyển về đăng nhập sau {self.redirect_countdown} giây...",
                font=ctk.CTkFont("Segoe UI", 12),
                text_color="#4b5563",
            )
            self.countdown_label.pack()

            # Nút đăng nhập ngay
            CTkButton(
                center,
                text="Đăng nhập ngay",
                width=180,
                height=36,
                corner_radius=8,
                font=ctk.CTkFont("Segoe UI", 13, "bold"),
                command=self.redirect_to_login,
            ).pack(pady=(14, 0))
            
            self.update_idletasks()
            # Start countdown
            self.after(1000, self.update_countdown)

        except Exception as e:
            # Fallback: bỏ qua render lỗi, vào thẳng login
            print(f"[on_account_validation_failed] render error: {e}")
            self.after(100, self.redirect_to_login)
    
    def update_countdown(self):
        """Update countdown timer"""
        try:
            if not hasattr(self, 'countdown_label') or not self.countdown_label.winfo_exists():
                return
        except Exception:
            return
        if self.redirect_countdown > 0:
            try:
                self.countdown_label.configure(
                    text=f"Chuyển về đăng nhập sau {self.redirect_countdown} giây..."
                )
            except Exception:
                return
            self.redirect_countdown -= 1
            self.after(1000, self.update_countdown)
        else:
            self.redirect_to_login()
    
    def redirect_to_login(self):
        """Redirect to login screen after validation failure"""
        self._stop_all_validation_animations()
        for widget in self.winfo_children():
            try:
                widget.destroy()
            except Exception:
                pass
        self.withdraw()
        self.after(50, self.show_login)
    
    def on_auto_login_success(self):
        """Handle successful auto-login - kiểm tra & đồng bộ rồi mới vào app"""
        self.after(0, self._check_and_sync_then_start)

    def on_auto_login_failed(self):
        """Handle failed auto-login - không có session.dat hoặc token hết hạn"""
        self._freeze_stop()  # Không cần watchdog khi chưa đăng nhập
        self.after(0, self.show_login)

    def _check_and_sync_then_start(self):
        """
        Flow sau khi xác thực tài khoản thành công (auto-login):
        1. Khởi tạo memory từ đĩa
        2. Đếm local sessions vs server sessions
        3. Nếu local < server → kéo phần thiếu từ server
        4. Vào app
        Tất cả chạy trong background thread, UI hiện progress.
        """
        # Reset guard để có thể gọi initialize_app_finalize bình thường
        self._app_finalize_called = False

        # Cập nhật label validation screen
        self._set_validation_status("🔄 Đang kiểm tra dữ liệu...")
        self._freeze_update_step("Đồng bộ dữ liệu")

        self._autologin_sync_done = False
        def _watchdog2():
            if not self._autologin_sync_done:
                self._autologin_sync_done = True
                self._safe_after(0, self.initialize_app_finalize)
        self.after(10000, _watchdog2)  # ✅ FIX: tăng từ 5s lên 10s, tránh race với server x10.mx chậm

        def _bg():
            try:
                self.memory               = ConversationMemory(self.auth_manager)
                self.token_manager        = TokenManager(self.auth_manager)
                self.file_manager         = FileManager()
                self.web_search_engine    = WebSearchEngine()
                self.search_limit_manager = SearchLimitManager(self.auth_manager)
            except Exception as e:
                import traceback
                traceback.print_exc()
                if not self._autologin_sync_done:
                    self._autologin_sync_done = True
                    self._safe_after(0, self.initialize_app_finalize)
                return

            # Kiểm tra ban TRƯỚC khi vào app
            # ✅ FIX: dùng use_cache=True để tránh block thread thêm 5s
            # Ban realtime sẽ được _start_periodic_ban_check canh sau khi app mở
            try:
                ban_info_pre = self.auth_manager.check_ban(use_cache=True)
            except Exception:
                ban_info_pre = {}

            if not self._autologin_sync_done:
                self._autologin_sync_done = True
                if ban_info_pre.get("is_banned"):
                    _reason = ban_info_pre.get("ban_reason") or "Vi phạm điều khoản sử dụng"
                    _bat = ban_info_pre.get("banned_at", "")
                    self._safe_after(0, lambda r=_reason, b=_bat: self._show_ban_screen_on_startup(r, b))
                else:
                    # Vào app ngay — sync sẽ chạy ngầm sau khi app đã mở
                    self._safe_after(0, self.initialize_app_finalize)

            # Deferred background sync sau 3 giây
            def _deferred_sync():
                try:
                    def _prog(msg):
                        print(f"[SYNC] {msg}")
                    u = self.memory.auth_manager.get_username()
                    print(f"[SYNC] Bắt đầu đồng bộ cho user: {u}")
                    print(f"[SYNC] Data path: {DataPaths.ROOT}")

                    # Đọc local IDs
                    local_ids = set()
                    if u:
                        idx_path = DataPaths.sessions_index_file(u)
                        print(f"[SYNC] Index file: {idx_path}")
                        print(f"[SYNC] Index file tồn tại: {os.path.exists(idx_path)}")
                        if os.path.exists(idx_path):
                            try:
                                d = DataPaths.read(idx_path)
                                local_ids = {s["id"] for s in d.get("sessions", []) if s.get("id")}
                                print(f"[SYNC] Local sessions: {len(local_ids)}")
                            except Exception as e:
                                print(f"[SYNC] Lỗi đọc index: {e}")

                    # Push local → server nếu có data local
                    if local_ids:
                        print(f"[SYNC] Đang push {len(local_ids)} sessions lên server...")
                        self.memory.push_missing_to_server(on_progress=_prog)

                    # Pull server → local: LUÔN pull (kể cả khi local rỗng)
                    print("[SYNC] Đang pull từ server...")
                    ok, msg = self.memory.pull_all_from_server(on_progress=_prog)
                    print(f"[SYNC] Pull kết quả: ok={ok}, msg={msg}")
                    print(f"[SYNC] Số sessions sau pull: {len(self.memory.chat_sessions)}")
                    # Luôn refresh sidebar dù ok hay không
                    self._safe_after(0, self.load_sidebar_history)
                except Exception as e:
                    import traceback
                    print(f"[SYNC] LỖI: {e}")
                    traceback.print_exc()
                    self._safe_after(0, self.load_sidebar_history)
            threading.Timer(3.0, _deferred_sync).start()

        threading.Thread(target=_bg, daemon=True).start()

    def _set_validation_status(self, text: str):
        """Cập nhật label trên màn hình validation (thread-safe)"""
        try:
            if hasattr(self, "validation_status") and self.validation_status.winfo_exists():
                self.validation_status.configure(text=text)
        except Exception:
            pass

    def _close_settings_window(self):
        """Đóng cửa sổ cài đặt nếu đang mở."""
        try:
            for widget in self.winfo_children():
                if isinstance(widget, ctk.CTkToplevel):
                    try:
                        widget.destroy()
                    except Exception:
                        pass
        except Exception:
            pass

    def _rebuild_ui_for_theme(self):
        """Rebuild toàn bộ giao diện sau khi đổi theme màu."""
        try:
            # Đóng settings nếu còn mở
            self._close_settings_window()
            # Xóa toàn bộ widget
            for widget in self.winfo_children():
                try:
                    widget.destroy()
                except Exception:
                    pass
            # Cập nhật màu nền cửa sổ
            self.configure(fg_color=UITheme.BG)
            # Rebuild
            self.initialize_ui_vars()
            self._show_window()
            self.create_main_ui()
        except Exception as e:
            pass

    def initialize_app_finalize(self):
        """Dọn UI cũ, tạo main UI — gọi sau khi sync xong"""
        # Guard chống gọi 2 lần từ watchdog _watchdog2 và _bg
        if getattr(self, '_app_finalize_called', False):
            return
        self._app_finalize_called = True

        self._freeze_stop()  # Khởi động thành công, tắt watchdog

        # ── Kiểm tra ban NGAY TRƯỚC khi hiện giao diện chính ──
        def _pre_launch_ban_check():
            try:
                ban_info = self.auth_manager.check_ban(use_cache=True)
            except Exception:
                ban_info = {}
            if ban_info.get("is_banned"):
                reason = ban_info.get("ban_reason") or "Vi phạm điều khoản sử dụng"
                banned_at = ban_info.get("banned_at", "")
                self._safe_after(0, lambda r=reason, b=banned_at: self._show_ban_screen_on_startup(r, b))
                return
            self._safe_after(0, _launch_main_ui)

        def _launch_main_ui():
            try:
                for widget in self.winfo_children():
                    try:
                        widget.destroy()
                    except Exception:
                        pass
                self.initialize_ui_vars()
                self._show_window()
                self.create_main_ui()
                # Bắt đầu check ban định kỳ sau khi đã vào app
                self._start_periodic_ban_check()
                self._start_auto_sync()
                # Refresh sidebar sau khi UI render xong
                self.after(500, self.load_sidebar_history)
                # ✅ Refresh pro status + user_info ngầm sau 1s để badge/tên hiển thị đúng
                def _refresh_user_after_launch():
                    try:
                        self.auth_manager.cache.clear()
                        pro_status = self.auth_manager.check_pro_status()
                        user_info = self.auth_manager.get_user_info() or {}
                        # Lưu lại vào session.dat để đồng bộ
                        if self.auth_manager.user_data:
                            self.auth_manager.user_data["user_info"] = user_info
                            try:
                                DataPaths.write(DataPaths.auth_login_file(), self.auth_manager.user_data)
                            except Exception:
                                pass
                    except Exception:
                        pass
                threading.Timer(1.5, _refresh_user_after_launch).start()
            except Exception as e:
                import traceback
                traceback.print_exc()
                try:
                    messagebox.showerror("Lỗi khởi động", f"Không thể khởi động:\n{e}\n\nVui lòng khởi động lại.")
                except Exception:
                    pass
                try:
                    self.destroy()
                except Exception:
                    pass

        import threading as _t
        _t.Thread(target=_pre_launch_ban_check, daemon=True).start()

    def _start_periodic_ban_check(self):
        """Check ban mỗi 2 giây liên tục — kick user ngay khi bị ban"""
        BAN_CHECK_INTERVAL_MS = 3000  # 3 giây mỗi lần check sau đó
        self._ban_check_running = True

        def _do_check():
            if not getattr(self, '_ban_check_running', False):
                return  # Đã dừng (logout/destroy)

            def _bg():
                try:
                    ban_info = self.auth_manager.check_ban(use_cache=False)
                    if ban_info.get("is_banned"):
                        reason = ban_info.get("ban_reason") or "Vi phạm điều khoản sử dụng"
                        self._ban_check_running = False
                        banned_at = ban_info.get("banned_at", "")
                        self._safe_after(0, lambda r=reason, b=banned_at: self._show_ban_screen_on_startup(r, b))
                        return  # Dừng hẳn
                except Exception as e:
                    pass
                # Schedule lần check tiếp theo sau 2 giây
                self._safe_after(BAN_CHECK_INTERVAL_MS, _do_check)
            threading.Thread(target=_bg, daemon=True).start()

        # Bắt đầu check ngay (300ms) sau khi UI load xong
        self.after(300, _do_check)

    def _start_auto_sync(self):
        """Tự động đồng bộ lịch sử chat từ server mỗi 2 giây — silent, không toast"""
        AUTO_SYNC_INTERVAL_MS = 2000  # 2 giây
        self._auto_sync_running = True

        def _do_sync():
            if not getattr(self, '_auto_sync_running', False):
                return

            # Nếu đang stream / đang xử lý AI thì bỏ qua lần này
            if getattr(self, 'is_streaming', False):
                self._safe_after(AUTO_SYNC_INTERVAL_MS, _do_sync)
                return

            def _bg():
                try:
                    if not hasattr(self, 'memory') or self.memory is None:
                        return
                    u, p = self.memory._credentials()
                    if not u or not p:
                        return

                    # Lấy danh sách sessions từ server
                    resp = requests.post(
                        DONGBO_URL,
                        json={"action": "get_all_sessions", "username": u, "password": p},
                        timeout=(3, 6),  # ✅ FIX: tuple timeout
                    )
                    if resp.status_code != 200:
                        return
                    rdata = resp.json()
                    if not rdata.get("success"):
                        return
                    remote_sessions = rdata.get("sessions", [])
                    if not remote_sessions:
                        return

                    existing_map = {s.id: s for s in self.memory.chat_sessions}
                    new_remote = [s for s in remote_sessions if s["id"] not in existing_map]
                    stale_remote = [
                        s for s in remote_sessions
                        if s["id"] in existing_map
                        and s.get("message_count", 0) > existing_map[s["id"]].message_count
                    ]

                    changed = False

                    # Thêm session mới
                    if new_remote:
                        new_objs = [
                            ChatSession(
                                id=s["id"],
                                title=s["title"],
                                timestamp=s["timestamp"],
                                message_count=s.get("message_count", 0),
                                session_type=SessionType(s.get("type", "general")),
                                starred=s.get("starred", False),
                                tags=s.get("tags", [])
                            )
                            for s in new_remote
                        ]
                        self.memory.chat_sessions = new_objs + self.memory.chat_sessions
                        changed = True

                    # Cập nhật message_count cho session cũ
                    for s in stale_remote:
                        local_s = existing_map.get(s["id"])
                        if local_s:
                            local_s.message_count = s.get("message_count", 0)
                            changed = True

                    # Tải nội dung session mới + stale
                    sessions_to_dl = [
                        s for s in self.memory.chat_sessions
                        if s.id in {x["id"] for x in new_remote + stale_remote}
                    ]
                    for sess in sessions_to_dl:
                        try:
                            r2 = requests.post(
                                DONGBO_URL,
                                json={
                                    "action": "get_session_data",
                                    "username": u,
                                    "password": p,
                                    "session_id": sess.id,
                                },
                                timeout=(3, 6),  # ✅ FIX: tuple timeout
                            )
                            if r2.status_code == 200:
                                d2 = r2.json()
                                if d2.get("success"):
                                    chat_data = d2.get("data", {})
                                    chat_data["owner"] = u
                                    DataPaths.write(DataPaths.chat_file(u, sess.id), chat_data)
                                    self.memory.all_sessions_data[sess.id] = chat_data
                        except Exception:
                            pass

                    # Lưu index xuống đĩa nếu có thay đổi
                    if changed:
                        try:
                            DataPaths.write(
                                DataPaths.sessions_index_file(u),
                                {
                                    "owner": u,
                                    "sessions": [s.to_dict() for s in self.memory.chat_sessions],
                                    "last_session_id": None,
                                    "preferences": self.memory.user_preferences,
                                    "last_updated": datetime.now().isoformat(),
                                }
                            )
                        except Exception:
                            pass
                        # Refresh sidebar trên main thread
                        self._safe_after(0, self.load_sidebar_history)

                        # Nếu session đang xem nằm trong danh sách vừa cập nhật → re-render
                        current_id = getattr(self.memory, 'current_session_id', None)
                        updated_ids = {x["id"] for x in new_remote + stale_remote}
                        if current_id and current_id in updated_ids and not getattr(self, 'is_streaming', False):
                            # Buộc load lại từ đĩa (bỏ qua guard "đang active")
                            def _reload_current():
                                try:
                                    self.memory.force_reload_session_data(current_id)
                                    self.display_loaded_session()
                                except Exception:
                                    pass
                            self._safe_after(0, _reload_current)

                except Exception:
                    pass
                finally:
                    if getattr(self, '_auto_sync_running', False):
                        self._safe_after(AUTO_SYNC_INTERVAL_MS, _do_sync)

            threading.Thread(target=_bg, daemon=True).start()

        # Bắt đầu sau 1.5 giây để sync nhanh sau khi app mở
        self.after(1500, _do_sync)

    def initialize_app(self):
        """Initialize application components (dùng cho các path khác)"""
        try:
            for widget in self.winfo_children():
                try:
                    widget.destroy()
                except Exception:
                    pass
            if not hasattr(self, "memory") or self.memory is None:
                self.memory               = ConversationMemory(self.auth_manager)
                self.token_manager        = TokenManager(self.auth_manager)
                self.file_manager         = FileManager()
                self.web_search_engine    = WebSearchEngine()
                self.search_limit_manager = SearchLimitManager(self.auth_manager)
            self.initialize_ui_vars()
            self._show_window()
            self.create_main_ui()
        except Exception as e:
            import traceback
            traceback.print_exc()
            try:
                messagebox.showerror("Lỗi khởi động", f"Không thể khởi động ứng dụng:\n{str(e)}\n\nVui lòng khởi động lại.")
            except Exception:
                pass
            try:
                self.destroy()
            except Exception:
                pass
    
    def initialize_ui_vars(self):
        """Initialize UI variables"""
        self.welcome_frame = None
        self.current_progress_frame = None
        self.streaming_frame = None
        self.streaming_message = None
        self.last_bot_message_frame = None
        self.last_bot_message_frames = []  # List các MessageFrame của bot message cuối cùng
        self.file_area = None
        self.file_attachments = []
        self.pending_attachments = []   # [{type, name, file_info}] — chờ gửi cùng tin nhắn
        self.sidebar_visible = True
        self.is_streaming = False  # Biến để theo dõi trạng thái streaming
        self._is_showing_welcome = False  # Flag cho language refresh
        # Auto-detect Pro user và set UI mode tương ứng
        self.ui_mode = "pro" if self.is_pro_user() else "free"
    
    # ── Danh sách tài khoản admin mặc định ──────────────────────────
    ADMIN_USERS: list = ["anh14082012"]

    def is_admin_user(self) -> bool:
        """Kiểm tra tài khoản hiện tại có phải admin không."""
        try:
            username = self.auth_manager.get_username() if hasattr(self, 'auth_manager') else ""
            return username.lower() in [u.lower() for u in self.ADMIN_USERS]
        except Exception:
            return False

    def is_pro_user(self) -> bool:
        """
        Check if current user is Pro using server API
        Fallback to local check if API fails
        Admin users luôn được coi là Pro.
        """
        try:
            if not hasattr(self, 'auth_manager'):
                return False

            # Admin luôn là Pro
            if self.is_admin_user():
                return True

            # Thử check qua API server trước
            try:
                pro_status = self.auth_manager.check_pro_status()
                if pro_status.get('success'):
                    return pro_status.get('is_pro', False)
            except Exception as e:
                pass
            
            # Fallback: Check local user_info
            user_info = self.auth_manager.get_user_info()
            if user_info:
                return user_info.get("is_pro", False) or user_info.get("plan", "").lower() == "pro"
            
            return False
        except Exception as e:
            pass
            return False
    
    def _switch_ui_mode(self, target: str):
        """Chuyển giao diện Thường ⇄ Pro với hiệu ứng fade mượt mà"""
        if target == "pro" and not self.is_pro_user():
            # Hiện popup yêu cầu nâng cấp
            self._show_upgrade_prompt()
            return
        if self.ui_mode == target:
            return   # Đang ở mode này rồi
        
        # Lưu mode cũ
        old_mode = self.ui_mode
        self.ui_mode = target
        
        # Hiệu ứng fade out -> fade in
        self._animate_mode_switch(old_mode, target)
    
    def _animate_mode_switch(self, old_mode: str, new_mode: str):
        """Tạo hiệu ứng fade mượt mà khi chuyển mode"""
        # Lấy welcome container
        if not hasattr(self, 'welcome_container') or not self.welcome_container:
            self.show_welcome_screen()
            return
        
        # Fade out (opacity giảm dần)
        steps = 10
        delay = 20  # ms
        
        def _fade_out(step=0):
            if step < steps:
                # Giảm opacity bằng cách làm mờ màu
                alpha = 1.0 - (step / steps)
                # Không thể thay đổi alpha trực tiếp trong CTk, nên dùng hiệu ứng scale nhẹ
                self.after(delay, lambda: _fade_out(step + 1))
            else:
                # Sau khi fade out xong, load nội dung mới
                self.show_welcome_screen()
                _fade_in()
        
        def _fade_in(step=0):
            if step < steps:
                # Tăng opacity dần
                self.after(delay, lambda: _fade_in(step + 1))
        
        # Bắt đầu animation
        _fade_out()
        
        # Đồng thời animate các nút toggle
        self._animate_toggle_buttons(new_mode)

    def toggle_ui_mode(self):
        """Legacy — chuyển hướng sang _switch_ui_mode"""
        target = "pro" if self.ui_mode == "free" else "free"
        self._switch_ui_mode(target)
    
    def _animate_toggle_buttons(self, new_mode: str):
        """Cập nhật plan_badge khi trạng thái Pro thay đổi (không còn toggle buttons)"""
        try:
            badge = getattr(self, 'plan_badge', None)
            if not badge or not badge.winfo_exists():
                return
            is_pro = (new_mode == "pro") and self.is_pro_user()
            if is_pro:
                # Nếu đang là CTkButton (nút nâng cấp) thì đổi sang CTkFrame badge Pro
                badge.configure(
                    fg_color=UITheme.ACCENT,
                    text="✦ Pro",
                    text_color="#ffffff",
                    hover_color=UITheme.ACCENT_HOVER,
                    command=lambda: None,
                    cursor="",
                )
            else:
                badge.configure(
                    fg_color="#f59e0b",
                    text="⚡ Nâng cấp",
                    text_color="#1a1a1a",
                    hover_color="#d97706",
                    command=lambda: webbrowser.open(SHOP_URL),
                    cursor="hand2",
                )
        except Exception:
            pass
    
    def _interpolate_color(self, color1: str, color2: str, progress: float) -> str:
        """Interpolate giữa 2 màu"""
        if color1 == "transparent" or color2 == "transparent":
            return color2 if progress > 0.5 else color1
        
        try:
            # Parse hex colors
            c1 = color1.lstrip('#')
            c2 = color2.lstrip('#')
            
            r1, g1, b1 = int(c1[0:2], 16), int(c1[2:4], 16), int(c1[4:6], 16)
            r2, g2, b2 = int(c2[0:2], 16), int(c2[2:4], 16), int(c2[4:6], 16)
            
            r = int(r1 + (r2 - r1) * progress)
            g = int(g1 + (g2 - g1) * progress)
            b = int(b1 + (b2 - b1) * progress)
            
            return f"#{r:02x}{g:02x}{b:02x}"
        except:
            return color2 if progress > 0.5 else color1

    def _show_upgrade_prompt(self):
        """Popup nhắc nâng cấp Pro"""
        popup = tk.Toplevel(self)
        popup.title("")
        popup.geometry("340x180")
        popup.resizable(False, False)
        popup.configure(bg=UITheme.BG)
        popup.attributes("-topmost", True)
        # Canh giữa
        popup.update_idletasks()
        x = self.winfo_x() + (self.winfo_width()  - 340) // 2
        y = self.winfo_y() + (self.winfo_height() - 180) // 2
        popup.geometry(f"340x180+{x}+{y}")

        frame = CTkFrame(popup, fg_color=UITheme.SURFACE, corner_radius=16)
        frame.pack(fill="both", expand=True, padx=2, pady=2)

        CTkLabel(frame, text="✨ Tính năng Pro",
                 font=ctk.CTkFont("Segoe UI", 15, "bold"),
                 text_color=UITheme.TEXT).pack(pady=(20, 6))
        CTkLabel(frame,
                 text="Pro cần nâng cấp lên Pro để dùng giao diện Pro\nvà tìm kiếm web không giới hạn!\n Hãy truy cập link để kích hoạt tài khoản!",
                 font=ctk.CTkFont("Segoe UI", 11),
                 text_color=UITheme.MUTED,
                 justify="center").pack(pady=(0, 16))
        btn_row = CTkFrame(frame, fg_color="transparent")
        btn_row.pack(pady=(0, 4))
        CTkButton(btn_row, text=" Nâng cấp Pro", width=130, height=32,
                  fg_color=UITheme.ACCENT,
                  hover_color=UITheme.ACCENT_HOVER,
                  text_color="#ffffff",
                  corner_radius=10,
                  command=lambda: (popup.destroy(), webbrowser.open(SHOP_URL))
                  ).pack(side="left", padx=(0, 8))
        CTkButton(btn_row, text=_t("BTN_CLOSE"), width=80, height=32,
                  fg_color=UITheme.SURFACE_ALT,
                  hover_color=UITheme.SURFACE_SOFT,
                  text_color=UITheme.TEXT,
                  corner_radius=10,
                  command=popup.destroy).pack(side="left")
    
    def show_no_network_screen(self):
        """Show no network connection screen"""
        frame = CTkFrame(self, fg_color=UITheme.BG)
        frame.pack(fill="both", expand=True)
        
        CTkLabel(
            frame,
            text="🌐 Mất kết nối mạng",
            font=ctk.CTkFont("Segoe UI", 26, "bold"),
            text_color=UITheme.DANGER,
        ).pack(expand=True, pady=(0, 18))
        
        CTkLabel(
            frame,
            text=_t("NET_ERROR"),
            font=ctk.CTkFont("Segoe UI", 13),
            text_color=UITheme.MUTED,
            justify="center",
        ).pack(expand=True)
        
        CTkButton(
            frame,
            text="🔄 Chạy lại ứng dụng",
            font=ctk.CTkFont("Segoe UI", 13, "bold"),
            height=50,
            width=220,
            fg_color=UITheme.ACCENT,
            hover_color=UITheme.ACCENT_HOVER,
            command=self.restart_app,
        ).pack(expand=True, pady=(18, 0))
    
    def restart_app(self):
        """Restart application — dùng spawn process mới thay vì nested mainloop"""
        self._freeze_exec_restart()
    
    def show_login(self):
        """Ẩn cửa sổ chính, hiện LoginWindow dạng Toplevel"""
        # Xóa toàn bộ UI cũ trong cửa sổ chính
        for widget in self.winfo_children():
            try:
                widget.destroy()
            except Exception:
                pass
        self.withdraw()  # Ẩn cửa sổ chính
        login = LoginWindow(self, self.auth_manager, self.on_login_success)
        # Không gọi mainloop() — dùng mainloop của cửa sổ chính
    
    def on_login_success(self):
        """Handle successful login (sau khi user nhập tay username/password)"""
        # Reset các guard để flow login thủ công chạy sạch
        self._finalize_initialization_called = False
        self._app_finalize_called = False
        self.after(0, self.sync_and_initialize)

    def sync_and_initialize(self):
        """
        Sau khi login thủ công thành công:
        1. Khởi tạo memory
        2. Đếm local vs server
        3. Nếu local < server → kéo toàn bộ từ dongbo.php
        4. Tạo UI
        """
        self.after(0, self.show_account_validation_screen)

        # Reset guard của finalize_initialization để có thể gọi lại sau login thủ công
        self._finalize_initialization_called = False

        # ⏱ Watchdog: nếu sau 8 giây vẫn chưa vào app thì tự động finalize
        self._sync_done = False
        def _watchdog():
            if not self._sync_done:
                self._sync_done = True  # đánh dấu để _bg không gọi thêm lần nữa
                self._safe_after(0, self.finalize_initialization)
        self.after(20000, _watchdog)

        def _bg():
            try:
                self.memory               = ConversationMemory(self.auth_manager)
                self.token_manager        = TokenManager(self.auth_manager)
                self.file_manager         = FileManager()
                self.web_search_engine    = WebSearchEngine()
                self.search_limit_manager = SearchLimitManager(self.auth_manager)
            except Exception as e:
                import traceback
                traceback.print_exc()
                if not self._sync_done:
                    self._sync_done = True
                    self._safe_after(0, self.finalize_initialization)
                return

            def _prog(msg):
                self._safe_after(0, lambda m=msg: self._set_validation_status(m))

            u = self.memory.auth_manager.get_username()
            print(f"[SYNC2] user={u}, ROOT={DataPaths.ROOT}")

            # Đọc local IDs
            local_ids = set()
            if u:
                idx_path = DataPaths.sessions_index_file(u)
                print(f"[SYNC2] index={idx_path}, exists={os.path.exists(idx_path)}")
                if os.path.exists(idx_path):
                    try:
                        d = DataPaths.read(idx_path)
                        local_ids = {s["id"] for s in d.get("sessions", []) if s.get("id")}
                        print(f"[SYNC2] local sessions: {len(local_ids)}")
                    except Exception as e:
                        print(f"[SYNC2] lỗi đọc index: {e}")

            # Push local → server nếu có data local
            if local_ids:
                self.memory.push_missing_to_server(on_progress=_prog)

            # Pull server → local: LUÔN pull để đảm bảo đồng bộ đầy đủ
            print("[SYNC2] Đang pull từ server...")
            ok2, msg2 = self.memory.pull_all_from_server(on_progress=_prog)
            print(f"[SYNC2] Pull kết quả: ok={ok2}, msg={msg2}, sessions={len(self.memory.chat_sessions)}")

            if not self._sync_done:
                self._sync_done = True
                self._safe_after(0, self.finalize_initialization)

        threading.Thread(target=_bg, daemon=True).start()
        self.after(3000, self.check_for_update)

    def finalize_initialization(self):
        """Finalize app initialization after sync — đảm bảo memory luôn có"""
        # Guard chống gọi 2 lần (watchdog + normal path)
        if getattr(self, '_finalize_initialization_called', False):
            return
        self._finalize_initialization_called = True
        self._freeze_stop()  # ✅ FIX: tắt watchdog ngay khi bắt đầu finalize

        def _do_finalize():
            try:
                if not hasattr(self, "memory") or self.memory is None:
                    self.memory               = ConversationMemory(self.auth_manager)
                    self.token_manager        = TokenManager(self.auth_manager)
                    self.file_manager         = FileManager()
                    self.web_search_engine    = WebSearchEngine()
                    self.search_limit_manager = SearchLimitManager(self.auth_manager)

                for widget in self.winfo_children():
                    try:
                        widget.destroy()
                    except Exception:
                        pass
                self.initialize_ui_vars()
                self._show_window()
                self.create_main_ui()
                self._start_periodic_ban_check()
                # Bắt đầu auto sync ngay sau khi UI ready
                self._start_auto_sync()
                # Refresh sidebar ngay sau khi UI render xong (500ms)
                self.after(500, self.load_sidebar_history)
            except Exception as e:
                import traceback
                traceback.print_exc()
                try:
                    messagebox.showerror("Lỗi khởi động", f"Không thể khởi động ứng dụng:\n{str(e)}\n\nVui lòng khởi động lại.")
                except Exception:
                    pass
                try:
                    self.destroy()
                except Exception:
                    pass

        # ── Kiểm tra ban TRƯỚC KHI vào app ──
        def _ban_check_then_finalize():
            try:
                ban_info = self.auth_manager.check_ban(use_cache=False)
            except Exception:
                ban_info = {}
            if ban_info.get("is_banned"):
                _r = ban_info.get("ban_reason") or "Vi phạm điều khoản sử dụng"
                _b = ban_info.get("banned_at", "")
                self._safe_after(0, lambda r=_r, b=_b: self._show_ban_screen_on_startup(r, b))
            else:
                self._safe_after(0, _do_finalize)

        import threading as _t2
        _t2.Thread(target=_ban_check_then_finalize, daemon=True).start()
    
    def check_for_update(self):
        """Kiểm tra cập nhật mới từ server (chạy nền, không chặn UI)"""
        def _check():
            try:
                resp = requests.get(
                    UPDATE_URL,
                    params={"version": CURRENT_VERSION},
                    timeout=(3, 6),  # ✅ FIX: tuple timeout
                )
                data = resp.json()
                if data.get("has_update") and data.get("success"):
                    self.after(0, lambda: self._show_update_popup(data))
            except Exception as e:
                pass
        threading.Thread(target=_check, daemon=True).start()

    def _show_update_popup(self, data: dict):
        """Hiện popup thông báo có bản cập nhật mới"""
        latest  = data.get("latest_version", "?")
        dl_url  = data.get("download_url", "")
        log     = data.get("changelog", "").strip()
        forced  = data.get("force_update", False)

        popup = ctk.CTkToplevel(self)
        popup.title("🚀 Cập nhật mới")
        popup.geometry("460x300")
        popup.resizable(False, False)
        popup.configure(fg_color=UITheme.BG)
        popup.grab_set()
        popup.lift()
        try:
            popup.iconbitmap("")
        except Exception:
            pass

        # Căn giữa màn hình
        popup.update_idletasks()
        sw = popup.winfo_screenwidth()
        sh = popup.winfo_screenheight()
        x = (sw - 460) // 2
        y = (sh - 300) // 2
        popup.geometry(f"460x300+{x}+{y}")

        # Header
        hdr = ctk.CTkFrame(popup, fg_color=UITheme.ACCENT, corner_radius=0, height=52)
        hdr.pack(fill="x")
        hdr.pack_propagate(False)
        ctk.CTkLabel(
            hdr,
            text=f"🚀  Gromgpt Enhanced v{latest} đã ra mắt!",
            font=ctk.CTkFont("Segoe UI", 14, "bold"),
            text_color="white",
        ).pack(side="left", padx=18, pady=14)

        # Body
        body = ctk.CTkFrame(popup, fg_color="transparent")
        body.pack(fill="both", expand=True, padx=24, pady=(16, 0))

        ctk.CTkLabel(
            body,
            text=f"Phiên bản hiện tại: v{CURRENT_VERSION}  →  Mới nhất: v{latest}",
            font=ctk.CTkFont("Segoe UI", 12),
            text_color=UITheme.MUTED,
            anchor="w",
        ).pack(anchor="w")

        if log:
            ctk.CTkLabel(
                body,
                text="📋 Thay đổi:",
                font=ctk.CTkFont("Segoe UI", 11, "bold"),
                text_color=UITheme.TEXT,
                anchor="w",
            ).pack(anchor="w", pady=(10, 2))
            ctk.CTkLabel(
                body,
                text=log,
                font=ctk.CTkFont("Segoe UI", 11),
                text_color=UITheme.MUTED,
                anchor="w",
                justify="left",
                wraplength=400,
            ).pack(anchor="w")

        # Buttons
        btn_row = ctk.CTkFrame(popup, fg_color="transparent")
        btn_row.pack(fill="x", padx=24, pady=(12, 18))

        def _download():
            if dl_url:
                webbrowser.open(dl_url)
            popup.destroy()

        ctk.CTkButton(
            btn_row,
            text="⬇  Tải về ngay",
            width=160, height=36,
            font=ctk.CTkFont("Segoe UI", 12, "bold"),
            fg_color=UITheme.ACCENT,
            hover_color=UITheme.ACCENT_HOVER,
            text_color="white",
            corner_radius=10,
            command=_download,
        ).pack(side="left")

        if not forced:
            ctk.CTkButton(
                btn_row,
                text=_t("BTN_LATER"),
                width=100, height=36,
                font=ctk.CTkFont("Segoe UI", 12),
                fg_color=UITheme.SURFACE_ALT,
                hover_color=UITheme.BORDER,
                text_color=UITheme.MUTED,
                corner_radius=10,
                command=popup.destroy,
            ).pack(side="left", padx=(10, 0))
        else:
            popup.protocol("WM_DELETE_WINDOW", lambda: None)  # Khoá X nếu forced

    def _show_ban_screen_on_startup(self, reason: str = "", banned_at: str = ""):
        """Hiện màn hình ban TRONG cửa sổ chính — tự động về login sau 5 giây"""
        self._ban_check_running = False

        # Đăng xuất ngay
        try:
            self.auth_manager.clear_auth()
        except Exception:
            pass

        # Xóa toàn bộ UI cũ
        try:
            for widget in self.winfo_children():
                try:
                    widget.destroy()
                except Exception:
                    pass
        except Exception:
            pass

        self._show_window()
        self._ban_overlay = None

        # ── Format thời gian bị ban ──
        banned_time_str = ""
        if banned_at:
            try:
                from datetime import datetime
                # Parse nhiều định dạng phổ biến
                for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d %H:%M"):
                    try:
                        dt = datetime.strptime(banned_at.strip(), fmt)
                        banned_time_str = dt.strftime("Ngày %d/%m/%Y — %H:%M:%S")
                        break
                    except Exception:
                        continue
                if not banned_time_str:
                    banned_time_str = banned_at
            except Exception:
                banned_time_str = banned_at

        # ── Nền chính ──
        outer = ctk.CTkFrame(self, fg_color="#0e1928", corner_radius=0)
        outer.pack(fill="both", expand=True)
        outer.grid_rowconfigure(0, weight=1)
        outer.grid_columnconfigure(0, weight=1)

        # ── Card ban — auto-size theo nội dung, căn giữa màn hình ──
        center = ctk.CTkFrame(
            outer,
            fg_color="#16213e", corner_radius=14,
            border_width=2, border_color="#e74c3c",
            width=560,
        )
        center.grid(row=0, column=0)
        # Không pack_propagate(False) — card tự co giãn theo nội dung

        # ── Header đỏ ──
        header = ctk.CTkFrame(center, fg_color="#c0392b", corner_radius=0, height=50)
        header.pack(fill="x")
        header.pack_propagate(False)
        ctk.CTkLabel(
            header,
            text="⛔  TÀI KHOẢN BỊ KHÓA",
            font=ctk.CTkFont("Segoe UI", 15, "bold"),
            text_color="white",
        ).pack(side="left", padx=20, pady=14)

        # ── Body — KHÔNG dùng expand=True để không đẩy btn_row xuống ngoài card ──
        body = ctk.CTkFrame(center, fg_color="transparent")
        body.pack(fill="x", padx=28, pady=(18, 0))

        ctk.CTkLabel(
            body,
            text=_t("BAN_DESC"),
            font=ctk.CTkFont("Segoe UI", 15, "bold"),
            text_color="#ff6b6b",
        ).pack(anchor="w", pady=(0, 10))

        reason_text = reason if reason else "Vi phạm điều khoản sử dụng."
        ctk.CTkLabel(
            body,
            text=f"🔴  Lý do: {reason_text}",
            font=ctk.CTkFont("Segoe UI", 12),
            text_color="#e0e0e0",
            wraplength=470,
            justify="left",
        ).pack(anchor="w", pady=(0, 6))

        # Thời gian bị ban
        if banned_time_str:
            ctk.CTkLabel(
                body,
                text=f"🕐  Bị ban lúc: {banned_time_str}",
                font=ctk.CTkFont("Segoe UI", 11),
                text_color="#f39c12",
                justify="left",
            ).pack(anchor="w", pady=(0, 10))

        # Divider
        ctk.CTkFrame(body, fg_color="#2c3e50", height=1).pack(fill="x", pady=(4, 10))

        ctk.CTkLabel(
            body,
            text="Nếu bạn cho rằng đây là nhầm lẫn,\nvui lòng liên hệ quản trị viên để được hỗ trợ.",
            font=ctk.CTkFont("Segoe UI", 11),
            text_color="#888888",
            justify="left",
        ).pack(anchor="w")

        # Countdown label
        self._ban_countdown = 5
        countdown_lbl = ctk.CTkLabel(
            body,
            text=f"⏱  Tự động về đăng nhập sau {self._ban_countdown} giây...",
            font=ctk.CTkFont("Segoe UI", 11),
            text_color="#aaaaaa",
        )
        countdown_lbl.pack(anchor="w", pady=(12, 0))

        # ── Buttons ──
        btn_row = ctk.CTkFrame(center, fg_color="transparent")
        btn_row.pack(pady=(14, 18))

        def _go_login():
            try:
                if countdown_lbl.winfo_exists():
                    countdown_lbl.configure(text="Đang chuyển về đăng nhập...")
            except Exception:
                pass
            self._do_redirect_to_login()

        ctk.CTkButton(
            btn_row,
            text=_t("BACK_TO_LOGIN"),
            width=170, height=40,
            font=ctk.CTkFont("Segoe UI", 12, "bold"),
            fg_color="#c0392b", hover_color="#96281b",
            text_color="white", corner_radius=8,
            command=_go_login,
        ).pack(side="left", padx=(0, 10))

        ctk.CTkButton(
            btn_row,
            text=_t("BAN_SUPPORT"),
            width=150, height=40,
            font=ctk.CTkFont("Segoe UI", 12),
            fg_color="#1a2744", hover_color="#2c3e50",
            border_width=1, border_color="#3d5a80",
            text_color="#a8c4e0", corner_radius=8,
            command=lambda: webbrowser.open("https://gromapp.x10.mx"),
        ).pack(side="left")

        # ── Countdown tự động ──
        def _tick():
            try:
                if not countdown_lbl.winfo_exists():
                    return
            except Exception:
                return
            self._ban_countdown -= 1
            if self._ban_countdown <= 0:
                self._do_redirect_to_login()
            else:
                countdown_lbl.configure(
                    text=f"⏱  Tự động về đăng nhập sau {self._ban_countdown} giây..."
                )
                self.after(1000, _tick)

        self.after(1000, _tick)

    def _do_redirect_to_login(self):
        """Xóa màn hình ban và về login"""
        try:
            for widget in self.winfo_children():
                try:
                    widget.destroy()
                except Exception:
                    pass
            self.withdraw()
            self.after(80, self.show_login)
        except Exception:
            pass



    def stop_stream(self, event=None):
        """Dừng AI stream khi nhấn Esc"""
        if self.is_streaming:
            self._stop_streaming = True
            self._safe_after(0, self.enable_input)
            self.is_streaming = False

    def create_main_ui(self):
        """Create main user interface"""
        # Main container dùng grid để sidebar luôn ở col 0
        self.main_container = CTkFrame(self, fg_color=UITheme.BG)
        self.main_container.pack(fill="both", expand=True)
        
        # Cấu hình grid: col 0 = sidebar (fixed), col 1 = chat (expand)
        self.main_container.grid_rowconfigure(0, weight=1)
        self.main_container.grid_columnconfigure(0, weight=0)
        self.main_container.grid_columnconfigure(1, weight=1)
        
        # Create sidebar and chat area
        self.create_sidebar()
        self.create_chat_area()
        
        # Always show welcome screen on startup
        self.show_welcome_screen()

        # Khởi động tray icon ngay khi app mở (chạy song song cùng app)
        if PYSTRAY_AVAILABLE and PIL_AVAILABLE:
            self._start_tray()

        # Matrix rain screensaver (Hacker mode) — chi hien khi idle 60s
        if UITheme.is_hacker():
            self._start_idle_watcher()
        else:
            self._stop_idle_watcher()
        
        # Bắt đầu vòng lặp tự động kiểm tra trạng thái Pro mỗi 30 giây
        self._last_known_pro = self.is_pro_user()
        self._start_pro_status_loop()

        # Nhấn Esc để dừng AI stream
        self._stop_streaming = False
        self.bind_all("<Escape>", self.stop_stream)


    # ======================================================
    # MATRIX RAIN SCREENSAVER — hien khi idle 60s (Hacker mode)
    # ======================================================
    IDLE_TIMEOUT_MS = 60000   # 60 giay

    def _start_idle_watcher(self):
        self._stop_idle_watcher()
        self._idle_active = False
        self._idle_job    = None
        self._matrix_rain = None
        self._idle_bind_ids = {}
        for seq in ("<Any-KeyPress>", "<Any-Button>", "<Motion>",
                    "<MouseWheel>", "<Button-4>", "<Button-5>"):
            try:
                funcid = self.bind_all(seq, self._on_user_activity, add="+")
                self._idle_bind_ids[seq] = funcid
            except Exception:
                pass
        self._reset_idle_timer()

    def _stop_idle_watcher(self):
        if hasattr(self, '_idle_job') and self._idle_job:
            try:
                self.after_cancel(self._idle_job)
            except Exception:
                pass
            self._idle_job = None
        self._hide_matrix_rain()
        # Chỉ unbind đúng funcid của idle watcher, không xóa binding của các widget khác
        if hasattr(self, '_idle_bind_ids'):
            for seq, funcid in self._idle_bind_ids.items():
                try:
                    if funcid:
                        self.unbind_all(seq, funcid)
                    # Fallback nếu unbind_all không nhận funcid (tkinter cũ)
                except TypeError:
                    pass  # Không unbind để tránh xóa nhầm scroll binding
                except Exception:
                    pass
            self._idle_bind_ids = {}

    def _on_user_activity(self, event=None):
        if not UITheme.is_hacker():
            return
        self._hide_matrix_rain()
        self._reset_idle_timer()

    def _reset_idle_timer(self):
        if hasattr(self, '_idle_job') and self._idle_job:
            try:
                self.after_cancel(self._idle_job)
            except Exception:
                pass
        self._idle_job = self.after(self.IDLE_TIMEOUT_MS, self._show_matrix_rain)

    def _show_matrix_rain(self):
        if not UITheme.is_hacker():
            return
        try:
            if not hasattr(self, '_matrix_rain') or self._matrix_rain is None:
                self._matrix_rain = MatrixRain(self)
            self._matrix_rain.start()
            self._idle_active = True
        except Exception as e:
            pass

    def _hide_matrix_rain(self):
        try:
            if hasattr(self, '_matrix_rain') and self._matrix_rain:
                self._matrix_rain.stop()
            self._idle_active = False
        except Exception as e:
            pass

    def _start_pro_status_loop(self):
        """Tự động kiểm tra trạng thái Pro mỗi 30 giây — cập nhật UI ngay khi thay đổi"""
        def _check():
            try:
                # Xóa cache để luôn lấy dữ liệu mới nhất từ server
                username = getattr(self, 'auth_manager', None) and self.auth_manager.get_username() or ''
                if username:
                    cache_key = f"pro_status_{username}"
                    if cache_key in self.auth_manager.cache.cache:
                        del self.auth_manager.cache.cache[cache_key]
                    # Xóa cả cache user_info
                    if "user_info" in self.auth_manager.cache.cache:
                        del self.auth_manager.cache.cache["user_info"]

                current_pro = self.is_pro_user()
                last_pro = getattr(self, '_last_known_pro', None)

                if last_pro is not None and current_pro != last_pro:
                    # Trạng thái thay đổi → cập nhật UI ngay
                    self._last_known_pro = current_pro
                    self.after(0, self._on_pro_status_changed)
                else:
                    self._last_known_pro = current_pro
            except Exception as e:
                pass
            finally:
                # Lặp lại sau 30 giây
                self._pro_check_job = self.after(3000, _check)

        self._pro_check_job = self.after(3000, _check)

    def _on_pro_status_changed(self):
        """Xử lý khi trạng thái Pro thay đổi — rebuild UI không cần restart"""
        try:
            is_pro = self.is_pro_user()

            # 1. Cập nhật ui_mode theo trạng thái thực
            if not is_pro and self.ui_mode == "pro":
                self.ui_mode = "free"
            elif is_pro and self.ui_mode == "free":
                self.ui_mode = "pro"

            # 2. Cập nhật plan_badge
            try:
                self._animate_toggle_buttons(self.ui_mode)
            except Exception:
                pass

            # 3. Rebuild sidebar profile (badge PRO + plan label)
            try:
                # Xóa toàn bộ bottom_section cũ rồi tạo lại
                for widget in self.sidebar.winfo_children():
                    try:
                        # Tìm bottom_section (side=bottom) và destroy
                        info = widget.pack_info()
                        if info.get("side") == "bottom":
                            widget.destroy()
                            break
                    except Exception:
                        pass
                self.create_profile_section()
            except Exception as e:
                pass

            # 4. Refresh welcome screen và header
            self.show_welcome_screen()
            self._refresh_memory_header()

            # 5. Thông báo cho user
            status_text = "✨ Tài khoản đã được nâng cấp lên Pro!" if is_pro else "ℹ️ Tài khoản đã chuyển về Free."
            self._show_toast("Cập nhật tài khoản", status_text, duration=4000)

        except Exception as e:
            pass
    
    def create_sidebar(self):
        """Create sidebar - grid col 0, toggle full/mini"""
        
        # ─── MINI SIDEBAR (thu gọn - chỉ icon) ───────────────────────────
        self.sidebar_mini = CTkFrame(
            self.main_container, width=52,
            fg_color=UITheme.SURFACE, corner_radius=0,
            border_width=0,
        )
        self.sidebar_mini.grid_propagate(False)
        self.sidebar_mini.pack_propagate(False)

        # Top accent strip for mini sidebar
        accent_strip_mini = CTkFrame(self.sidebar_mini, width=2, fg_color=UITheme.ACCENT, corner_radius=0)
        accent_strip_mini.place(relx=1.0, rely=0, relheight=1, x=-2)

        def _mini_btn(icon, tip, cmd):
            b = CTkButton(
                self.sidebar_mini,
                text=icon, width=36, height=36,
                font=ctk.CTkFont("Segoe UI", 16),
                fg_color="transparent",
                hover_color=UITheme.SURFACE_ALT,
                text_color=UITheme.TEXT,
                corner_radius=8,
                command=cmd,
            )
            b.pack(pady=3, padx=8)
            return b

        # Toggle (mở sidebar)
        _mini_btn("☰", "Mở sidebar", self.toggle_sidebar)
        # Đoạn chat mới
        _mini_btn("✏", "Đoạn chat mới", self.new_chat)

        # Separator
        CTkFrame(self.sidebar_mini, height=1, fg_color=UITheme.BORDER).pack(
            fill="x", padx=8, pady=6
        )

        # Nav icons
        _mini_btn("🔍", "Tìm kiếm", self._show_search)
        _mini_btn("📁", "Dự án",     self._show_projects)

        # Profile icon ở cuối
        username = None
        if hasattr(self, 'auth_manager') and self.auth_manager:
            username = getattr(self, 'auth_manager', None) and self.auth_manager.get_username() or ''
        
        if not username:
            username = "User"
        else:
            pass
        
        fc = username[0].upper() if username and len(username) > 0 else "U"
        
        # Tạo frame avatar để đảm bảo text hiển thị
        avatar_frame = CTkFrame(
            self.sidebar_mini,
            width=36,
            height=36,
            fg_color=UITheme.ACCENT,
            corner_radius=18,
        )
        avatar_frame.pack(side="bottom", pady=12, padx=8)
        avatar_frame.pack_propagate(False)
        
        self.mini_profile_label = CTkLabel(
            avatar_frame,
            text=fc,
            font=ctk.CTkFont("Segoe UI", 16, "bold"),
            text_color="#FFFFFF",
            fg_color="transparent",
        )
        self.mini_profile_label.place(relx=0.5, rely=0.5, anchor="center")
        
        avatar_frame.bind("<Button-1>", lambda e: self.show_personal_menu() or "break")
        self.mini_profile_label.bind("<Button-1>", lambda e: self.show_personal_menu() or "break")
        


        # ─── FULL SIDEBAR (mở rộng) ───────────────────────────────────────
        self.sidebar = CTkFrame(
            self.main_container, width=280,
            fg_color=UITheme.SURFACE, corner_radius=0
        )
        self.sidebar.grid_propagate(False)
        self.sidebar.pack_propagate(False)
        self.sidebar.grid(row=0, column=0, sticky="nsw")   # mặc định hiện

        # ── Shadow strip bên phải sidebar ──
        shadow_strip = tk.Canvas(self.sidebar, width=8, bg="#0e1928",
                                 highlightthickness=0, bd=0)
        shadow_strip.place(relx=1.0, rely=0, relheight=1, x=-8)
        def _draw_sidebar_shadow(e=None):
            shadow_strip.delete("all")
            h = shadow_strip.winfo_height() or 900
            layers = [(0,"#0b0e16"),(2,"#0d1119"),(4,"#10141e"),(6,"#131823")]
            for xi, col in layers:
                shadow_strip.create_rectangle(xi, 0, xi+2, h, fill=col, outline="")
        shadow_strip.bind("<Configure>", _draw_sidebar_shadow)
        shadow_strip.after(50, _draw_sidebar_shadow)

        # ── Header ──
        header = CTkFrame(self.sidebar, fg_color="transparent", height=56)
        header.pack(fill="x", padx=12, pady=(12, 6))
        header.pack_propagate(False)

        CTkLabel(
            header, text=APP_NAME,
            font=ctk.CTkFont("Segoe UI", 16, "bold"),
            text_color=UITheme.TEXT,
        ).pack(side="left", padx=6)

        CTkButton(
            header, text="☰",
            width=32, height=32,
            font=ctk.CTkFont("Segoe UI", 15),
            fg_color="transparent",
            hover_color=UITheme.SURFACE_ALT,
            corner_radius=8,
            command=self.toggle_sidebar,
        ).pack(side="right", padx=4)

        # (nút ngôn ngữ đặt ở profile section bên dưới)

        # ── Đoạn chat mới ──
        self._sidebar_new_chat_btn = CTkButton(
            self.sidebar,
            text="✏  Đoạn chat mới",
            font=ctk.CTkFont("Segoe UI", 12),
            height=38,
            fg_color="transparent",
            hover_color=UITheme.SURFACE_ALT,
            text_color=UITheme.TEXT,
            anchor="w",
            corner_radius=8,
            command=self.new_chat,
        )
        self._sidebar_new_chat_btn.pack(fill="x", padx=10, pady=(0, 4))

        # Separator
        CTkFrame(self.sidebar, height=1, fg_color=UITheme.BORDER).pack(
            fill="x", padx=10, pady=6
        )

        # ── Nav items ──
        nav_items = [
            ("🔍", "Tìm kiếm đoạn chat", self._show_search),
            ("📁", "Dự án",              self._show_projects),
        ]
        for icon, label, cmd in nav_items:
            CTkButton(
                self.sidebar,
                text=f"{icon}  {label}",
                font=ctk.CTkFont("Segoe UI", 12),
                height=36,
                fg_color="transparent",
                hover_color=UITheme.SURFACE_ALT,
                text_color=UITheme.TEXT,
                anchor="w",
                corner_radius=8,
                command=cmd,
            ).pack(fill="x", padx=10, pady=1)

        # Separator
        CTkFrame(self.sidebar, height=1, fg_color=UITheme.BORDER).pack(
            fill="x", padx=10, pady=8
        )

        # Separator
        CTkFrame(self.sidebar, height=1, fg_color=UITheme.BORDER).pack(
            fill="x", padx=10, pady=(4, 6)
        )

        # ── Section: Các đoạn chat của bạn (lịch sử) ──
        self._sidebar_chats_lbl = CTkLabel(
            self.sidebar,
            text=_t("SIDEBAR_CHATS"),
            font=ctk.CTkFont("Segoe UI", 10),
            text_color=UITheme.MUTED,
            anchor="w",
        ).pack(fill="x", padx=16, pady=(0, 4))

        # History scrollable frame
        self.history_frame = CTkScrollableFrame(
            self.sidebar,
            fg_color="transparent",
            scrollbar_button_color=UITheme.SURFACE_ALT,
            scrollbar_button_hover_color=UITheme.SURFACE_SOFT,
        )
        self.history_frame.pack(fill="both", expand=True, padx=10, pady=(0, 6))

        canvas = self.history_frame._parent_canvas
        canvas.bind("<MouseWheel>", self._on_sidebar_scroll)
        canvas.bind("<Button-4>",   self._on_sidebar_scroll)
        canvas.bind("<Button-5>",   self._on_sidebar_scroll)

        # Loading indicator
        self.loading_indicator = CTkFrame(self.history_frame, fg_color="transparent")

        self.load_sidebar_history()

        # User profile section
        self.create_profile_section()
    
    def _on_sidebar_scroll(self, event=None):
        pass  # Không còn lazy load — tất cả hiện ngay

    def on_history_scroll(self, event=None):
        pass

    def create_profile_section(self):
        """Create user profile section at bottom of sidebar with Pro info"""
        bottom_section = CTkFrame(self.sidebar, fg_color="transparent")
        bottom_section.pack(side="bottom", fill="x", padx=10, pady=(0, 10))

        CTkFrame(bottom_section, height=1, fg_color=UITheme.BORDER).pack(
            fill="x", pady=(0, 8)
        )

        username = getattr(self, 'auth_manager', None) and self.auth_manager.get_username() or ''
        
        # Lấy Pro status từ API
        pro_status = self.auth_manager.check_pro_status()
        is_pro = pro_status.get('is_pro', False)
        plan = pro_status.get('plan', 'free').capitalize()
        
        # Nếu API fail, fallback sang local
        if not pro_status.get('success'):
            user_info = self.auth_manager.get_user_info() or {}
            is_pro = user_info.get("is_pro", False) or user_info.get("plan", "").lower() == "pro"
            plan = "Pro" if is_pro else "Free"
        
        fc = username[0].upper() if username else "?"

        # Container để chứa cả profile button và popup menu
        container = CTkFrame(bottom_section, fg_color="transparent")
        container.pack(fill="x")

        # Toàn bộ row là 1 nút có thể click
        profile_btn = CTkButton(
            container,
            text="",
            fg_color=UITheme.SURFACE_ALT,
            hover_color=UITheme.SURFACE_SOFT,
            corner_radius=12,
            height=58,
            command=self.show_personal_menu,  # Dùng lại hàm cũ
        )
        profile_btn.pack(fill="x")

        # Nội dung bên trong nút: avatar + tên + plan
        inner = CTkFrame(profile_btn, fg_color="transparent")
        inner.place(relx=0, rely=0, relwidth=1, relheight=1)

        # inner frame đè lên button → bind click thủ công cho inner và tất cả children
        def _click_profile(e=None):
            self.show_personal_menu()
            return "break"
        inner.bind("<Button-1>", _click_profile)

        CTkLabel(
            inner,
            text=fc,
            width=36, height=36,
            font=ctk.CTkFont("Segoe UI", 14, "bold"),
            fg_color=UITheme.ACCENT if is_pro else UITheme.SURFACE_SOFT,
            text_color="white",
            corner_radius=18,
        ).pack(side="left", padx=(10, 10), pady=10)

        info = CTkFrame(inner, fg_color="transparent")
        info.pack(side="left", fill="y", pady=10)

        # Username row
        username_row = CTkFrame(info, fg_color="transparent")
        username_row.pack(anchor="w")

        CTkLabel(
            username_row,
            text=username,
            font=ctk.CTkFont("Segoe UI", 11, "bold"),
            text_color=UITheme.TEXT,
            anchor="w",
        ).pack(side="left")

        # ── Animated pixel checkmark + role badges ──────────────────
        _is_admin_sb = self.is_admin_user()

        # Xác định role badges sẽ hiển thị (theo thứ tự ưu tiên)
        _badges = []
        if _is_admin_sb:
            _badges.append(("ADMIN", "#ff6b35"))   # cam
        if is_pro:
            days_remaining = pro_status.get('days_remaining')
            _pro_color = UITheme.WARNING if (days_remaining and days_remaining <= 7) else UITheme.ACCENT
            _badges.append(("PRO", _pro_color))
        if _is_admin_sb:
            _badges.append(("VIP", "#c084fc"))     # tím

        if _badges:
            # ── Animated pixel checkmark (ngay sau username) ─────────
            _ck_size = 15
            _ck_canvas = tk.Canvas(
                username_row,
                width=_ck_size, height=_ck_size,
                bg=UITheme.SURFACE_ALT,
                highlightthickness=0,
            )
            _ck_canvas.pack(side="left", padx=(4, 0))

            _ck_base = _badges[0][1]
            _ck_seq  = [_ck_base, "#ffffff", _ck_base, "#aaffee"]
            _ck_step = [0]

            def _draw_check(canvas, color):
                canvas.delete("all")
                canvas.create_oval(1, 1, _ck_size-1, _ck_size-1,
                                   fill=UITheme.SURFACE_ALT, outline=color, width=1)
                canvas.create_line(3, 8, 6, 11, width=2, fill=color, capstyle="round")
                canvas.create_line(6, 11, 12, 4, width=2, fill=color, capstyle="round")

            def _anim_check():
                try:
                    if not _ck_canvas.winfo_exists():
                        return
                except Exception:
                    return
                _draw_check(_ck_canvas, _ck_seq[_ck_step[0] % len(_ck_seq)])
                _ck_step[0] += 1
                _ck_canvas.after(450, _anim_check)

            _draw_check(_ck_canvas, _ck_base)
            _ck_canvas.after(600, _anim_check)

            # ── Badge row: compact pill dưới username ────────────────
            badge_row = CTkFrame(info, fg_color="transparent")
            badge_row.pack(anchor="w", pady=(1, 0))

            def _make_badge_anim(lbl, colors, step):
                def _tick():
                    try:
                        if not lbl.winfo_exists():
                            return
                        lbl.configure(fg=colors[step[0] % len(colors)])
                    except Exception:
                        return
                    step[0] += 1
                    lbl.after(600, _tick)
                return _tick

            for _btxt, _bcol in _badges:
                _pill = tk.Frame(badge_row, bg=UITheme.SURFACE_ALT,
                                 highlightbackground=_bcol,
                                 highlightthickness=1, bd=0)
                _pill.pack(side="left", padx=(0, 3))
                _badge_lbl = tk.Label(
                    _pill,
                    text=_btxt,
                    font=("Segoe UI", 7, "bold"),
                    fg=_bcol,
                    bg=UITheme.SURFACE_ALT,
                    padx=4, pady=0,
                )
                _badge_lbl.pack()
                _b_step = [0]
                _pill.after(400, _make_badge_anim(_badge_lbl, [_bcol, "#ffffff", _bcol], _b_step))

        elif is_pro:
            # User thường Pro: chỉ hiện tích + PRO nhỏ
            days_remaining = pro_status.get('days_remaining')
            _pro_color = UITheme.WARNING if (days_remaining and days_remaining <= 7) else UITheme.ACCENT
            badge_text = "✦PRO"
            if days_remaining is not None and days_remaining <= 7:
                badge_text += f"({days_remaining}d)"
            CTkLabel(
                username_row,
                text=badge_text,
                font=ctk.CTkFont("Segoe UI", 8, "bold"),
                text_color=_pro_color,
                anchor="w",
            ).pack(side="left", padx=(4, 0))

        # Plan subtitle
        _plan_sub = "Admin • Pro • VIP" if _is_admin_sb else f"{plan} plan"
        CTkLabel(
            info,
            text=_plan_sub,
            font=ctk.CTkFont("Segoe UI", 9),
            text_color=UITheme.MUTED,
            anchor="w",
        ).pack(anchor="w")

        # Bind click cho tất cả widget con bên trong inner (vì chúng che button)
        def _bind_all_children(widget):
            try:
                widget.bind("<Button-1>", _click_profile, add="+")
            except Exception:
                pass
            for child in widget.winfo_children():
                _bind_all_children(child)
        # Dùng after để đảm bảo tất cả children đã được tạo
        self.after(50, lambda: _bind_all_children(inner))

        # Lưu reference để toggle menu
        self._profile_menu_container = None
    
    def toggle_profile_menu(self, container, username, fc, is_pro):
        """Toggle profile menu bên trong sidebar"""
        
        try:
            # Nếu menu đang mở, đóng nó
            if hasattr(self, '_profile_menu_container') and self._profile_menu_container and self._profile_menu_container.winfo_exists():
                pass
                self._profile_menu_container.destroy()
                self._profile_menu_container = None
                return
            
            # Tạo menu mới
            menu_frame = CTkFrame(container, fg_color=UITheme.SURFACE_ALT, corner_radius=12, border_width=1, border_color=UITheme.BORDER)
            menu_frame.pack(fill="x", pady=(8, 0))
            self._profile_menu_container = menu_frame
            
            # Header
            header = CTkFrame(menu_frame, fg_color="transparent")
            header.pack(fill="x", padx=14, pady=(12, 8))
            
            CTkLabel(header, text=fc, width=36, height=36,
                     font=ctk.CTkFont("Segoe UI", 14, "bold"),
                     fg_color=UITheme.ACCENT if is_pro else UITheme.SURFACE_SOFT,
                     text_color="white", corner_radius=18).pack(side="left", padx=(0, 10))
            
            name_col = CTkFrame(header, fg_color="transparent")
            name_col.pack(side="left", fill="both", expand=True)
            
            CTkLabel(name_col, text=username, font=ctk.CTkFont("Segoe UI", 12, "bold"),
                     text_color=UITheme.TEXT, anchor="w").pack(anchor="w")
            
            # Load email/plan asynchronously
            email_label = CTkLabel(name_col, text="Đang tải...", font=ctk.CTkFont("Segoe UI", 10),
                                  text_color=UITheme.MUTED, anchor="w")
            email_label.pack(anchor="w")
            
            plan_label = CTkLabel(name_col, text="", font=ctk.CTkFont("Segoe UI", 9, "bold"),
                                 text_color=UITheme.ACCENT_LIGHT, anchor="w")
            plan_label.pack(anchor="w")
            
            def _load_info():
                try:
                    # Xóa cache để lấy dữ liệu mới nhất từ server
                    if "user_info" in self.auth_manager.cache.cache:
                        del self.auth_manager.cache.cache["user_info"]
                    username2 = self.auth_manager.get_username()
                    if username2:
                        ck = f"pro_status_{username2}"
                        if ck in self.auth_manager.cache.cache:
                            del self.auth_manager.cache.cache[ck]
                    # Gọi check_pro_status từ server để lấy plan mới nhất
                    pro_status = self.auth_manager.check_pro_status()
                    plan = pro_status.get("plan", "free")
                    info = self.auth_manager.get_user_info() or {}
                    email = info.get("email", "") or username
                    pt = {"free": "Gói miễn phí", "pro": "Gói Pro ✓", "premium": "Gói Premium ✓"}.get(plan.lower(), plan.capitalize())
                    if menu_frame.winfo_exists():
                        menu_frame.after(0, lambda: email_label.configure(text=email))
                        menu_frame.after(0, lambda: plan_label.configure(text=pt))
                except Exception as e:
                    pass
            threading.Thread(target=_load_info, daemon=True).start()
            
            CTkFrame(menu_frame, height=1, fg_color=UITheme.BORDER).pack(fill="x", padx=10, pady=8)
            
            # Menu items
            def _item(icon, label, cmd, color=None):
                def _click():
                    if self._profile_menu_container and self._profile_menu_container.winfo_exists():
                        self._profile_menu_container.destroy()
                        self._profile_menu_container = None
                    cmd()
                
                btn = CTkButton(menu_frame, text=f"  {icon}   {label}",
                               font=ctk.CTkFont("Segoe UI", 11),
                               height=36, fg_color="transparent",
                               hover_color=UITheme.SURFACE_SOFT,
                               text_color=color if color else UITheme.TEXT,
                               anchor="w", corner_radius=8,
                               command=_click)
                btn.pack(fill="x", padx=6, pady=1)
            
            # Kiểm tra Pro
            user_info_check = self.auth_manager.get_user_info() or {}
            is_pro_check = user_info_check.get("is_pro", False) or user_info_check.get("plan", "").lower() == "pro"
            
            if not is_pro_check:
                _item("✦", "Xem thông tin máy chủ", lambda: webbrowser.open(Discord_Link), color=UITheme.WARNING)
            # Pro user: badge tự cập nhật, không cần nút chuyển UI
            
            _item("✧", "Cá nhân hóa", self._show_personalize)
            CTkFrame(menu_frame, height=1, fg_color=UITheme.BORDER).pack(fill="x", padx=10, pady=3)
            _item("⚙", "Cài đặt", self._show_settings_real)
            _item("?", "Trợ giúp", lambda: webbrowser.open(f"{KEYBOX}/help.php"))
            CTkFrame(menu_frame, fg_color="transparent", height=6).pack()
            
            
            # Force update để hiển thị
            menu_frame.update_idletasks()
            
        except Exception as e:
            pass
            import traceback
            traceback.print_exc()
    
    def _get_all_parents(self, widget):
        """Get all parent widgets"""
        parents = []
        current = widget
        while current:
            try:
                current = current.master
                if current:
                    parents.append(current)
            except:
                break
        return parents
    
    # ══════════════════════════════════════════════════════════════
    # NOTIFICATION SYSTEM — server: gromapp.x10.mx/me/thongbao.php
    # ══════════════════════════════════════════════════════════════

    def _push_notification(self, title: str, body: str = "", icon: str = "🔔"):
        """Thêm 1 thông báo (đã fetch từ server hoặc nội bộ) vào list."""
        if not hasattr(self, '_notif_list'):
            self._notif_list = []
        ts = datetime.now().strftime("%H:%M  %d/%m")
        self._notif_list.insert(0, {
            "id": None, "icon": icon, "title": title,
            "body": body, "time": ts, "read": False
        })
        self._notif_list = self._notif_list[:50]
        self._safe_after(0, self._refresh_notif_dot)

    def _fetch_notifications_from_server(self):
        """Gọi server lấy danh sách thông báo mới — chạy trong thread."""
        try:
            username = self.auth_manager.get_username()
            if not username:
                return
            resp = requests.post(
                NOTIF_URL,
                json={"action": "get", "username": username},
                timeout=(3, 6),  # ✅ FIX: tuple timeout
            )
            data = resp.json()
            if not data.get("success"):
                return
            server_notifs = data.get("notifications", [])
            if not server_notifs:
                return

            # Merge: chỉ giữ những id chưa có trong list hiện tại
            existing_ids = {n.get("id") for n in getattr(self, '_notif_list', []) if n.get("id")}
            new_items = []
            for sn in server_notifs:
                nid = sn.get("id")
                if nid and nid not in existing_ids:
                    new_items.append({
                        "id":    nid,
                        "icon":  sn.get("icon", "🔔"),
                        "title": sn.get("title", ""),
                        "body":  sn.get("body", ""),
                        "time":  sn.get("time", ""),
                        "read":  bool(int(sn.get("is_read", 0))),
                    })

            if new_items:
                if not hasattr(self, '_notif_list'):
                    self._notif_list = []
                # Gộp: item mới + item cũ, sort theo id giảm dần
                combined = new_items + [n for n in self._notif_list if n.get("id") not in {x["id"] for x in new_items}]
                combined.sort(key=lambda x: x.get("id") or 0, reverse=True)
                self._notif_list = combined[:50]
                self._safe_after(0, self._refresh_notif_dot)
            else:
                # Vẫn sync lại trạng thái đã đọc từ server
                if not hasattr(self, '_notif_list'):
                    self._notif_list = []
                id_map = {sn["id"]: bool(int(sn.get("is_read", 0))) for sn in server_notifs if sn.get("id")}
                for n in self._notif_list:
                    if n.get("id") in id_map:
                        n["read"] = id_map[n["id"]]
                self._safe_after(0, self._refresh_notif_dot)
        except Exception:
            pass

    def _mark_notifications_read_on_server(self, ids: list):
        """Đánh dấu đã đọc trên server — chạy trong thread."""
        try:
            username = self.auth_manager.get_username()
            if not username or not ids:
                return
            requests.post(
                NOTIF_URL,
                json={"action": "mark", "username": username, "ids": ids},
                timeout=(2, 4),  # ✅ FIX: tuple timeout
            )
        except Exception:
            pass

    def _start_notif_polling(self):
        """Poll thông báo từ server mỗi 60 giây."""
        if not hasattr(self, '_notif_list'):
            self._notif_list = []

        def _poll():
            while getattr(self, '_notif_polling_active', False):
                threading.Thread(
                    target=self._fetch_notifications_from_server,
                    daemon=True
                ).start()
                time.sleep(60)

        self._notif_polling_active = True
        threading.Thread(target=_poll, daemon=True).start()
        # Fetch ngay lần đầu sau 2 giây
        threading.Timer(2.0, self._fetch_notifications_from_server).start()

    def _refresh_notif_dot(self):
        """Cập nhật chấm đỏ trên chuông."""
        try:
            dot = getattr(self, '_notif_dot', None)
            if not dot or not dot.winfo_exists():
                return
            unread = sum(1 for n in getattr(self, '_notif_list', []) if not n.get('read'))
            dot.config(text="●" if unread > 0 else "")
        except Exception:
            pass

    def _toggle_notif_panel(self):
        """Mở/đóng panel thông báo overlay."""
        if getattr(self, '_notif_panel', None):
            try:
                if self._notif_panel.winfo_exists():
                    self._notif_panel.place_forget()
                    self._notif_panel.destroy()
            except Exception:
                pass
            self._notif_panel = None
            return

        # Đánh dấu đã đọc
        unread_ids = [n["id"] for n in getattr(self, '_notif_list', [])
                      if not n.get('read') and n.get("id")]
        for n in getattr(self, '_notif_list', []):
            n['read'] = True
        self._refresh_notif_dot()
        if unread_ids:
            threading.Thread(
                target=self._mark_notifications_read_on_server,
                args=(unread_ids,), daemon=True
            ).start()

        self._build_notif_panel()

    def _build_notif_panel(self):
        """Tạo panel thông báo dạng overlay trong main_container."""
        try:
            self.update_idletasks()
            btn = getattr(self, '_bell_btn', None)
            if btn and btn.winfo_exists():
                bx = btn.winfo_rootx() - self.winfo_rootx()
                by = btn.winfo_rooty() - self.winfo_rooty() + btn.winfo_height() + 4
            else:
                bx = self.winfo_width() - 310
                by = 48

            PW = 300
            px = max(4, min(bx - PW + 36, self.winfo_width() - PW - 4))
            py = by

            panel = CTkFrame(
                self.main_container,
                fg_color=UITheme.SURFACE_ALT,
                corner_radius=14,
                border_width=1,
                border_color=UITheme.BORDER,
                width=PW,
            )
            self._notif_panel = panel

            # Header
            hdr = CTkFrame(panel, fg_color="transparent")
            hdr.pack(fill="x", padx=12, pady=(10, 0))
            CTkLabel(hdr, text="🔔  Thông báo",
                     font=ctk.CTkFont("Segoe UI", 12, "bold"),
                     text_color=UITheme.TEXT).pack(side="left")

            def _clear_all():
                self._notif_list = []
                self._refresh_notif_dot()
                try: panel.destroy()
                except Exception: pass
                self._notif_panel = None
                self._build_notif_panel()

            CTkButton(hdr, text="Xoá tất cả",
                      font=ctk.CTkFont("Segoe UI", 9),
                      fg_color="transparent", hover_color=UITheme.SURFACE_SOFT,
                      text_color=UITheme.MUTED, width=64, height=22, corner_radius=6,
                      command=_clear_all).pack(side="right")

            CTkFrame(panel, height=1, fg_color=UITheme.BORDER).pack(fill="x", padx=10, pady=(6, 0))

            notif_list = getattr(self, '_notif_list', [])
            if not notif_list:
                CTkLabel(panel, text="Chưa có thông báo nào",
                         font=ctk.CTkFont("Segoe UI", 11),
                         text_color=UITheme.MUTED).pack(pady=40)
            else:
                # Tính chiều cao động: mỗi item có title (~28px) + body (ước tính theo độ dài)
                def _estimate_item_h(item):
                    h = 44  # title + padding
                    body = item.get('body', '')
                    if body:
                        # ~38 ký tự/dòng với wraplength=240, mỗi dòng ~16px
                        lines = max(1, -(-len(body) // 38))  # ceil division
                        h += 10 + lines * 16 + 6
                    return h

                total_h = sum(_estimate_item_h(n) for n in notif_list) + 8
                scroll_h = min(max(total_h, 60), 420)

                scroll = CTkScrollableFrame(
                    panel, fg_color="transparent", corner_radius=0,
                    height=scroll_h,
                    scrollbar_button_color=UITheme.BORDER,
                    scrollbar_button_hover_color=UITheme.MUTED,
                )
                scroll.pack(fill="both", expand=True, padx=6, pady=(4, 8))

                for item in notif_list:
                    row = CTkFrame(scroll, fg_color=UITheme.SURFACE, corner_radius=8)
                    row.pack(fill="x", pady=(2, 2), padx=2)
                    top_row = CTkFrame(row, fg_color="transparent")
                    top_row.pack(fill="x", padx=8, pady=(6, 0))
                    CTkLabel(top_row,
                             text=f"{item['icon']}  {item['title']}",
                             font=ctk.CTkFont("Segoe UI", 11, "bold"),
                             text_color=UITheme.TEXT, anchor="w",
                             wraplength=180, justify="left",
                             ).pack(side="left", fill="x", expand=True)
                    CTkLabel(top_row, text=item['time'],
                             font=ctk.CTkFont("Segoe UI", 9),
                             text_color=UITheme.MUTED).pack(side="right")
                    if item.get('body'):
                        CTkLabel(row, text=item['body'],
                                 font=ctk.CTkFont("Segoe UI", 10),
                                 text_color=UITheme.MUTED, anchor="w",
                                 wraplength=260, justify="left"
                                 ).pack(fill="x", padx=8, pady=(2, 8))
                    else:
                        CTkFrame(row, height=6, fg_color="transparent").pack()

            panel.place(x=px, y=py)
            panel.lift()
            panel.update_idletasks()

            # Click ra ngoài thì đóng
            def _outside(e):
                try:
                    if not panel.winfo_exists():
                        self.unbind("<Button-1>", _bind_id); return
                    wx, wy = panel.winfo_rootx(), panel.winfo_rooty()
                    ww, wh = panel.winfo_width(), panel.winfo_height()
                    if not (wx <= e.x_root <= wx+ww and wy <= e.y_root <= wy+wh):
                        self.unbind("<Button-1>", _bind_id)
                        try: panel.place_forget(); panel.destroy()
                        except Exception: pass
                        self._notif_panel = None
                except Exception: pass
            _bind_id = self.bind("<Button-1>", _outside, add="+")

        except Exception:
            import traceback; traceback.print_exc()

    def create_chat_area(self):
        """Create main chat area - grid col 1"""
        self.right_container = CTkFrame(self.main_container, fg_color=UITheme.BG)
        self.right_container.grid(row=0, column=1, sticky="nsew")

        # Header (top, fixed)
        header_frame = CTkFrame(
            self.right_container,
            height=44,
            fg_color=UITheme.SURFACE
        )
        header_frame.pack(side="top", fill="x")
        header_frame.pack_propagate(False)

        _msg_count = len(self.memory.conversation_history)
        _is_pro_hdr = self.is_pro_user()
        if _is_pro_hdr:
            _mem_text = f"🧠 Nhớ toàn bộ {_msg_count} tin nhắn (Pro) | 💾 Tự động lưu"
        else:
            _mem_text = f"🧠 Nhớ {min(_msg_count, 50)}/{_msg_count} tin nhắn | 💾 Tự động lưu"

        self._memory_header_label = CTkLabel(
            header_frame,
            text=_mem_text,
            font=ctk.CTkFont("Segoe UI", 10),
            text_color=UITheme.MUTED,
        )
        self._memory_header_label.pack(side="left", padx=16)
        
        # ── Badge plan: chỉ hiện "Thường" hoặc "Pro" — không có nút chuyển đổi ──
        _is_pro_now = self.is_pro_user()

        # ── 🔔 Notification bell ─────────────────────────────────────
        self._notif_list = getattr(self, '_notif_list', [])
        self._notif_panel = None

        notif_outer = CTkFrame(header_frame, fg_color="transparent")
        notif_outer.pack(side="right", padx=(0, 2))

        bell_wrap = CTkFrame(notif_outer, fg_color="transparent", width=32, height=32)
        bell_wrap.pack()
        bell_wrap.pack_propagate(False)

        self._bell_btn = CTkButton(
            bell_wrap, text="🔔", font=ctk.CTkFont("Segoe UI", 14),
            width=32, height=32, fg_color="transparent",
            hover_color=UITheme.SURFACE_ALT, corner_radius=16,
            command=self._toggle_notif_panel,
        )
        self._bell_btn.place(relx=0.5, rely=0.5, anchor="center")

        self._notif_dot = tk.Label(
            bell_wrap, text="", bg=UITheme.BG,
            font=("Segoe UI", 6), fg="#ff4444",
        )
        self._notif_dot.place(relx=0.78, rely=0.18, anchor="center")
        self._refresh_notif_dot()

        # Bắt đầu poll thông báo từ server
        self._start_notif_polling()
        # ─────────────────────────────────────────────────────────────

        plan_badge_outer = CTkFrame(header_frame, fg_color="transparent")
        plan_badge_outer.pack(side="right", padx=12)

        if _is_pro_now:
            # Tài khoản Pro → badge tĩnh màu accent
            self.plan_badge = CTkFrame(
                plan_badge_outer,
                fg_color=UITheme.ACCENT,
                corner_radius=20,
                border_width=1,
                border_color=UITheme.ACCENT_HOVER,
                height=30,
            )
            self.plan_badge.pack()
            self.plan_badge.pack_propagate(False)
            CTkLabel(
                self.plan_badge,
                text="✦ Pro",
                font=ctk.CTkFont("Segoe UI", 10, "bold"),
                text_color="#ffffff",
            ).pack(padx=14, pady=5)
        else:
            # Tài khoản Thường → nút nâng cấp có hiệu ứng hover
            self.plan_badge = CTkButton(
                plan_badge_outer,
                text="⚡ Nâng cấp",
                font=ctk.CTkFont("Segoe UI", 10, "bold"),
                fg_color="#f59e0b",
                hover_color="#d97706",
                text_color="#1a1a1a",
                corner_radius=20,
                height=30,
                border_width=0,
                cursor="hand2",
                command=lambda: webbrowser.open(SHOP_URL),
            )
            self.plan_badge.pack()

        # Stub refs để code cũ không bị NameError
        self.btn_free = None
        self.btn_pro  = None
        self.pill_container = self.plan_badge

        # (limit_badge đã được tích hợp vào tooltip nút nâng cấp)

        # Input area (bottom, fixed) — pack side=bottom TRƯỚC để giữ đáy
        self.create_input_area()
        self.input_container.pack(side="bottom", fill="x", padx=0, pady=(0, 4))
        self.input_container.pack_forget()   # ẩn ban đầu, hiện khi chat

        # Chat display area (giữa, expand) — ẩn ban đầu
        self.chat_area = CTkScrollableFrame(
            self.right_container,
            fg_color=UITheme.BG,
            corner_radius=0,
            border_width=0,
            scrollbar_button_color=UITheme.SURFACE_ALT,
            scrollbar_button_hover_color=UITheme.SURFACE_SOFT,
        )
        # Không pack ngay — hiện khi hide_welcome_screen

        # Fix scroll glitch: force redraw sau mỗi lần scroll
        self.after(500, self._setup_chat_scroll_fix)
        
        # Setup drag and drop cho chat area và right container
        self.setup_drag_and_drop()

        # Welcome container (giữa, expand) — hiện khi startup
        self.welcome_container = CTkFrame(self.right_container, fg_color=UITheme.BG)
        self.welcome_container.pack(side="top", fill="both", expand=True)

        # File area (hidden by default)
        self.file_area = CTkFrame(self.right_container, fg_color=UITheme.BG)
    
    def _setup_chat_scroll_fix(self):
        """Bind scroll events để force redraw, tránh glitch khi kéo nhanh"""
        try:
            canvas = self.chat_area._parent_canvas
            if not canvas.winfo_exists():
                return

            self._scroll_redraw_id = None

            def _force_redraw(event=None):
                # Debounce: chỉ redraw 1 lần sau 30ms kể từ lần scroll cuối
                if self._scroll_redraw_id:
                    try:
                        self.after_cancel(self._scroll_redraw_id)
                    except Exception:
                        pass
                self._scroll_redraw_id = self.after(30, _do_redraw)

            def _do_redraw():
                self._scroll_redraw_id = None
                try:
                    if self.chat_area.winfo_exists():
                        self.chat_area.update_idletasks()
                        # Force redraw toàn bộ canvas
                        canvas = self.chat_area._parent_canvas
                        if canvas.winfo_exists():
                            canvas.update_idletasks()
                            # Trick: scroll 0px để trigger re-render
                            canvas.event_generate("<Configure>")
                except Exception:
                    pass

            # Bind trên canvas và frame bên trong
            inner = self.chat_area._scrollbar_frame if hasattr(self.chat_area, '_scrollbar_frame') else None
            for widget in [canvas, self.chat_area]:
                try:
                    widget.bind("<MouseWheel>", _force_redraw, add="+")
                    widget.bind("<Button-4>",   _force_redraw, add="+")
                    widget.bind("<Button-5>",   _force_redraw, add="+")
                except Exception:
                    pass

        except Exception as e:
            pass

    def create_input_area(self):
        """Create message input area - kiểu Claude.ai: box 2 tầng, bo tròn lớn"""
        self.input_container = CTkFrame(self.right_container, fg_color=UITheme.BG)

        # Outer padding wrapper — canh giữa, không rộng full
        wrap = CTkFrame(self.input_container, fg_color=UITheme.BG)
        wrap.pack(fill="x", padx=60, pady=(4, 6))

        # ── Hộp chính — bo tròn to, 2 tầng bên trong ──
        _pro_ui = (getattr(self, "ui_mode", "free") == "pro") and self.is_pro_user()
        _is_light = UITheme.is_light()

        # Border theo theme và pro
        if _pro_ui:
            _border_col = "#1a3a5c"
        elif _is_light:
            _border_col = UITheme.INPUT_BORDER
        else:
            _border_col = "#3a3a3a"

        _input_bg = UITheme.INPUT_BG if _is_light else "#2b2b2b"

        input_frame = CTkFrame(
            wrap,
            fg_color=_input_bg,
            corner_radius=22,
            border_width=1,
            border_color=_border_col,
        )
        input_frame.pack(fill="x")
        self._input_frame_ref = input_frame  # lưu ref để _refresh_attachment_strip dùng

        # ── Attachment preview strip — NẰM BÊN TRONG input_frame, trên entry ──
        self.attachment_strip = CTkFrame(
            input_frame,
            fg_color="transparent",
            corner_radius=0,
        )
        # Không pack ngay — chỉ hiện khi có file
        self.attachment_chips_frame = CTkFrame(self.attachment_strip, fg_color="transparent")
        self.attachment_chips_frame.pack(fill="x", padx=12, pady=(10, 0))

        # ── TẦNG 1: Ô nhập text — tự mở rộng nhiều dòng ─────────────
        entry_row = CTkFrame(input_frame, fg_color="transparent")
        entry_row.pack(fill="x", padx=16, pady=(12, 4))

        _text_color = UITheme.TEXT
        _ph_color   = UITheme.MUTED

        self.entry = tk.Text(
            entry_row,
            font=("Segoe UI", 14),
            bg=_input_bg,
            fg=_text_color,
            insertbackground=_text_color,
            selectbackground=UITheme.ACCENT,
            selectforeground="#ffffff",
            relief="flat",
            bd=0,
            highlightthickness=0,
            wrap="word",        # Tự xuống dòng khi đầy
            height=1,
            padx=2,
            pady=2,
            undo=True,
        )
        self.entry.pack(fill="x")
        self._entry_disabled = False

        # ── Auto-resize: đếm số dòng hiển thị (bao gồm wrap) ──
        def _auto_resize(e=None):
            if self._entry_disabled:
                return
            try:
                # Cập nhật widget trước rồi đo
                self.entry.update_idletasks()
                # Đếm tổng dòng hiển thị (có wrap)
                display_lines = int(self.entry.count("1.0", "end", "displaylines")[0])
                new_h = max(1, min(display_lines, 6))
                if int(self.entry.cget("height")) != new_h:
                    self.entry.config(height=new_h)
            except Exception:
                pass

        # ── Lưu method gốc của tk.Text TRƯỚC khi patch ──
        _tk_get    = self.entry.get     # tk.Text.get(index1, index2)
        _tk_delete = self.entry.delete  # tk.Text.delete(index1, index2)
        _tk_insert = self.entry.insert  # tk.Text.insert(index, text)

        # ── Enter gửi, KHÔNG xuống dòng ──
        # Dùng EntryNoReturn tag TRƯỚC tag "Text" để chặn \n trước khi Text xử lý
        def _on_return(e):
            self.send_message()
            return "break"

        self.entry.bind_class("EntryNoReturn", "<Return>", _on_return)
        _tags = list(self.entry.bindtags())
        if "EntryNoReturn" not in _tags:
            if "Text" in _tags:
                _tags.insert(_tags.index("Text"), "EntryNoReturn")
            else:
                _tags.insert(0, "EntryNoReturn")
            self.entry.bindtags(_tags)

        self.entry.bind("<KeyRelease>", _auto_resize)
        self.entry.bind("<Configure>",  _auto_resize)
        # Chặn right-click system menu trên tk.Text
        self.entry.bind("<Button-3>", lambda e: "break")
        self.entry.bind("<Button-2>", lambda e: "break")

        # ── Patch API tương thích với code cũ (CTkEntry style) ──
        # QUAN TRỌNG: dùng _tk_* (method gốc) để tránh vòng lặp đệ quy

        def _entry_get(*args):
            # Bỏ qua args từ tk internal calls, luôn trả toàn bộ text
            return _tk_get("1.0", "end-1c")

        def _entry_delete(start=None, end=None):
            was_disabled = self._entry_disabled
            if was_disabled:
                self.entry.config(state="normal")
            _tk_delete("1.0", "end")
            self.entry.config(height=1)
            if was_disabled:
                self.entry.config(state="disabled")

        def _entry_insert(pos, text):
            was_disabled = self._entry_disabled
            if was_disabled:
                self.entry.config(state="normal")
            _tk_delete("1.0", "end")
            _tk_insert("1.0", text)
            _auto_resize()
            if was_disabled:
                self.entry.config(state="disabled")

        def _entry_configure(**kwargs):
            state = kwargs.get("state")
            if state == "disabled":
                self._entry_disabled = True
                self.entry.config(state="disabled", fg=_ph_color)
            elif state == "normal":
                self._entry_disabled = False
                self.entry.config(state="normal", fg=_text_color)
                # Đảm bảo tag EntryNoReturn vẫn còn sau khi re-enable
                try:
                    tags = list(self.entry.bindtags())
                    if "EntryNoReturn" not in tags:
                        if "Text" in tags:
                            tags.insert(tags.index("Text"), "EntryNoReturn")
                        else:
                            tags.insert(0, "EntryNoReturn")
                        self.entry.bindtags(tags)
                except Exception:
                    pass
            if kwargs.get("placeholder_text") is not None:
                pass

        self.entry.get       = _entry_get        # type: ignore
        self.entry.delete    = _entry_delete     # type: ignore
        self.entry.insert    = _entry_insert     # type: ignore
        self.entry.configure = _entry_configure  # type: ignore

        # ── TẦNG 2: Toolbar dưới ─────────────────────────────
        toolbar_row = CTkFrame(input_frame, fg_color="transparent")
        toolbar_row.pack(fill="x", padx=10, pady=(0, 10))

        # Bên trái: nút +
        CTkButton(
            toolbar_row,
            text="+",
            width=32,
            height=32,
            font=ctk.CTkFont("Segoe UI", 18, "bold"),
            fg_color="transparent",
            hover_color="#3a3a3a",
            text_color="#888888",
            corner_radius=8,
            command=self.show_quick_actions,
        ).pack(side="left", padx=(2, 0))

        # Bên trái (kế +): badge Web Search cho Pro, lượt còn lại cho Free
        if _pro_ui:
            CTkLabel(
                toolbar_row,
                text="🌐 Web Search",
                font=ctk.CTkFont("Segoe UI", 10),
                text_color="#4a9eff",
            ).pack(side="left", padx=(8, 0))
        else:
            _slm_ref = getattr(self, "search_limit_manager", None)
            if _slm_ref:
                _rem = _slm_ref.remaining()
                _lbl = f"🔍 {_rem}/20 lượt" if _rem > 0 else f"🔍 Hết lượt hôm nay"
                _col = "#555555" if _rem > 5 else ("#ff6b6b" if _rem == 0 else "#ffaa44")
                CTkLabel(
                    toolbar_row,
                    text=_lbl,
                    font=ctk.CTkFont("Segoe UI", 10),
                    text_color=_col,
                ).pack(side="left", padx=(8, 0))

        # Bên phải: send icon
        right_tools = CTkFrame(toolbar_row, fg_color="transparent")
        right_tools.pack(side="right")

        # Model selector ẩn (vẫn lưu ref để cập nhật nếu cần)
        self.model_btn = None

        # Nút gửi — icon sóng âm khi idle, mũi tên khi có text
        self.send_btn = CTkButton(
            right_tools,
            text="⏎",
            width=32,
            height=32,
            font=ctk.CTkFont("Segoe UI", 13),
            fg_color="transparent",
            hover_color="#3a3a3a",
            text_color="#888888",
            corner_radius=8,
            command=self.send_message,
        )
        self.send_btn.pack(side="left", padx=(0, 2))

        # Cập nhật icon send khi có/không có text
        def _on_entry_change(*_):
            has_text = bool(self.entry.get().strip())
            self.send_btn.configure(
                text="➤" if has_text else "⏎",
                text_color=UITheme.ACCENT if has_text else "#888888",
            )
        self.entry.bind("<KeyRelease>", _on_entry_change, add="+")

        # ── Disclaimer text bên dưới hộp ──
        self._footer_notice_lbl = CTkLabel(
            wrap,
            text=_t("APP_ERROR_NOTICE"),
            font=ctk.CTkFont("Segoe UI", 10),
            text_color=UITheme.MUTED,
        ).pack(pady=(5, 2))

    def _show_model_selector(self):
        """Dropdown chọn provider/model"""
        if not self.model_btn:
            return
        menu_win = tk.Toplevel(self)
        menu_win.overrideredirect(True)
        menu_win.attributes("-topmost", True)
        menu_win.configure(bg="#2b2b2b")

        # Vị trí ngay trên nút model
        try:
            bx = self.model_btn.winfo_rootx()
            by = self.model_btn.winfo_rooty()
            menu_win.geometry(f"180x{len(AI_PROVIDERS)*40}+{bx}+{by - len(AI_PROVIDERS)*40 - 4}")
        except Exception:
            menu_win.geometry("180x80+100+100")

        frame = CTkFrame(menu_win, fg_color="#2b2b2b", corner_radius=10,
                         border_width=1, border_color="#3a3a3a")
        frame.pack(fill="both", expand=True, padx=1, pady=1)

        for pid, pdata in AI_PROVIDERS.items():
            _pid_ref = pid
            _name = pdata["DISPLAY_NAME"]
            _short_n = _name.split("(")[-1].replace(")", "").strip() if "(" in _name else _name.split()[-1]

            def _select(p=_pid_ref, s=_short_n):
                self.settings_manager.set_provider(p)
                self.model_btn.configure(text=f"{s}  ∨")
                menu_win.destroy()

            CTkButton(
                frame,
                text=_name,
                font=ctk.CTkFont("Segoe UI", 11),
                fg_color="transparent",
                hover_color="#3a3a3a",
                text_color="#cccccc",
                anchor="w",
                height=36,
                command=_select,
            ).pack(fill="x", padx=4, pady=2)

        # Đóng khi click ra ngoài
        menu_win.bind("<FocusOut>", lambda e: menu_win.destroy())
    
    def setup_drag_and_drop(self):
        """Drag-drop disabled - use upload button instead"""
        return
    
    def on_drag_enter(self, event):
        """Visual feedback when dragging file over window"""
        try:
            # Thêm overlay để hiển thị khu vực drop
            if not hasattr(self, 'drop_overlay'):
                self.drop_overlay = CTkFrame(
                    self.right_container,
                    fg_color=UITheme.ACCENT,
                    corner_radius=0,
                )
                self.drop_overlay.place(relx=0, rely=0, relwidth=1, relheight=1)
                
                # Label thông báo
                overlay_content = CTkFrame(self.drop_overlay, fg_color="transparent")
                overlay_content.place(relx=0.5, rely=0.5, anchor="center")
                
                CTkLabel(
                    overlay_content,
                    text="📎",
                    font=ctk.CTkFont("Segoe UI", 60),
                    text_color="white",
                ).pack(pady=(0, 16))
                
                CTkLabel(
                    overlay_content,
                    text=_t("CHAT_ATTACH_HINT"),
                    font=ctk.CTkFont("Segoe UI", 18, "bold"),
                    text_color="white",
                ).pack()
                
                CTkLabel(
                    overlay_content,
                    text=_t("CHAT_ATTACH_SUPPORT"),
                    font=ctk.CTkFont("Segoe UI", 12),
                    text_color="white",
                ).pack(pady=(8, 0))
                
                # Set opacity
                self.drop_overlay.lift()
        except Exception as e:
            pass
    
    def on_drag_leave(self, event):
        """Remove visual feedback when drag leaves window"""
        try:
            if hasattr(self, 'drop_overlay'):
                self.drop_overlay.destroy()
                delattr(self, 'drop_overlay')
        except Exception as e:
            pass
    
    def on_drop(self, event):
        """Handle file drop event"""
        try:
            # Remove overlay
            if hasattr(self, 'drop_overlay'):
                self.drop_overlay.destroy()
                delattr(self, 'drop_overlay')
            
            # Get dropped files
            files = event.data
            
            # Parse file paths (tkinterdnd2 format)
            if isinstance(files, str):
                # Remove curly braces and split
                files = files.strip('{}')
                # Split by } { for multiple files
                if '} {' in files:
                    file_list = files.split('} {')
                else:
                    file_list = [files]
            else:
                file_list = [str(files)]
            
            
            # Process each file
            for filepath in file_list:
                filepath = filepath.strip().strip('{}').strip('"').strip("'")
                if filepath and os.path.exists(filepath):
                    self.process_dropped_file(filepath)
                else:
                    pass
        
        except Exception as e:
            pass
            messagebox.showerror("Lỗi", f"Không thể xử lý file: {e}")
    
    def process_dropped_file(self, filepath: str):
        """Process a single dropped file"""
        try:
            pass
            
            # Check file size (max 10MB)
            file_size = os.path.getsize(filepath)
            if file_size > 10 * 1024 * 1024:
                messagebox.showerror("Lỗi", "File quá lớn! Tối đa 10MB.")
                return
            
            # Determine file type
            ext = os.path.splitext(filepath)[1].lower()
            
            if ext in ['.png', '.jpg', '.jpeg', '.gif', '.bmp', '.webp']:
                # Image file
                file_info = self.file_manager.load_image(filepath)
                if file_info:
                    self.file_manager.add_file(file_info)
                    self.pending_attachments.append({
                        "type": "image",
                        "name": os.path.basename(filepath),
                        "file_info": file_info,
                    })
            else:
                # Text or code file
                file_info = self.file_manager.load_file(filepath)
                if file_info:
                    self.file_manager.add_file(file_info)
                    self.pending_attachments.append({
                        "type": "file",
                        "name": os.path.basename(filepath),
                        "file_info": file_info,
                    })
            
            # Refresh attachment display - check if on welcome screen
            is_welcome = self.welcome_frame is not None
            if is_welcome:
                # Ở welcome screen → hiện chip ở đó
                self._refresh_welcome_attachment_strip()
                if hasattr(self, 'welcome_entry') and self.welcome_entry.winfo_exists():
                    self.welcome_entry.focus_set()
            else:
                # Ở chat screen → hiện attachment strip bình thường
                self._refresh_attachment_strip()
                if hasattr(self, 'entry') and self.entry.winfo_exists():
                    self.entry.focus_set()
            
        
        except Exception as e:
            pass
            messagebox.showerror("Lỗi", f"Không thể xử lý file: {e}")
    
    def show_welcome_screen(self):
        """Show welcome screen - rendered in welcome_container (not scrollable frame)"""
        # Check UI mode để hiển thị giao diện phù hợp
        if self.is_pro_user() and self.ui_mode == "pro":
            self.show_pro_welcome_screen()
        else:
            self.show_free_welcome_screen()
    
    def show_free_welcome_screen(self):
        """Show FREE welcome screen - giao diện mặc định"""
        # Xóa chat cũ nếu có
        for widget in self.chat_area.winfo_children():
            widget.destroy()
        
        # Ẩn chat_area và input trước
        self.chat_area.pack_forget()
        self.input_container.pack_forget()
        
        # Hiện welcome_container
        self.welcome_container.pack(side="top", fill="both", expand=True)
        
        # Xóa nội dung welcome cũ
        for widget in self.welcome_container.winfo_children():
            widget.destroy()
        
        self.welcome_frame = self.welcome_container
        self._is_showing_welcome = True   # Flag để _refresh_ui_language biết cần rebuild
        
        # ── Content block căn giữa bằng place ──
        content = CTkFrame(self.welcome_container, fg_color="transparent")
        content.place(relx=0.5, rely=0.46, anchor="center")
        
        # Greeting
        username = getattr(self, 'auth_manager', None) and self.auth_manager.get_username() or '' if hasattr(self, 'auth_manager') else ""
        greeting = f"Xin chào, {username}!" if username else "Tôi có thể giúp gì cho bạn?"
        
        CTkLabel(
            content,
            text=greeting,
            font=ctk.CTkFont("Segoe UI", 30, "bold"),
            text_color=UITheme.TEXT,
        ).pack(pady=(0, 28))
        
        # ── Input box cố định kích thước như gốc ──
        self.welcome_input_box = CTkFrame(
            content,
            fg_color=UITheme.SURFACE_ALT,
            corner_radius=16,
            border_width=1,
            border_color=UITheme.BORDER,
            width=680,
            height=108,
        )
        self.welcome_input_box.pack()
        self.welcome_input_box.pack_propagate(False)
        input_box = self.welcome_input_box

        # ── Attachment strip — NẰM BÊN TRONG input_box, trên entry ──
        self.welcome_attachment_outer = CTkFrame(
            input_box,
            fg_color="transparent",
            corner_radius=0,
        )
        # Không pack ngay — chỉ hiện khi có file
        self.welcome_attachment_strip = self.welcome_attachment_outer  # alias
        self.welcome_chips_frame = CTkFrame(self.welcome_attachment_outer, fg_color="transparent")
        self.welcome_chips_frame.pack(fill="x", padx=12, pady=(10, 0))

        # Entry text
        self.welcome_entry = CTkEntry(
            input_box,
            placeholder_text=_t("WELCOME_INPUT_PH"),
            font=ctk.CTkFont("Segoe UI", 14),
            fg_color="transparent",
            border_width=0,
            text_color=UITheme.TEXT,
            placeholder_text_color=UITheme.MUTED,
            height=50,
        )
        self.welcome_entry.pack(fill="x", padx=18, pady=(12, 0))
        
        # Bottom row: nút + bên trái, nút gửi bên phải
        bottom = CTkFrame(input_box, fg_color="transparent")
        bottom.pack(fill="x", padx=12, pady=(4, 12))
        
        CTkButton(
            bottom,
            text="+",
            width=34, height=34,
            font=ctk.CTkFont("Segoe UI", 18, "bold"),
            fg_color=UITheme.SURFACE_SOFT,
            hover_color=UITheme.BORDER,
            text_color=UITheme.MUTED,
            corner_radius=17,
            command=self.show_quick_actions,
        ).pack(side="left")
        
        send_btn_w = CTkButton(
            bottom,
            text="➤",
            width=38, height=38,
            font=ctk.CTkFont("Segoe UI", 14, "bold"),
            fg_color=UITheme.ACCENT,
            hover_color=UITheme.ACCENT_HOVER,
            corner_radius=19,
        )
        send_btn_w.pack(side="right")
        
        def send_from_welcome(e=None):
            message = self.welcome_entry.get().strip()
            # Cho phép gửi nếu có text hoặc có file đính kèm
            if not message and not getattr(self, 'pending_attachments', []):
                return
            self.welcome_entry.delete(0, "end")
            # Bắt buộc tạo session mới — không ghép vào session cũ
            self.memory.current_session_id = None
            self.memory.conversation_history = []
            # FIX: ẩn welcome, xóa entry sạch, rồi gọi _do_send_message trực tiếp
            # Không nhét vào entry rồi gọi send_message() vì dễ bị race condition
            try:
                self.entry.delete(0, "end")
            except Exception:
                pass
            self.hide_welcome_screen()
            self.update_idletasks()
            # Gọi trực tiếp với message đã lấy — bỏ qua bước đọc entry
            self.is_streaming = True
            self.disable_input()
            def _go(m=message):
                try:
                    ban_info = self.auth_manager.check_ban(use_cache=True)
                    if ban_info.get("is_banned"):
                        reason = ban_info.get("ban_reason") or "Vi phạm điều khoản sử dụng"
                        self.is_streaming = False
                        self._safe_after(0, self.enable_input)
                        banned_at = ban_info.get("banned_at", "")
                        self._safe_after(0, lambda r=reason, b=banned_at: self._show_ban_screen_on_startup(r, b))
                        return
                except Exception:
                    pass
                self._safe_after(0, lambda m2=m: self._do_send_message(m2))
            import threading as _t
            _t.Thread(target=_go, daemon=True).start()
        
        send_btn_w.configure(command=send_from_welcome)
        self.welcome_entry.bind("<Return>", send_from_welcome)

        # Vẽ lại attachment strip nếu đã có file pending
        self._refresh_welcome_attachment_strip()
        
        # ── Suggestion chips ──
        chips = CTkFrame(content, fg_color="transparent")
        chips.pack(pady=(16, 0))
        
        for chip_text in ["</> Code", "✏️ Viết lách", "📚 Học tập", "☕ Cuộc sống", "💡 Ý tưởng"]:
            def make_cmd(txt=chip_text):
                def cmd():
                    parts = txt.split(" ", 1)
                    clean = parts[1] if len(parts) > 1 else txt
                    self.welcome_entry.delete(0, "end")
                    self.welcome_entry.insert(0, clean + ": ")
                    self.welcome_entry.focus()
                return cmd
            CTkButton(
                chips,
                text=chip_text,
                font=ctk.CTkFont("Segoe UI", 11),
                height=34,
                fg_color=UITheme.SURFACE_ALT,
                hover_color=UITheme.SURFACE_SOFT,
                text_color=UITheme.MUTED,
                corner_radius=17,
                border_width=1,
                border_color=UITheme.BORDER,
                command=make_cmd(chip_text),
            ).pack(side="left", padx=5)
        
        self.welcome_entry.focus()
    
    def show_pro_welcome_screen(self):
        """Show PRO welcome screen - giao diện mới, đẹp hơn với nhiều tính năng"""
        # Xóa chat cũ
        for widget in self.chat_area.winfo_children():
            widget.destroy()
        
        # Ẩn chat_area và input
        self.chat_area.pack_forget()
        self.input_container.pack_forget()
        
        # Hiện welcome_container
        self.welcome_container.pack(side="top", fill="both", expand=True)
        
        # Xóa nội dung cũ
        for widget in self.welcome_container.winfo_children():
            widget.destroy()
        
        self.welcome_frame = self.welcome_container
        self._is_showing_welcome = True   # Flag để _refresh_ui_language biết cần rebuild
        
        # ── PRO UI: Layout với gradient background ──
        bg_frame = CTkFrame(self.welcome_container, fg_color=UITheme.BG)
        bg_frame.pack(fill="both", expand=True)
        
        # Content area
        content = CTkFrame(bg_frame, fg_color="transparent")
        content.place(relx=0.5, rely=0.42, anchor="center")
        
        # ── PRO Badge ──
        pro_badge_frame = CTkFrame(content, fg_color=UITheme.ACCENT, corner_radius=20, height=32)
        pro_badge_frame.pack(pady=(0, 16))
        pro_badge_frame.pack_propagate(False)
        
        CTkLabel(
            pro_badge_frame,
            text="✨ PRO MODE  •  🌐 Web Search ON",
            font=ctk.CTkFont("Segoe UI", 11, "bold"),
            text_color="white",
        ).pack(padx=16, pady=6)
        
        # ── Greeting ──
        username = getattr(self, 'auth_manager', None) and self.auth_manager.get_username() or '' if hasattr(self, 'auth_manager') else ""
        greeting = f"Xin chào, {username}!" if username else "Sẵn sàng sáng tạo?"
        
        CTkLabel(
            content,
            text=greeting,
            font=ctk.CTkFont("Segoe UI", 36, "bold"),
            text_color=UITheme.ACCENT,
        ).pack(pady=(0, 8))
        
        self._welcome_tagline_lbl = CTkLabel(
            content,
            text=_t("WELCOME_PRO_TAGLINE"),
            font=ctk.CTkFont("Segoe UI", 13),
            text_color=UITheme.MUTED,
        )
        self._welcome_tagline_lbl.pack(pady=(0, 32))
        
        # ── PRO Input Box ──
        self.welcome_input_box = CTkFrame(
            content,
            fg_color=UITheme.SURFACE,
            corner_radius=20,
            border_width=2,
            border_color=UITheme.ACCENT,
            width=900,
            height=72,
        )
        self.welcome_input_box.pack(fill="x", padx=20)
        self.welcome_input_box.pack_propagate(False)
        input_box = self.welcome_input_box

        # ── Attachment strip — NẰM BÊN TRONG input_box trên entry ──
        self.welcome_attachment_outer = CTkFrame(
            input_box,
            fg_color="transparent",
            corner_radius=0,
        )
        self.welcome_attachment_strip = self.welcome_attachment_outer
        self.welcome_chips_frame = CTkFrame(self.welcome_attachment_outer, fg_color="transparent")
        self.welcome_chips_frame.pack(fill="x", padx=12, pady=(10, 0))
        
        # Entry text
        self.welcome_entry = CTkEntry(
            input_box,
            placeholder_text="✨ Hỏi bất kỳ điều gì... (Pro Mode)",
            font=ctk.CTkFont("Segoe UI", 17),
            fg_color="transparent",
            border_width=0,
            text_color=UITheme.TEXT,
            placeholder_text_color=UITheme.MUTED,
            height=44,
        )
        self.welcome_entry.pack(side="left", fill="both", expand=True, padx=24, pady=16)
        
        # Button row
        btn_row = CTkFrame(input_box, fg_color="transparent")
        btn_row.pack(side="right", padx=12)
        
        # Upload button
        upload_btn = CTkButton(
            btn_row,
            text="📎",
            width=44,
            height=44,
            font=ctk.CTkFont("Segoe UI", 18),
            fg_color=UITheme.SURFACE_ALT,
            hover_color=UITheme.SURFACE_SOFT,
            text_color=UITheme.ACCENT,
            corner_radius=22,
            command=self.upload_any_file,
        )
        upload_btn.pack(side="left", padx=4)
        
        # Send button
        send_btn_w = CTkButton(
            btn_row,
            text="→",
            width=44,
            height=44,
            font=ctk.CTkFont("Segoe UI", 20, "bold"),
            fg_color=UITheme.ACCENT,
            hover_color=UITheme.ACCENT_HOVER,
            text_color="white",
            corner_radius=22,
        )
        send_btn_w.pack(side="left", padx=4)
        
        def send_from_welcome(e=None):
            message = self.welcome_entry.get().strip()
            if not message and not getattr(self, 'pending_attachments', []):
                return
            self.welcome_entry.delete(0, "end")
            # Bắt buộc tạo session mới — không ghép vào session cũ
            self.memory.current_session_id = None
            self.memory.conversation_history = []
            # FIX: ẩn welcome, xóa entry sạch, rồi gọi _do_send_message trực tiếp
            try:
                self.entry.delete(0, "end")
            except Exception:
                pass
            self.hide_welcome_screen()
            self.update_idletasks()
            # Gọi trực tiếp với message đã lấy — bỏ qua bước đọc entry
            self.is_streaming = True
            self.disable_input()
            def _go(m=message):
                try:
                    ban_info = self.auth_manager.check_ban(use_cache=True)
                    if ban_info.get("is_banned"):
                        reason = ban_info.get("ban_reason") or "Vi phạm điều khoản sử dụng"
                        self.is_streaming = False
                        self._safe_after(0, self.enable_input)
                        banned_at = ban_info.get("banned_at", "")
                        self._safe_after(0, lambda r=reason, b=banned_at: self._show_ban_screen_on_startup(r, b))
                        return
                except Exception:
                    pass
                self._safe_after(0, lambda m2=m: self._do_send_message(m2))
            import threading as _t
            _t.Thread(target=_go, daemon=True).start()
        
        send_btn_w.configure(command=send_from_welcome)
        self.welcome_entry.bind("<Return>", send_from_welcome)
        
        # Vẽ lại attachment strip
        self._refresh_welcome_attachment_strip()
        
        # ── PRO Feature Cards ──
        cards_container = CTkFrame(content, fg_color="transparent")
        cards_container.pack(pady=(24, 0))
        
        row1 = CTkFrame(cards_container, fg_color="transparent")
        row1.pack(pady=6)
        
        pro_features = [
            ("🚀", "Không giới hạn"),
            ("📁", "Nhiều file"),
            ("⚡", "Siêu nhanh"),
        ]
        
        for icon, title in pro_features:
            card = CTkFrame(row1, fg_color=UITheme.SURFACE, corner_radius=16, width=220, height=100)
            card.pack(side="left", padx=6)
            card.pack_propagate(False)
            
            card_content = CTkFrame(card, fg_color="transparent")
            card_content.pack(expand=True, pady=16)
            
            CTkLabel(
                card_content,
                text=icon,
                font=ctk.CTkFont("Segoe UI", 28),
            ).pack()
            
            CTkLabel(
                card_content,
                text=title,
                font=ctk.CTkFont("Segoe UI", 12, "bold"),
                text_color=UITheme.TEXT,
            ).pack()
        
        self.welcome_entry.focus()
    
    
    def show_welcome_input(self):
        """Deprecated - không cần thiết nữa"""
        pass
    
    def hide_welcome_screen(self):
        """Hide welcome screen, show chat area and input"""
        try:
            self.welcome_container.pack_forget()
        except Exception:
            pass
        self.welcome_frame = None

        # Hiển thị chat_area TRƯỚC (pack side=top), rồi input TRƯỚC side=bottom
        # Lưu ý: pack side=bottom phải pack trước side=top để layout đúng trong right_container
        try:
            if not self.input_container.winfo_ismapped():
                self.input_container.pack(side="bottom", fill="x", padx=0, pady=(0, 4))
        except Exception:
            self.input_container.pack(side="bottom", fill="x", padx=0, pady=(0, 4))

        try:
            if not self.chat_area.winfo_ismapped():
                self.chat_area.pack(side="top", fill="both", expand=True, padx=0, pady=(4, 0))
        except Exception:
            self.chat_area.pack(side="top", fill="both", expand=True, padx=0, pady=(4, 0))
        
        # Force geometry update để đảm bảo chat_area đã hiển thị
        self.update_idletasks()
    
    def _manual_sync(self):
        """Đồng bộ thủ công từ server — người dùng bấm nút 🔄"""
        if getattr(self, '_syncing', False):
            return
        self._syncing = True

        # Đổi text nút thành "Đang đồng bộ..."
        try:
            self._sidebar_sync_btn.configure(text="⏳  Đang đồng bộ...", state="disabled")
        except Exception:
            pass

        def _on_done(ok, msg):
            self._syncing = False
            try:
                self._sidebar_sync_btn.configure(text="🔄  Đồng bộ", state="normal")
            except Exception:
                pass
            if ok:
                self.after(0, self.load_sidebar_history)
                self.after(0, lambda: self._show_toast("✅ Đồng bộ xong!", msg, kind="success"))
            else:
                self.after(0, lambda m=msg: self._show_toast("⚠️ Đồng bộ thất bại", m, kind="error"))

        self.memory.manual_sync_from_server(on_done=_on_done)

    def new_chat(self):
        """Start new chat session"""
        # Reset streaming state khi tạo chat mới
        self.is_streaming = False
        self.enable_input()
        self.memory.start_new_session()
        # Xóa tray đính kèm
        self.pending_attachments = []
        self._refresh_attachment_strip()
        # Ẩn chat_area và input
        self.chat_area.pack_forget()
        self.input_container.pack_forget()
        for widget in self.chat_area.winfo_children():
            widget.destroy()
        self.show_welcome_screen()
        self.load_sidebar_history()
        self._refresh_memory_header()

    def _refresh_memory_header(self):
        """Cập nhật label bộ nhớ trên header sau mỗi thay đổi session"""
        try:
            lbl = getattr(self, "_memory_header_label", None)
            if not lbl or not lbl.winfo_exists():
                return
            _msg_count = len(self.memory.conversation_history)
            _is_pro = self.is_pro_user()
            if _is_pro:
                _mem_text = f"🧠 Nhớ toàn bộ {_msg_count} tin nhắn (Pro) | 💾 Tự động lưu"
            else:
                _mem_text = f"🧠 Nhớ {min(_msg_count, 50)}/{_msg_count} tin nhắn | 💾 Tự động lưu"
            lbl.configure(text=_mem_text)
        except Exception:
            pass
    
    def load_sidebar_history(self):
        """Load session history in sidebar — v2: Pinned sessions lên đầu"""
        self._refresh_memory_header()
        for widget in self.history_frame.winfo_children():
            if widget != self.loading_indicator:
                widget.destroy()

        if not self.memory.chat_sessions:
            CTkLabel(
                self.history_frame,
                text=_t("SIDEBAR_NO_HISTORY"),
                font=ctk.CTkFont("Segoe UI", 11),
                text_color=UITheme.MUTED,
            ).pack(pady=20)
            return

        today     = datetime.now().date()
        yesterday = today - timedelta(days=1)

        def _date_bucket(s):
            try:
                d = datetime.fromisoformat(s.timestamp).date()
                if d == today:     return 0
                if d == yesterday: return 1
                return 2
            except Exception:
                return 2

        # ── Tách pinned (starred) ra riêng ─────────────────────
        pinned    = [s for s in self.memory.chat_sessions if getattr(s, 'starred', False)]
        unpinned  = [s for s in self.memory.chat_sessions if not getattr(s, 'starred', False)]

        today_s, yesterday_s, older_s = [], [], []
        for s in unpinned:
            b = _date_bucket(s)
            if b == 0:   today_s.append(s)
            elif b == 1: yesterday_s.append(s)
            else:        older_s.append(s)

        def _section_label(text, color=None):
            CTkLabel(
                self.history_frame,
                text=text,
                font=ctk.CTkFont("Segoe UI", 10),
                text_color=color or UITheme.MUTED,
                anchor="w",
            ).pack(fill="x", padx=8, pady=(10, 2))

        # ── Hiện pinned sessions trước ─────────────────────────
        if pinned:
            _section_label("📌 Đã ghim", UITheme.PIN_COLOR)
            for s in pinned:
                self.create_history_item(s)
            CTkFrame(self.history_frame, height=1, fg_color=UITheme.BORDER).pack(
                fill="x", padx=8, pady=(6, 0)
            )

        # ── Normal sections ────────────────────────────────────
        if today_s:
            _section_label("Hôm nay")
            for s in today_s:     self.create_history_item(s)
        if older_s:
            _section_label("Trước đó")
            for s in older_s:     self.create_history_item(s)
        if yesterday_s:
            _section_label("Hôm qua")
            for s in yesterday_s: self.create_history_item(s)

        self.loading_indicator.pack_forget()

    def create_history_item(self, session: ChatSession):
        """Session item — v2: hiện badge pin, style đẹp hơn"""
        is_current = session.id == self.memory.current_session_id
        is_pinned  = getattr(session, 'starred', False)
        bg_normal  = UITheme.SURFACE_ALT if is_current else "transparent"
        bg_hover   = UITheme.SURFACE_ALT

        # Hiển thị tên: thêm dấu ghim nếu có
        raw_title  = session.title if len(session.title) <= 26 else session.title[:24] + "…"
        title      = raw_title

        row = CTkFrame(self.history_frame, fg_color=bg_normal, corner_radius=8, height=38)
        row.pack(fill="x", pady=1)
        row.pack_propagate(False)

        # Pin strip bên trái nếu ghim
        if is_pinned:
            pin_strip = CTkFrame(row, width=3, fg_color=UITheme.PIN_COLOR, corner_radius=2)
            pin_strip.pack(side="left", fill="y", padx=(2, 0), pady=4)

        # Nút chat
        chat_btn = CTkButton(
            row,
            text=f"  {title}",
            font=ctk.CTkFont("Segoe UI", 11),
            height=34,
            fg_color="transparent",
            hover_color=bg_hover,
            text_color=UITheme.TEXT,
            anchor="w",
            corner_radius=8,
            command=lambda sid=session.id: self.load_session(sid),
        )
        chat_btn.pack(side="left", fill="x", expand=True, padx=(2, 0))

        # Nút "..." menu
        more_btn = CTkButton(
            row,
            text="···",
            font=ctk.CTkFont("Segoe UI", 13, "bold"),
            width=26, height=26,
            fg_color="transparent",
            hover_color=UITheme.BORDER,
            text_color=bg_normal if bg_normal != "transparent" else UITheme.SURFACE,
            corner_radius=6,
            command=lambda s=session, r=row: self._show_session_menu(s, r),
        )
        more_btn.pack(side="right", padx=(0, 2))

        # ── Hover handlers ────────────────────────────────────
        def _enter(e):
            row.configure(fg_color=bg_hover)
            more_btn.configure(text_color=UITheme.MUTED)

        def _leave(e):
            row.configure(fg_color=bg_normal)
            more_btn.configure(text_color=bg_normal if bg_normal != "transparent" else UITheme.SURFACE)

        for w in [row, chat_btn, more_btn]:
            w.bind("<Enter>", _enter)
            w.bind("<Leave>", _leave)

    def _show_session_menu(self, session: ChatSession, anchor_widget):
        """Hiện popup menu chỉnh sửa đoạn chat — v2: thêm Export + Pin"""
        # Đóng menu cũ nếu có
        if hasattr(self, '_active_popup') and self._active_popup and self._active_popup.winfo_exists():
            try:
                self._active_popup.destroy()
            except Exception:
                pass
        
        popup = tk.Toplevel(self)
        popup.wm_overrideredirect(True)
        popup.configure(bg="#0e1928")
        popup.transient(self)
        try:
            popup.lift(self)
        except Exception:
            pass

        self._active_popup = popup

        anchor_widget.update_idletasks()
        x = anchor_widget.winfo_rootx() + anchor_widget.winfo_width()
        y = anchor_widget.winfo_rooty()

        frame = CTkFrame(popup, fg_color=UITheme.SURFACE_ALT,
                         corner_radius=10, border_width=1,
                         border_color=UITheme.BORDER)
        frame.pack(fill="both", expand=True, padx=1, pady=1)

        def _item(icon, label, cmd, color=None):
            tc = color or UITheme.TEXT
            b = CTkButton(
                frame,
                text=f"{icon}  {label}",
                font=ctk.CTkFont("Segoe UI", 11),
                height=32,
                fg_color="transparent",
                hover_color=UITheme.SURFACE_SOFT,
                text_color=tc,
                anchor="w",
                corner_radius=6,
                command=lambda: (popup.destroy(), cmd()),
            )
            b.pack(fill="x", padx=6, pady=2)

        def _rename():
            self._rename_session(session)

        # ── Pin / Unpin ──
        is_pinned = getattr(session, 'starred', False)
        pin_icon  = "📌" if not is_pinned else "📍"
        pin_label = "Ghim đoạn chat" if not is_pinned else "Bỏ ghim"

        def _toggle_pin():
            session.starred = not session.starred
            self.memory.save_memory()
            self.load_sidebar_history()
            status = "đã ghim" if session.starred else "đã bỏ ghim"
            self._show_toast("📌 Ghim chat", f"Đoạn chat {status}.")

        # ── Export chat ──
        def _export():
            self._export_session_dialog(session)

        def _delete():
            try:
                popup.destroy()
            except Exception:
                pass
            def _do_confirm():
                confirmed = messagebox.askyesno(
                    "Xóa đoạn chat",
                    f"Xóa \"{session.title}\"?\nHành động này không thể hoàn tác."
                )
                if confirmed:
                    self.memory.delete_session(session.id)
                    for widget in self.chat_area.winfo_children():
                        widget.destroy()
                    self.chat_area.pack_forget()
                    self.input_container.pack_forget()
                    self.show_welcome_screen()
                    self.load_sidebar_history()
            self.after(150, _do_confirm)

        _item("✏", "Đổi tên", _rename)
        _item(pin_icon, pin_label, _toggle_pin, UITheme.PIN_COLOR if not is_pinned else UITheme.MUTED)
        _item("📤", "Xuất / Export", _export)

        # Separator
        CTkFrame(frame, height=1, fg_color=UITheme.BORDER).pack(fill="x", padx=8, pady=2)

        b_del = CTkButton(
            frame,
            text="🗑  Xóa",
            font=ctk.CTkFont("Segoe UI", 11),
            height=32,
            fg_color="transparent",
            hover_color=UITheme.SURFACE_SOFT,
            text_color=UITheme.DANGER,
            anchor="w",
            corner_radius=6,
            command=_delete,
        )
        b_del.pack(fill="x", padx=6, pady=2)

        # Đóng khi click ra ngoài - dùng bind trên root, unbind khi popup đóng
        def _outside(e):
            try:
                if not popup.winfo_exists():
                    self.unbind("<Button-1>", _outside_id)
                    return
                wx, wy = popup.winfo_rootx(), popup.winfo_rooty()
                ww, wh = popup.winfo_width(), popup.winfo_height()
                if not (wx <= e.x_root <= wx + ww and wy <= e.y_root <= wy + wh):
                    try: self.unbind("<Button-1>", _outside_id)
                    except: pass
                    popup.destroy()
            except Exception:
                pass

        _outside_id = self.bind("<Button-1>", _outside, add="+")
        popup.bind("<Escape>", lambda e: popup.destroy())

        def _on_popup_destroy(e=None):
            try: self.unbind("<Button-1>", _outside_id)
            except: pass
        popup.bind("<Destroy>", _on_popup_destroy)

        popup.update_idletasks()
        w = frame.winfo_reqwidth() + 4
        h = frame.winfo_reqheight() + 4
        sw = popup.winfo_screenwidth()
        sh = popup.winfo_screenheight()
        if x + w > sw:
            x = x - anchor_widget.winfo_width() - w
        if y + h > sh:
            y = sh - h - 4
        popup.geometry(f"{w}x{h}+{x}+{y}")

        # Hiện popup
        popup.deiconify()
        popup.lift()

    def _export_session_dialog(self, session: ChatSession):
        """Dialog xuất đoạn chat ra file TXT / JSON / Markdown"""
        win = ctk.CTkToplevel(self)
        win.title("Xuất đoạn chat")
        win.geometry("420x320")
        win.resizable(False, False)
        win.transient(self)
        win.grab_set()
        win.update_idletasks()
        sw, sh = win.winfo_screenwidth(), win.winfo_screenheight()
        win.geometry(f"420x320+{(sw-420)//2}+{(sh-320)//2}")
        win.configure(fg_color=UITheme.BG)

        # Header
        CTkLabel(win, text="📤  Xuất đoạn chat",
                 font=ctk.CTkFont("Segoe UI", 15, "bold"),
                 text_color=UITheme.TEXT).pack(pady=(18, 4), padx=20, anchor="w")
        CTkLabel(win, text=f"  {session.title[:50]}",
                 font=ctk.CTkFont("Segoe UI", 11),
                 text_color=UITheme.MUTED).pack(padx=20, anchor="w", pady=(0, 16))

        # Format selection
        fmt_var = ctk.StringVar(value="markdown")
        fmt_frame = CTkFrame(win, fg_color=UITheme.SURFACE_ALT, corner_radius=10)
        fmt_frame.pack(fill="x", padx=20, pady=(0, 12))

        CTkLabel(fmt_frame, text=_t("SETTINGS_EXPORT_FMT"),
                 font=ctk.CTkFont("Segoe UI", 11, "bold"),
                 text_color=UITheme.TEXT).pack(anchor="w", padx=14, pady=(10, 6))

        formats = [
            ("📝 Markdown (.md)",  "markdown"),
            ("📄 Plain Text (.txt)", "txt"),
            ("🗂 JSON (.json)",     "json"),
        ]
        for label, val in formats:
            CTkRadioButton(
                fmt_frame,
                text=label,
                variable=fmt_var,
                value=val,
                font=ctk.CTkFont("Segoe UI", 11),
                text_color=UITheme.TEXT_DIM,
                fg_color=UITheme.ACCENT,
                hover_color=UITheme.ACCENT_HOVER,
            ).pack(anchor="w", padx=24, pady=2)
        CTkFrame(fmt_frame, height=10, fg_color="transparent").pack()

        # Export button
        def _do_export():
            fmt = fmt_var.get()
            ext_map = {"markdown": ".md", "txt": ".txt", "json": ".json"}
            ext = ext_map.get(fmt, ".txt")
            safe_title = "".join(c for c in session.title if c.isalnum() or c in " _-")[:40].strip()
            default_name = f"{safe_title}{ext}" if safe_title else f"chat{ext}"

            filetypes = [("Markdown", "*.md"), ("Text", "*.txt"), ("JSON", "*.json"), ("All files", "*.*")]
            filepath = filedialog.asksaveasfilename(
                defaultextension=ext,
                filetypes=filetypes,
                initialfile=default_name,
                title="Lưu đoạn chat",
            )
            if not filepath:
                return

            # Load nội dung chat
            try:
                chat_data = self.memory.load_session_content(session.id) or {}
                messages = chat_data.get("history", chat_data.get("messages", []))
            except Exception:
                messages = []

            try:
                if fmt == "json":
                    export_obj = {
                        "title": session.title,
                        "id": session.id,
                        "timestamp": session.timestamp,
                        "exported_at": datetime.now().isoformat(),
                        "message_count": len(messages),
                        "messages": messages,
                    }
                    content = json.dumps(export_obj, ensure_ascii=False, indent=2)

                elif fmt == "txt":
                    lines = [
                        f"═══════════════════════════════════",
                        f"  {session.title}",
                        f"  Xuất lúc: {datetime.now().strftime('%d/%m/%Y %H:%M')}",
                        f"  Số tin nhắn: {len(messages)}",
                        f"═══════════════════════════════════\n",
                    ]
                    for msg in messages:
                        role = msg.get("role", "")
                        content_txt = msg.get("content", "")
                        ts = msg.get("timestamp", "")
                        if role == "user":
                            lines.append(f"[Bạn] {ts}")
                            lines.append(content_txt)
                        elif role == "assistant":
                            lines.append(f"\n[GromGPT] {ts}")
                            lines.append(content_txt)
                        lines.append("")
                    content = "\n".join(lines)

                else:  # markdown
                    lines = [
                        f"# {session.title}",
                        f"",
                        f"> Xuất lúc: {datetime.now().strftime('%d/%m/%Y %H:%M')}  ",
                        f"> Số tin nhắn: {len(messages)}",
                        f"",
                        f"---",
                        f"",
                    ]
                    for msg in messages:
                        role = msg.get("role", "")
                        content_txt = msg.get("content", "")
                        ts = msg.get("timestamp", "")
                        if role == "user":
                            lines.append(f"### 👤 Bạn")
                            if ts:
                                lines.append(f"*{ts}*")
                            lines.append(f"")
                            lines.append(content_txt)
                        elif role == "assistant":
                            lines.append(f"### 🤖 GromGPT")
                            if ts:
                                lines.append(f"*{ts}*")
                            lines.append(f"")
                            lines.append(content_txt)
                        lines.append(f"")
                        lines.append(f"---")
                        lines.append(f"")
                    content = "\n".join(lines)

                with open(filepath, "w", encoding="utf-8") as f:
                    f.write(content)

                win.destroy()
                self._show_toast("✅ Xuất thành công!",
                                 f"Đã lưu: {os.path.basename(filepath)}", duration=3500)
            except Exception as e:
                messagebox.showerror("Lỗi xuất file", f"Không thể xuất: {e}")

        CTkButton(win, text="💾  Xuất file",
                  font=ctk.CTkFont("Segoe UI", 12, "bold"),
                  height=38, fg_color=UITheme.ACCENT,
                  hover_color=UITheme.ACCENT_HOVER,
                  corner_radius=10,
                  command=_do_export).pack(pady=(4, 6), padx=20, fill="x")

        CTkButton(win, text=_t("BTN_CANCEL"),
                  font=ctk.CTkFont("Segoe UI", 11),
                  height=32, fg_color=UITheme.SURFACE_ALT,
                  hover_color=UITheme.SURFACE_SOFT,
                  corner_radius=8,
                  command=win.destroy).pack(padx=20, fill="x")

    def _rename_session(self, session: ChatSession):
        """Dialog đổi tên đoạn chat"""
        dialog = ctk.CTkToplevel(self)
        dialog.title("Đổi tên đoạn chat")
        dialog.geometry("360x160")
        dialog.resizable(False, False)
        dialog.transient(self)  # Chỉ hiển thị trên cửa sổ chính
        dialog.grab_set()

        # Căn giữa
        dialog.update_idletasks()
        sw, sh = dialog.winfo_screenwidth(), dialog.winfo_screenheight()
        dialog.geometry(f"360x160+{(sw-360)//2}+{(sh-160)//2}")

        CTkLabel(dialog, text=_t("TOOLS_RENAME_LABEL"),
                 font=ctk.CTkFont("Segoe UI", 12, "bold"),
                 text_color=UITheme.TEXT).pack(padx=20, pady=(18, 6), anchor="w")

        entry = CTkEntry(dialog, font=ctk.CTkFont("Segoe UI", 12),
                         height=38, fg_color=UITheme.SURFACE_ALT,
                         border_color=UITheme.BORDER, border_width=1,
                         text_color=UITheme.TEXT, corner_radius=8)
        entry.pack(fill="x", padx=20)
        entry.insert(0, session.title)
        entry.select_range(0, "end")
        entry.focus()

        def _save(e=None):
            new_title = entry.get().strip()
            if new_title:
                session.title = new_title
                self.memory.save_memory()
                self.load_sidebar_history()
            dialog.destroy()

        CTkButton(dialog, text="💾  Lưu",
                  font=ctk.CTkFont("Segoe UI", 12, "bold"),
                  height=36, fg_color=UITheme.ACCENT,
                  hover_color=UITheme.ACCENT_HOVER,
                  corner_radius=8,
                  command=_save).pack(pady=(12, 0), padx=20, fill="x")

        entry.bind("<Return>", _save)
    
    def load_session(self, session_id: str):
        """Load specific session — đọc đĩa trước, nếu mất thì kéo từ dongbo.php"""

        # Nếu đang stream thì không cho load session khác (tránh mất bot message)
        if self.is_streaming:
            return

        # Nếu load đúng session đang active → chỉ redisplay từ memory hiện có (không đọc đĩa)
        if session_id == self.memory.current_session_id and self.memory.conversation_history:
            self.display_loaded_session()
            return

        # 1) Thử load từ memory / đĩa cục bộ
        if self.memory.load_session_data(session_id):
            self.display_loaded_session()
            return

        # 2) Không có local → tải từ dongbo.php
        self.hide_welcome_screen()
        for widget in self.chat_area.winfo_children():
            widget.destroy()

        loading_frame = CTkFrame(self.chat_area, fg_color="transparent")
        loading_frame.pack(expand=True)
        CTkLabel(
            loading_frame,
            text="⏳ Đang tải đoạn chat từ server...",
            font=ctk.CTkFont("Segoe UI", 13),
            text_color=UITheme.MUTED,
        ).pack(expand=True)

        def _download():
            ok, msg = self.memory.download_session_data(session_id)
            if ok and self.memory.load_session_data(session_id):
                self.after(0, self.display_loaded_session)
            else:
                self.after(0, lambda m=msg: self.show_session_error(m))

        threading.Thread(target=_download, daemon=True).start()
    
    def _collapse_ai_message_for_display(self, content: str) -> str:
        """
        Khi load lại từ memory, ai_message chứa nội dung file đầy đủ.
        Hàm này rút gọn thành dạng: 📄 filename.py | 129 dòng | 3.5 KB
        để bubble user không hiện toàn bộ file.
        """
        import re as _re
        lines = content.split("\n")
        display_parts = []
        i = 0
        in_code_block = False
        in_file_block = False

        while i < len(lines):
            line = lines[i]

            # Toggle code block
            if line.startswith("```"):
                in_code_block = not in_code_block
                i += 1
                continue

            # Bỏ qua nội dung code block
            if in_code_block:
                i += 1
                continue

            # Nhận diện header file text: "📄 **File: xxx**"
            m = _re.match(r"📄 \*\*File: (.+?)\*\*", line)
            if m:
                fname = m.group(1)
                info = lines[i+1].strip() if i+1 < len(lines) else ""
                info = info.replace("📊 Thông tin: ", "").strip()
                display_parts.append(f"📄 {fname} | {info}")
                in_file_block = True
                i += 2
                continue

            # Nhận diện header ảnh: "🖼️ **Ảnh: xxx**"
            m2 = _re.match(r"🖼️ \*\*Ảnh: (.+?)\*\*", line)
            if m2:
                fname = m2.group(1)
                info = lines[i+1].strip() if i+1 < len(lines) else ""
                info = info.replace("📊 Thông tin: ", "").strip()
                display_parts.append(f"🖼️ {fname} | {info}")
                in_file_block = True
                i += 2
                continue

            stripped = line.strip()

            # Bỏ qua các dòng phân tích tự động / thông tin file
            skip_prefixes = ("📊", "Hãy phân tích", "⚠️", "[Người dùng đã đính kèm")
            if any(stripped.startswith(p) for p in skip_prefixes):
                i += 1
                continue

            # Dòng trống — reset file_block flag
            if not stripped:
                in_file_block = False
                i += 1
                continue

            # Nếu đang trong file block → bỏ qua
            if in_file_block:
                i += 1
                continue

            # Dòng text thường của user → giữ lại
            display_parts.append(stripped)
            i += 1

        result = "\n".join(display_parts).strip()
        return result if result else content

    def display_loaded_session(self):
        """Display the currently loaded session"""
        self.is_streaming = False
        self.enable_input()

        for widget in self.chat_area.winfo_children():
            widget.destroy()
        
        self.hide_welcome_screen()
        
        for msg in self.memory.conversation_history:
            if msg.role == MessageRole.USER:
                # Rút gọn nội dung file nếu có, không hiện toàn bộ
                display = self._collapse_ai_message_for_display(msg.content)
                self.add_user_message(display, save_to_memory=False)
            else:
                self.add_bot_message(msg.content, save_to_memory=False)
        
        self.after(200, self.scroll_to_bottom)
        self.after(400, self.scroll_to_bottom)
        self.load_sidebar_history()
    
    def show_session_error(self, error_message: str):
        """Show session loading error"""
        self.is_streaming = False
        self.enable_input()
        for widget in self.chat_area.winfo_children():
            widget.destroy()
        
        error_frame = CTkFrame(self.chat_area, fg_color="transparent")
        error_frame.pack(expand=True)
        
        CTkLabel(
            error_frame,
            text="❌ Lỗi tải đoạn chat",
            font=ctk.CTkFont("Segoe UI", 16, "bold"),
            text_color=UITheme.DANGER,
        ).pack(expand=True, pady=(0, 10))
        
        CTkLabel(
            error_frame,
            text=error_message,
            font=ctk.CTkFont("Segoe UI", 11),
            text_color=UITheme.MUTED,
        ).pack(expand=True)
        
        CTkButton(
            error_frame,
            text="🔄 Thử lại",
            font=ctk.CTkFont("Segoe UI", 11),
            fg_color=UITheme.ACCENT,
            hover_color=UITheme.ACCENT_HOVER,
            command=self.show_welcome_screen,
        ).pack(expand=True, pady=(20, 0))
    
    def _submit_edited_message(self, edited_wrapper: CTkFrame, original_text: str, new_text: str):
        """Remove all messages from the edited one onwards, then resend"""
        # Find which index in conversation_history corresponds to this message
        history = self.memory.conversation_history
        
        # Find last user message matching original_text
        target_idx = -1
        for i, msg in enumerate(history):
            if msg.role == MessageRole.USER and msg.content == original_text:
                target_idx = i
        
        if target_idx >= 0:
            # Truncate history from that point
            self.memory.conversation_history = history[:target_idx]
            self.memory.save_memory()
        
        # Remove all chat widgets from edited_wrapper onwards
        widgets = list(self.chat_area.winfo_children())
        try:
            idx = widgets.index(edited_wrapper)
            for w in widgets[idx:]:
                w.destroy()
        except ValueError:
            # Fallback: just destroy from edited_wrapper
            edited_wrapper.destroy()
        
        # Add new user message and send
        self.add_user_message(new_text)
        
        # Trigger AI response stream
        if self.is_streaming:
            return
        self.is_streaming = True
        self.disable_input()
        wrapper_s, stream_state = self._create_stream_bubble()
        
        def stream_thread():
            try:
                full_text = self._call_ai_stream(new_text, stream_state)
                self.after(0, lambda: self._save_streamed_message(full_text))
            except Exception as e:
                err = f"❌ Lỗi: {str(e)}"
                if stream_state["current_text_label"]:
                    self.after(0, lambda: stream_state["current_text_label"].configure(text=err))
            finally:
                self.after(0, self.enable_input)
                self.is_streaming = False
        
        threading.Thread(target=stream_thread, daemon=True).start()

    def add_user_message(self, text: str, save_to_memory: bool = True):
        """Add user message to chat"""
        # Chỉ ẩn welcome nếu nó đang hiển thị (tránh pack lại gây layout jump)
        if self.welcome_frame is not None:
            self.hide_welcome_screen()
        
        # Ẩn action bar của tin nhắn bot trước đó khi user gửi tin nhắn mới
        if hasattr(self, 'last_bot_message_frames') and self.last_bot_message_frames:
            for frame in self.last_bot_message_frames:
                try:
                    if frame.winfo_exists():
                        frame.hide_actions()
                except Exception:
                    pass
        
        # Outer wrapper fills full width — needed for scroll area
        outer = CTkFrame(self.chat_area, fg_color="transparent")
        outer.pack(fill="x", pady=(4, 8))
        
        # Configure grid: col 0 = spacer (expands), col 1 = bubble (fixed right)
        outer.grid_columnconfigure(0, weight=1)
        outer.grid_columnconfigure(1, weight=0)
        
        def _on_edit_submitted(new_text: str):
            self._submit_edited_message(outer, text, new_text)
        
        bubble = MessageFrame(outer, text=text, is_user=True, on_edit=_on_edit_submitted)
        bubble.grid(row=0, column=1, sticky="e", padx=(0, 40))
        
        self.scroll_to_bottom()
        
        if save_to_memory:
            self.memory.add_message(MessageRole.USER, text)
            self.load_sidebar_history()
    
    def add_bot_message(self, text: str = "", save_to_memory: bool = True):
        """Add bot message to chat"""
        if self.welcome_frame is not None:
            self.hide_welcome_screen()
        
        # Ẩn action bar của tin nhắn bot trước đó
        if hasattr(self, 'last_bot_message_frames') and self.last_bot_message_frames:
            for frame in self.last_bot_message_frames:
                try:
                    if frame.winfo_exists():
                        frame.hide_actions()
                except Exception:
                    pass
        
        # Wrapper để căn trái bong bóng bot với padding hợp lý
        wrapper = CTkFrame(self.chat_area, fg_color="transparent")
        wrapper.pack(fill="x", pady=(4, 4), padx=(40, 120))
        
        # List để lưu các MessageFrame của tin nhắn này
        current_message_frames = []
        
        # Build reload callback: resend the last user message
        def _do_reload():
            # Find last user message in history
            history = self.memory.conversation_history
            last_user = None
            for msg in reversed(history):
                if msg.role == MessageRole.USER:
                    last_user = msg.content
                    break
            if not last_user or self.is_streaming:
                return
            # Remove this bot wrapper and truncate history
            try:
                wrapper.destroy()
            except Exception:
                pass
            # Remove last bot message from history
            if history and history[-1].role == MessageRole.ASSISTANT:
                self.memory.conversation_history = history[:-1]
                self.memory.save_memory()
            # Re-stream
            self.is_streaming = True
            self.disable_input()
            wrapper_s, stream_state = self._create_stream_bubble()
            
            def stream_thread():
                try:
                    full_text = self._call_ai_stream(last_user, stream_state)
                    self.after(0, lambda: self._save_streamed_message(full_text))
                except Exception as e:
                    err = f"❌ Lỗi: {str(e)}"
                    if stream_state["current_text_label"]:
                        self.after(0, lambda: stream_state["current_text_label"].configure(text=err))
                finally:
                    self.after(0, self.enable_input)
                    self.is_streaming = False
            
            threading.Thread(target=stream_thread, daemon=True).start()
        
        # Parse code blocks + LaTeX
        pattern = r"```(\w+)?\n(.*?)```"
        last_end = 0
        message_parts = []  # Lưu tất cả các phần (text/code/latex) để biết phần nào là cuối

        for match in re.finditer(pattern, text, re.DOTALL):
            text_before = text[last_end : match.start()].strip()
            if text_before:
                message_parts.append(("text", text_before))

            language = match.group(1) if match.group(1) else "text"
            # Nếu language là "latex" hoặc "math" → render LaTeX
            if language.lower() in ("latex", "math"):
                message_parts.append(("latex_block", match.group(2).strip()))
            else:
                code = match.group(2)
                message_parts.append(("code", (code, language)))
            last_end = match.end()

        text_after = text[last_end:].strip()
        if text_after or last_end == 0:
            final_text = text_after if text_after else text
            message_parts.append(("text", final_text))

        # Render tất cả các phần
        has_code_block = any(part_type in ("code", "latex_block") for part_type, _ in message_parts)

        for i, (part_type, part_data) in enumerate(message_parts):
            is_last_part = (i == len(message_parts) - 1)

            # Chỉ cho phép action bar nếu:
            # - Không có code block / latex block trong tin nhắn này, VÀ
            # - Là phần cuối cùng, VÀ
            # - Là text
            should_have_actions = (not has_code_block) and is_last_part and (part_type == "text")

            if part_type == "text":
                # ── Kiểm tra xem có LaTeX inline trong đoạn text không ──
                if MATPLOTLIB_AVAILABLE and has_latex(part_data):
                    # Tách thành sub-segments text / latex_inline / latex_block
                    sub_segs = detect_latex_segments(part_data)
                    for si, (stype, sdata) in enumerate(sub_segs):
                        is_last_sub = is_last_part and (si == len(sub_segs) - 1)
                        _should_actions = should_have_actions and is_last_sub
                        if stype == "text":
                            if sdata.strip():
                                msg = MessageFrame(
                                    wrapper,
                                    text=sdata,
                                    is_user=False,
                                    on_reload=_do_reload if _should_actions else None,
                                )
                                msg.pack(pady=(0, 4), fill="x", anchor="w")
                                if _should_actions:
                                    current_message_frames.append(msg)
                        else:
                            # latex_inline hoặc latex_block từ text
                            is_blk = stype == "latex_block"
                            ltx = LaTeXBlock(wrapper, latex_expr=sdata, is_block=is_blk)
                            ltx.pack(pady=(2, 4), fill="x" if is_blk else None, anchor="w")
                else:
                    msg = MessageFrame(
                        wrapper,
                        text=part_data,
                        is_user=False,
                        on_reload=_do_reload if should_have_actions else None,
                    )
                    msg.pack(pady=(0, 6), fill="x", anchor="w")
                    if should_have_actions:
                        current_message_frames.append(msg)

            elif part_type == "latex_block":
                # Fenced block: ```latex ... ```
                ltx = LaTeXBlock(wrapper, latex_expr=part_data, is_block=True)
                ltx.pack(pady=5, fill="x")

            else:  # code
                code_content, language = part_data
                CodeBlock(wrapper, code=code_content, language=language).pack(pady=5, fill="x")
        
        # Lưu lại danh sách MessageFrame của tin nhắn này
        self.last_bot_message_frames = current_message_frames
        
        self.scroll_to_bottom()
        
        if save_to_memory:
            self.memory.add_message(MessageRole.ASSISTANT, text)
            self.memory.update_session_count()
            self.load_sidebar_history()
    
    # ──────────────────────────────────────────────────
    # IMAGE GENERATION
    # ──────────────────────────────────────────────────

    def _is_image_request(self, text: str) -> bool:
        """Kiểm tra xem tin nhắn có phải yêu cầu tạo ảnh không"""
        lower = text.lower()
        
        # Kiểm tra keyword cố định
        if any(kw in lower for kw in IMAGE_KEYWORDS):
            return True
        
        # Kiểm tra các mẫu regex tiếng Việt linh hoạt hơn
        import re as _re
        patterns = [
            r"tạo.{0,15}(ảnh|hình|tranh|picture|image)",
            r"vẽ.{0,15}(ảnh|hình|tranh|picture|image)",
            r"cho\s+tôi.{0,20}(ảnh|hình|tranh|picture|image)",
            r"(ảnh|hình|tranh).{0,10}(về|của|con|một|1)",
            r"generate.{0,10}(image|picture|photo)",
            r"create.{0,10}(image|picture|photo)",
            r"(image|picture|photo).{0,10}of",
        ]
        for pat in patterns:
            if _re.search(pat, lower):
                return True
        
        return False

    def _extract_image_prompt(self, text: str) -> str:
        """Trích xuất prompt ảnh từ tin nhắn người dùng"""
        import re as _re
        lower = text.lower()
        
        # 1) Thử loại bỏ phần lệnh đầu bằng keyword (dài nhất trước)
        for kw in sorted(IMAGE_KEYWORDS, key=len, reverse=True):
            if kw in lower:
                idx = lower.find(kw) + len(kw)
                prompt = text[idx:].strip(" :,.")
                if len(prompt) > 2:
                    return prompt
        
        # 2) Dùng regex để trích phần sau "ảnh/hình/tranh"
        m = _re.search(r"(?:ảnh|hình|tranh|picture|image|photo)\s+(?:về\s+|của\s+|con\s+|một\s+|1\s+)?(.+)", lower)
        if m:
            start = m.start(1)
            # Map lại sang text gốc để giữ case
            prompt = text[m.start():].split(None, 1)
            # Lấy phần sau "ảnh/hình/tranh [về/của/con] "
            raw = text[text.lower().find(m.group(0)):]
            # Bỏ từ đầu (ảnh/hình...)
            parts = raw.split(None, 1)
            if len(parts) > 1:
                candidate = parts[1].strip(" :,.")
                # Bỏ thêm "về", "của", "con", "một" ở đầu
                candidate = _re.sub(r"^(về|của|con|một|1)\s+", "", candidate, flags=_re.IGNORECASE)
                if len(candidate) > 2:
                    return candidate
        
        # 3) Fallback: trả về toàn bộ text
        return text

    def _show_image_in_chat(self, img_data: bytes, prompt: str):
        """Hiển thị ảnh đã tạo vào chat + tự động lưu vào thư mục Pictures"""
        if not PIL_AVAILABLE:
            self.add_bot_message("❌ Cần cài PIL để hiển thị ảnh: `pip install pillow`")
            return

        try:
            from io import BytesIO
            img_full = Image.open(BytesIO(img_data))

            # ── Tự động lưu vào thư mục Pictures ──────────────────────────
            auto_saved_path = None
            try:
                # Lấy thư mục Pictures của hệ điều hành
                if platform.system() == "Windows":
                    import ctypes
                    buf = ctypes.create_unicode_buffer(260)
                    ctypes.windll.shell32.SHGetFolderPathW(None, 0x0027, None, 0, buf)
                    pictures_dir = buf.value if buf.value else os.path.join(Path.home(), "Pictures")
                else:
                    pictures_dir = os.path.join(Path.home(), "Pictures")

                os.makedirs(pictures_dir, exist_ok=True)

                # Tên file = timestamp + đầu prompt
                safe_prompt = "".join(c for c in prompt[:30] if c.isalnum() or c in " _-").strip()
                safe_prompt = safe_prompt.replace(" ", "_") or "image"
                timestamp_str = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"GromGPT_{timestamp_str}_{safe_prompt}.png"
                auto_saved_path = os.path.join(pictures_dir, filename)

                img_full.save(auto_saved_path, "PNG")
            except Exception as e:
                pass
                auto_saved_path = None

            # ── Resize cho chat display ─────────────────────────────────
            max_w, max_h = 400, 400
            w, h = img_full.size
            ratio = min(
                max_w / w if w > max_w else 1,
                max_h / h if h > max_h else 1
            )
            img_display = img_full.resize((int(w * ratio), int(h * ratio)), Image.Resampling.LANCZOS) if ratio < 1 else img_full
            photo = ImageTk.PhotoImage(img_display)

            # ── Wrapper bot ─────────────────────────────────────────────
            wrapper = CTkFrame(self.chat_area, fg_color="transparent")
            wrapper.pack(fill="x", pady=(4, 4), padx=(40, 120))

            # Container ảnh
            img_container = CTkFrame(
                wrapper,
                fg_color=UITheme.SURFACE,
                corner_radius=12,
                border_width=1,
                border_color=UITheme.BORDER
            )
            img_container.pack(anchor="w", pady=(0, 4))

            img_label = tk.Label(
                img_container,
                image=photo,
                bg="#0e1928",
                cursor="hand2",
            )
            img_label.image = photo
            img_label.pack(padx=4, pady=4)

            # ── Caption row ─────────────────────────────────────────────
            cap_row = CTkFrame(wrapper, fg_color="transparent")
            cap_row.pack(anchor="w", fill="x", pady=(4, 0))

            # Thông báo đã lưu tự động
            if auto_saved_path:
                short_path = os.path.basename(auto_saved_path)
                CTkLabel(
                    cap_row,
                    text=f"✅ Đã lưu: Pictures/{short_path}",
                    font=ctk.CTkFont("Segoe UI", 9),
                    text_color=UITheme.SUCCESS,
                    anchor="w",
                ).pack(anchor="w", pady=(0, 2))

            bottom_row = CTkFrame(wrapper, fg_color="transparent")
            bottom_row.pack(anchor="w", fill="x")

            CTkLabel(
                bottom_row,
                text=f"🎨 {prompt[:50]}{'…' if len(prompt) > 50 else ''}",
                font=ctk.CTkFont("Segoe UI", 10),
                text_color=UITheme.MUTED,
                anchor="w",
            ).pack(side="left")

            # ── Nút Download (mở hộp thoại lưu) ────────────────────────
            def _download_image():
                from tkinter import filedialog as fd
                # Gợi ý tên file giống auto-save
                safe = "".join(c for c in prompt[:30] if c.isalnum() or c in " _-").strip().replace(" ", "_") or "image"
                default_name = f"GromGPT_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{safe}.png"

                # Mở thẳng vào Pictures
                init_dir = os.path.join(Path.home(), "Pictures")
                os.makedirs(init_dir, exist_ok=True)

                save_path = fd.asksaveasfilename(
                    defaultextension=".png",
                    filetypes=[("PNG", "*.png"), ("JPEG", "*.jpg"), ("All", "*.*")],
                    initialfile=default_name,
                    initialdir=init_dir,
                    title="Lưu ảnh",
                )
                if save_path:
                    try:
                        img_full.save(save_path)
                        messagebox.showinfo("✅ Đã lưu", f"Ảnh đã lưu tại:\n{save_path}")
                    except Exception as e:
                        messagebox.showerror("Lỗi", f"Không lưu được: {e}")

            # Nút "Mở thư mục"
            def _open_folder():
                if auto_saved_path and os.path.exists(auto_saved_path):
                    folder = os.path.dirname(auto_saved_path)
                else:
                    folder = os.path.join(Path.home(), "Pictures")
                try:
                    if platform.system() == "Windows":
                        os.startfile(folder)
                    elif platform.system() == "Darwin":
                        import subprocess
                        subprocess.Popen(["open", folder])
                    else:
                        import subprocess
                        subprocess.Popen(["xdg-open", folder])
                except Exception as e:
                    messagebox.showerror("Lỗi", f"Không mở được thư mục: {e}")

            CTkButton(
                bottom_row,
                text="📁 Mở thư mục",
                width=110, height=26,
                font=ctk.CTkFont("Segoe UI", 10),
                fg_color=UITheme.SURFACE_ALT,
                hover_color=UITheme.SURFACE_SOFT,
                text_color=UITheme.TEXT,
                corner_radius=8,
                command=_open_folder,
            ).pack(side="right", padx=(6, 0))

            CTkButton(
                bottom_row,
                text="⬇ Tải xuống",
                width=100, height=26,
                font=ctk.CTkFont("Segoe UI", 10),
                fg_color=UITheme.ACCENT,
                hover_color=UITheme.ACCENT_HOVER,
                text_color="white",
                corner_radius=8,
                command=_download_image,
            ).pack(side="right", padx=(0, 4))

            self.scroll_to_bottom()
            self.memory.add_message(MessageRole.ASSISTANT, f"[Ảnh đã tạo: {prompt}]")

        except Exception as e:
            self.add_bot_message(f"❌ Lỗi hiển thị ảnh: {e}")

    def _get_allowed_image_models(self) -> list:
        """Lấy danh sách model được phép từ API — có cache 10 phút"""
        now = time.time()
        cache = getattr(self, '_img_models_cache', None)
        if cache and now - cache[0] < 600:
            return cache[1]
        try:
            resp = requests.get(
                "https://gen.pollinations.ai/image/models",
                headers={"Authorization": f"Bearer {POLLINATIONS_API_KEY}"},
                timeout=(3, 6),  # ✅ FIX: tuple timeout
            )
            if resp.status_code == 200:
                data = resp.json()
                models = []
                if isinstance(data, list):
                    for m in data:
                        name = (m.get("name") or m.get("id") or "") if isinstance(m, dict) else str(m)
                        if name:
                            models.append(name)
                if models:
                    self._img_models_cache = (now, models)
                    return models
        except Exception as e:
            pass
        return []

    def _generate_image_thread(self, prompt: str, status_label: CTkLabel, status_wrapper: CTkFrame):
        """Tạo ảnh — thử gen.pollinations.ai (key), fallback image.pollinations.ai (free)"""
        import urllib.parse

        MAX_RETRIES = 2
        encoded = urllib.parse.quote(prompt, safe="")
        last_error = "Lỗi không xác định"

        def _update_status(text: str):
            def _do():
                try:
                    if status_label.winfo_exists():
                        status_label.configure(text=text)
                except Exception:
                    pass
            self.after(0, _do)

        def _success(img_data):
            def show():
                try: status_wrapper.destroy()
                except: pass
                self._show_image_in_chat(img_data, prompt)
                self.enable_input()
                self.is_streaming = False
            self.after(0, show)

        # ── BƯỚC 1: gen.pollinations.ai + API key ───────────────────
        _update_status("🔍 Đang kiểm tra models…")
        allowed = self._get_allowed_image_models()
        if allowed:
            for model in allowed[:4]:
                url = (
                    f"https://gen.pollinations.ai/image/{encoded}"
                    f"?model={model}&width=1024&height=1024&nologo=true"
                )
                for attempt in range(1, MAX_RETRIES + 1):
                    try:
                        _update_status(f"🎨 Đang tạo ảnh… (model: {model})")
                        resp = requests.get(
                            url,
                            headers={"Authorization": f"Bearer {POLLINATIONS_API_KEY}"},
                            timeout=(5, 115),  # ✅ FIX: tuple timeout
                        )
                        if resp.status_code == 200:
                            ct = resp.headers.get("content-type", "")
                            if "image" in ct or len(resp.content) > 2000:
                                _success(resp.content)
                                return
                        last_error = f"HTTP {resp.status_code}"
                        if resp.status_code in (400, 401, 403):
                            break
                        if attempt < MAX_RETRIES:
                            time.sleep(3)
                    except Exception as e:
                        last_error = str(e)
                        break

        # ── BƯỚC 2: image.pollinations.ai (free, không cần key) ─────
        for fb_model in ["flux", "turbo"]:
            url_fb = (
                f"https://image.pollinations.ai/prompt/{encoded}"
                f"?model={fb_model}&width=1024&height=1024&nologo=true"
            )
            try:
                _update_status(f"🔄 Thử phương án dự phòng… (model: {fb_model})")
                resp = requests.get(url_fb, timeout=(5, 115))  # ✅ FIX: tuple timeout
                if resp.status_code == 200:
                    ct = resp.headers.get("content-type", "")
                    if "image" in ct or len(resp.content) > 2000:
                        _success(resp.content)
                        return
                last_error = f"Fallback HTTP {resp.status_code}"
            except Exception as e:
                last_error = str(e)

        # Tất cả model đều thất bại → hiển thị lỗi với nút thử lại
        def show_err(err=last_error, p=prompt):
            try:
                status_wrapper.destroy()
            except Exception:
                pass

            # Tạo bubble lỗi với nút Thử lại
            err_wrapper = CTkFrame(self.chat_area, fg_color="transparent")
            err_wrapper.pack(fill="x", pady=(4, 4), padx=(40, 120))

            CTkLabel(
                err_wrapper,
                text=f"❌ Không thể tạo ảnh ({err})\nHugging Face có thể đang bận, hãy thử lại sau.",
                font=ctk.CTkFont("Segoe UI", 12),
                text_color=UITheme.DANGER,
                anchor="w",
                justify="left",
            ).pack(anchor="w", pady=(4, 8))

            def _retry():
                try:
                    err_wrapper.destroy()
                except Exception:
                    pass
                # Tạo lại bubble loading
                sw = CTkFrame(self.chat_area, fg_color="transparent")
                sw.pack(fill="x", pady=(4, 4), padx=(40, 120))
                anim_chars = ["⠋","⠙","⠹","⠸","⠼","⠴","⠦","⠧","⠇","⠏"]
                anim_idx = [0]
                sl = CTkLabel(sw, text="⠋ Đang tạo ảnh…",
                              font=ctk.CTkFont("Segoe UI", 13),
                              text_color=UITheme.MUTED, anchor="w")
                sl.pack(anchor="w", pady=8)

                def _anim():
                    if sw.winfo_exists():
                        anim_idx[0] = (anim_idx[0] + 1) % len(anim_chars)
                        sl.configure(text=f"{anim_chars[anim_idx[0]]} Đang tạo ảnh…")
                        self.after(100, _anim)
                _anim()

                self.is_streaming = True
                self.disable_input()
                threading.Thread(
                    target=self._generate_image_thread,
                    args=(p, sl, sw),
                    daemon=True
                ).start()

            CTkButton(
                err_wrapper,
                text="🔄 Thử lại",
                width=100, height=32,
                font=ctk.CTkFont("Segoe UI", 11, "bold"),
                fg_color=UITheme.ACCENT,
                hover_color=UITheme.ACCENT_HOVER,
                text_color="white",
                corner_radius=8,
                command=_retry,
            ).pack(anchor="w")

            self.enable_input()
            self.is_streaming = False

        self.after(0, show_err)

    def send_message(self, event=None):
        """Send message to AI with streaming — handles pending file/image attachments"""
        if UITheme.is_hacker() and hasattr(self, '_on_user_activity'):
            self._on_user_activity()
        if self.is_streaming:
            # Safety: nếu streaming bắt đầu quá 90s mà chưa xong thì tự reset
            stream_start = getattr(self, '_stream_start_time', 0)
            if time.time() - stream_start > 90:
                pass
                self.is_streaming = False
                self.enable_input()
            else:
                pass
                return
        
        message = self.entry.get().strip()
        
        if not message and not getattr(self, 'pending_attachments', []):
            return

        # Kiểm tra ban trước khi gửi tin nhắn
        # Lưu message và xóa entry ngay để UX mượt
        saved_message = message
        self.is_streaming = True
        self.disable_input()
        self.entry.delete(0, "end")

        def _check_ban_then_send():
            try:
                # FIX: dùng cache để tránh chờ request mỗi lần gửi (ban check định kỳ đã chạy ngầm)
                ban_info = self.auth_manager.check_ban(use_cache=True)
                if ban_info.get("is_banned"):
                    reason = ban_info.get("ban_reason") or "Vi phạm điều khoản sử dụng"
                    self.is_streaming = False
                    self._safe_after(0, self.enable_input)
                    banned_at = ban_info.get("banned_at", "")
                    self._safe_after(0, lambda r=reason, b=banned_at: self._show_ban_screen_on_startup(r, b))
                    return
            except Exception:
                pass
            # Không bị ban → tiến hành gửi ngay
            self._safe_after(0, lambda m=saved_message: self._do_send_message(m))

        threading.Thread(target=_check_ban_then_send, daemon=True).start()

    def _do_send_message(self, message: str = ""):
        """Thực sự gửi tin nhắn sau khi đã xác nhận không bị ban"""
        self._stream_start_time = time.time()

        # Lấy attachments và CLEAR NGAY
        attachments = list(getattr(self, 'pending_attachments', []))
        self.pending_attachments = []
        
        if attachments:
            for i, att in enumerate(attachments):
                pass
        
        # ── Display text cho bubble user ──
        # Luôn hiển thị message nếu có
        def _file_chip_text(att):
            """Tạo chuỗi chip: 📄 filename.py | .py | 3.5 KB"""
            fi = att["file_info"]
            icon = "🖼️" if att["type"] == "image" else "📄"
            size_kb = fi.size / 1024
            ext = fi.extension.lstrip(".")
            lines_count = fi.content.count("\n") + 1 if fi.content else 0
            if att["type"] == "image":
                info = f".{ext} | {size_kb:.1f} KB"
            else:
                info = f".{ext} | {lines_count} dòng | {size_kb:.1f} KB"
            return f"{icon} {fi.name} | {info}"

        if attachments and message:
            display_parts = [_file_chip_text(att) for att in attachments]
            display_parts.append(message)
            display_text = "\n".join(display_parts)
        elif attachments:
            display_text = "\n".join(_file_chip_text(att) for att in attachments)
        else:
            display_text = message
        
        
        # Refresh attachment strip để clear UI
        self._refresh_attachment_strip()
        
        # ── AI prompt đầy đủ ──
        ai_parts = []
        for att in attachments:
            fi = att["file_info"]
            if att["type"] == "image":
                ai_parts.append(
                    f"[Người dùng đã đính kèm ảnh: '{fi.name}']\n"
                    f"Nội dung (base64/mô tả): {fi.content[:500] if fi.content else '(binary)'}"
                )
            else:
                formatted = self.file_manager.format_file_for_ai(fi)
                ai_parts.append(formatted)
        if message:
            ai_parts.append(message)
        
        ai_message = "\n\n".join(ai_parts) if ai_parts else message
        
        # Hiển thị bubble user với display_text (tên file đẹp gọn)
        # Lưu ai_message vào memory để AI có đầy đủ nội dung file khi trả lời
        self.add_user_message(display_text, save_to_memory=False)
        self.memory.add_message(MessageRole.USER, ai_message)  # lưu nội dung file đầy đủ
        self.load_sidebar_history()

        # ── Kiểm tra nếu là yêu cầu tạo ảnh (chỉ khi không có file đính kèm) ──
        _image_gen_enabled = self.settings_manager.get("image_gen")
        if _image_gen_enabled is None: _image_gen_enabled = True
        is_img_req = (self._is_image_request(message) if message else False) and _image_gen_enabled

        if not attachments and is_img_req:
            img_prompt = self._extract_image_prompt(message)
            
            # Tạo bubble loading
            status_wrapper = CTkFrame(self.chat_area, fg_color="transparent")
            status_wrapper.pack(fill="x", pady=(4, 4), padx=(40, 120))
            
            anim_chars = ["⠋","⠙","⠹","⠸","⠼","⠴","⠦","⠧","⠇","⠏"]
            anim_idx = [0]
            
            status_label = CTkLabel(
                status_wrapper,
                text=f"⠋ Đang tạo ảnh…",
                font=ctk.CTkFont("Segoe UI", 13),
                text_color=UITheme.MUTED,
                anchor="w",
            )
            status_label.pack(anchor="w", pady=8)
            
            def _animate():
                if not status_wrapper.winfo_exists():
                    return
                anim_idx[0] = (anim_idx[0] + 1) % len(anim_chars)
                status_label.configure(text=f"{anim_chars[anim_idx[0]]} Đang tạo ảnh…")
                self.after(100, _animate)
            _animate()
            
            self.scroll_to_bottom()
            threading.Thread(
                target=self._generate_image_thread,
                args=(img_prompt, status_label, status_wrapper),
                daemon=True
            ).start()
            return

        # ── Gửi text thường → stream AI ──
        _initial_status = "📄 Đang đọc file..." if attachments else "▌"
        wrapper, stream_state = self._create_stream_bubble(initial_text=_initial_status)

        def stream_thread():
            try:
                full_text = self._call_ai_stream(ai_message, stream_state)
                self._safe_after(0, lambda: self._save_streamed_message(full_text))
            except Exception as e:
                _e_msg = str(e)   # lưu trước khi Python xóa biến exception
                lbl = stream_state.get("current_text_label")
                if lbl:
                    self._safe_after(0, lambda l=lbl, m=f"❌ Lỗi: {_e_msg}": l.configure(text=m) if l.winfo_exists() else None)
            finally:
                # Dùng after(0) để enable_input chạy sau _save_streamed_message
                # và set is_streaming qua main thread để tránh race condition
                def _done():
                    self.is_streaming = False
                    self.enable_input()
                self._safe_after(0, _done)

        threading.Thread(target=stream_thread, daemon=True).start()
    
    def _save_streamed_message(self, full_text: str):
        """Save streamed message to memory"""
        self.memory.add_message(MessageRole.ASSISTANT, full_text)
        self.memory.update_session_count()
        self.load_sidebar_history()
        # Thông báo khi AI hoàn thành viết code
        if "```" in full_text:
            self.after(200, self._notify_code_done)

    def _notify_code_done(self):
        """Phát âm thanh + hiện toast khi AI hoàn thành code"""
        try:
            sound_enabled = self.settings_manager.get("notif_code_sound")
            if sound_enabled is None:
                sound_enabled = True
            if sound_enabled and _WINSOUND_OK:
                _winsound.MessageBeep(_winsound.MB_ICONASTERISK)
        except Exception:
            pass
        self._show_toast("✅ Code hoàn thành!", "GromGPT đã hoàn thành viết code.")

    def _show_toast(self, title: str, message: str, duration: int = 3000, kind: str = "success"):
        """Hiện popup toast nhỏ góc phải dưới màn hình."""
        color_map = {
            "success": UITheme.SUCCESS,
            "error":   UITheme.DANGER,
            "warning": UITheme.WARNING,
            "info":    UITheme.INFO,
            "pin":     UITheme.PIN_COLOR,
        }
        border_color = color_map.get(kind, UITheme.SUCCESS)
        try:
            tw, th = 340, 82
            sx = self.winfo_screenwidth()
            sy = self.winfo_screenheight()

            toast = tk.Toplevel(self)
            toast.wm_overrideredirect(True)
            toast.attributes("-topmost", True)
            toast.attributes("-alpha", 0.0)
            toast.geometry(f"{tw}x{th}+{sx - tw - 18}+{sy - th - 52}")
            # Đặt bg của Toplevel khớp màu surface để không lộ viền trắng
            toast.configure(bg=UITheme.SURFACE)

            frame = CTkFrame(
                toast,
                fg_color=UITheme.SURFACE,
                corner_radius=14,
                border_width=2,
                border_color=border_color,
            )
            # Không dùng padx/pady để tránh lộ nền Toplevel
            frame.place(x=0, y=0, width=tw, height=th)

            # Title row
            top = CTkFrame(frame, fg_color="transparent")
            top.pack(fill="x", padx=14, pady=(10, 2))
            CTkLabel(top, text=title,
                     font=ctk.CTkFont("Segoe UI", 12, "bold"),
                     text_color=border_color, anchor="w").pack(side="left")
            CTkButton(top, text="✕", width=22, height=22,
                      font=ctk.CTkFont("Segoe UI", 10),
                      fg_color="transparent", hover_color=UITheme.SURFACE_ALT,
                      text_color=UITheme.MUTED, corner_radius=11,
                      command=toast.destroy).pack(side="right")

            CTkLabel(frame, text=message,
                     font=ctk.CTkFont("Segoe UI", 10),
                     text_color=UITheme.MUTED, anchor="w").pack(fill="x", padx=14, pady=(0, 6))

            bar = CTkProgressBar(frame, height=3, corner_radius=0,
                                 progress_color=border_color,
                                 fg_color=UITheme.BORDER)
            bar.set(1.0)
            bar.pack(fill="x", side="bottom")

            steps = 60
            iv = max(1, duration // steps)

            def _tick(n=0):
                if not toast.winfo_exists(): return
                bar.set(max(0.0, 1.0 - n / steps))
                if n < steps:
                    toast.after(iv, lambda: _tick(n + 1))
                else:
                    try: toast.destroy()
                    except Exception: pass

            def _fade(a=0.0):
                if not toast.winfo_exists(): return
                a = min(a + 0.12, 0.95)
                toast.attributes("-alpha", a)
                if a < 0.95:
                    toast.after(18, lambda _a=a: _fade(_a))

            toast.after(80, _tick)
            toast.after(10, _fade)
        except Exception:
            pass


    def _create_stream_bubble(self, initial_text="▌"):
        """Tạo bubble bot với khả năng stream code blocks real-time"""
        self.hide_welcome_screen()

        wrapper = CTkFrame(self.chat_area, fg_color="transparent")
        wrapper.pack(fill="x", pady=(4, 4), padx=(40, 120))

        # State để track streaming với code blocks
        stream_state = {
            "wrapper": wrapper,
            "in_code_block": False,
            "code_buffer": "",
            "code_language": "",
            "text_buffer": "",
            "current_text_label": None,
            "current_code_block": None,
            "current_code_textbox": None,
        }
        
        # Tạo label text đầu tiên
        stream_state["current_text_label"] = CTkLabel(
            wrapper,
            text=initial_text,
            wraplength=650,
            justify="left",
            font=ctk.CTkFont("Segoe UI", 13),
            text_color=UITheme.TEXT,
            anchor="nw",
        )
        stream_state["current_text_label"].pack(anchor="w", pady=4, fill="x")

        self.scroll_to_bottom()
        return wrapper, stream_state

    def _get_dynamic_system_prompt(self) -> str:
        """Build system prompt động dựa trên settings cá nhân hóa."""
        sm = self.settings_manager

        style = sm.get("persona_style") or "Chuyên nghiệp"
        style_map = {
            "Chuyên nghiệp": "Trả lời chuyên nghiệp, rõ ràng, súc tích.",
            "Thân thiện":    "Trả lời thân thiện, gần gũi, dễ hiểu.",
            "Ngắn gọn":      "Trả lời ngắn gọn nhất có thể, thẳng vào vấn đề.",
            "Sáng tạo":      "Trả lời sáng tạo, đa chiều, đưa ra nhiều góc nhìn mới.",
        }
        style_instruction = style_map.get(style, style_map["Chuyên nghiệp"])

        adjustments = []
        warmth     = sm.get("persona_warm")         or "Mặc định"
        enthusiasm = sm.get("persona_enthusiastic") or "Mặc định"
        use_lists  = sm.get("persona_list")         or "Mặc định"
        use_emoji  = sm.get("persona_emoji")        or "Giảm xuống"

        if warmth == "Tăng lên":
            adjustments.append("Dùng ngôn ngữ ấm áp, quan tâm.")
        elif warmth == "Giảm xuống":
            adjustments.append("Giữ giọng trung lập, khách quan.")
        if enthusiasm == "Tăng lên":
            adjustments.append("Thể hiện sự nhiệt tình khi trả lời.")
        elif enthusiasm == "Giảm xuống":
            adjustments.append("Giữ giọng bình thản, không quá phấn khích.")
        if use_lists == "Tăng lên":
            adjustments.append("Ưu tiên dùng danh sách, bullet points.")
        elif use_lists == "Giảm xuống":
            adjustments.append("Hạn chế danh sách, viết dạng đoạn văn.")
        if use_emoji == "Tăng lên":
            adjustments.append("Dùng emoji phù hợp để sinh động câu trả lời.")
        elif use_emoji == "Giảm xuống":
            adjustments.append("Không dùng emoji.")

        user_job  = sm.get("user_job")  or ""
        user_info = sm.get("user_info") or ""
        user_context = ""
        if user_job or user_info:
            parts_uc = []
            if user_job:  parts_uc.append(f"nghề nghiệp: {user_job}")
            if user_info: parts_uc.append(user_info)
            user_context = "Thông tin người dùng: " + ", ".join(parts_uc) + "."

        custom = (sm.get("persona_custom") or "").strip()

        lang = sm.get("language") or "Tiếng Việt"
        lang_instruction = "Always respond in English." if lang == "English" else "Luôn trả lời bằng Tiếng Việt."

        parts = [SYSTEM_PROMPT.strip(), "", style_instruction]
        if adjustments:
            parts.append(" ".join(adjustments))
        if user_context:
            parts.append(user_context)
        if custom:
            parts.append(f"Hướng dẫn đặc biệt: {custom}")
        parts.append(lang_instruction)
        return "\n".join(parts)

    def _call_ai_stream(self, user_message: str, stream_state: dict) -> str:
        """Gọi API với stream=True, render code blocks real-time"""
        if not self.token_manager.can_chat():
            err = "❌ Bạn đã hết token! Vui lòng nâng cấp tài khoản."
            if stream_state["current_text_label"]:
                self.after(0, lambda: stream_state["current_text_label"].configure(text=err))
            return err

        provider_id = self.settings_manager.get_provider()
        provider   = AI_PROVIDERS[provider_id]
        url        = provider["BASE_URL"]
        model      = provider["MODEL_NAME"]
        api_key    = self.api_key_manager.get_key()

        if not api_key:
            err = "❌ Không thể lấy API key! Vui lòng kiểm tra kết nối."
            if stream_state["current_text_label"]:
                self.after(0, lambda: stream_state["current_text_label"].configure(text=err))
            return err

        # ── Web search (Pro: không giới hạn / Free: 20 lượt/ngày) ────
        web_context = ""
        _slm = getattr(self, "search_limit_manager", None)
        _web_search_enabled = self.settings_manager.get("web_search")
        if _web_search_enabled is None: _web_search_enabled = True
        _can_search = (
            _web_search_enabled
            and hasattr(self, "web_search_engine")
            and self.web_search_engine.should_search(user_message)
            and (_slm is None or _slm.can_search())
        )

        if _can_search:
            def _status(txt):
                """Cập nhật label trạng thái từ thread phụ"""
                def _upd():
                    if (stream_state["current_text_label"]
                            and stream_state["current_text_label"].winfo_exists()):
                        stream_state["current_text_label"].configure(text=txt)
                self.after(0, _upd)

            # Set trạng thái tìm kiếm ngay lập tức
            _status("🔍 Đang tìm kiếm web...")
            web_context = self.web_search_engine.search_and_summarize(
                user_message, on_status=_status
            )
            if web_context:
                pass
                # Trừ 1 lượt (Free) sau khi thành công
                if _slm:
                    _slm.consume()
            else:
                pass
        elif _slm and not _slm.can_search() and hasattr(self, "web_search_engine") and self.web_search_engine.should_search(user_message):
            # Hết lượt — thông báo nhẹ trong chat
            _reset = _slm.reset_time_str()
            def _show_limit_warn():
                if (stream_state["current_text_label"]
                        and stream_state["current_text_label"].winfo_exists()):
                    stream_state["current_text_label"].configure(
                        text=f"⚠️ Đã hết 20 lượt tìm kiếm hôm nay. Reset sau {_reset}. (Trả lời từ kiến thức có sẵn)"
                    )
            self.after(0, _show_limit_warn)
        # ─────────────────────────────────────────────────────────────

        # Build messages
        # user_message là ai_message thực (có nội dung file), context lấy từ memory (display_text)
        # → Thay thế message cuối của context bằng user_message thực
        _is_pro = self.is_pro_user()
        messages = [{"role": "system", "content": self._get_dynamic_system_prompt()}]
        context = self.memory.get_context_for_api(pro_mode=_is_pro)

        if web_context and context:
            # Thay thế user message cuối cùng bằng phiên bản có web context + nội dung file
            messages.extend(context[:-1])  # Tất cả trừ tin cuối
            enriched = (
                f"{web_context}\n\n"
                f"Câu hỏi của người dùng: {user_message}"
            )
            messages.append({"role": "user", "content": enriched})
        elif context:
            # Giữ lịch sử, nhưng thay tin nhắn cuối bằng user_message thực (có nội dung file)
            messages.extend(context[:-1])
            messages.append({"role": "user", "content": user_message})
        else:
            messages.append({"role": "user", "content": user_message})

        accumulated = ""

        # Cập nhật trạng thái trước khi gọi AI
        def _set_status(txt):
            lbl = stream_state.get("current_text_label")
            if lbl:
                self.after(0, lambda t=txt: lbl.configure(text=t) if lbl.winfo_exists() else None)

        if not _can_search:
            # Nếu không search web, hiện trạng thái xử lý
            has_file = any(kw in user_message[:200] for kw in ["📄", "File:", "[Người dùng đã đính kèm"])
            if has_file:
                _set_status("📄 Đang đọc và phân tích file...")
            else:
                _set_status("▌")
        
        try:
            with requests.post(
                url,
                json={"model": model, "messages": messages, "stream": True},
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json",
                },
                stream=True,
                timeout=(5, 55),  # ✅ FIX: tuple timeout
            ) as response:

                if response.status_code != 200:
                    err = f"❌ Lỗi API: {response.status_code}"
                    if stream_state["current_text_label"]:
                        self.after(0, lambda: stream_state["current_text_label"].configure(text=err))
                    return err

                for raw_line in response.iter_lines():
                    if not raw_line:
                        continue

                    # Kiểm tra nếu user nhấn Esc dừng stream
                    if getattr(self, '_stop_streaming', False):
                        self._stop_streaming = False
                        break

                    line = raw_line.decode("utf-8") if isinstance(raw_line, bytes) else raw_line

                    if not line.startswith("data:"):
                        continue
                    data_str = line[5:].strip()
                    if data_str == "[DONE]":
                        break

                    try:
                        chunk = json.loads(data_str)
                        delta = chunk["choices"][0].get("delta", {})
                        token = delta.get("content", "")
                        if token:
                            # Reset label trạng thái khi nhận token đầu tiên
                            if not accumulated:
                                lbl = stream_state.get("current_text_label")
                                if lbl:
                                    self.after(0, lambda l=lbl: l.configure(text="") if l.winfo_exists() else None)
                            accumulated += token
                            self._process_stream_token(token, stream_state)
                            self._safe_scroll_to_bottom()
                    except Exception as e:
                        pass
                        continue

                # Finalize: nếu còn text hoặc code buffer chưa hiện
                self._finalize_stream_buffers(stream_state)
                
                # Cập nhật token usage
                self.token_manager.add_usage(len(accumulated) // 4)

        except Exception as e:
            err = f"❌ Lỗi kết nối: {str(e)}"
            if stream_state["current_text_label"]:
                self.after(0, lambda: stream_state["current_text_label"].configure(text=err))
            return err

        return accumulated
    
    def _process_stream_token(self, token: str, state: dict):
        """Process từng token để detect và render code blocks real-time"""
        # Thêm token vào buffer hiện tại
        if state["in_code_block"]:
            state["code_buffer"] += token
            
            # Check xem có đóng code block không
            if "```" in state["code_buffer"]:
                pass
                # Tìm vị trí của ```
                close_pos = state["code_buffer"].find("```")
                code_content = state["code_buffer"][:close_pos]
                remaining = state["code_buffer"][close_pos + 3:]
                
                
                # Finalize code block
                self._finalize_code_block(state, code_content)
                
                # Reset state và xử lý phần còn lại
                state["in_code_block"] = False
                state["code_buffer"] = ""
                state["code_language"] = ""
                
                # Tạo label mới cho text tiếp theo nếu có
                if remaining.strip():
                    state["text_buffer"] = remaining
                    self._update_text_label(state)
            else:
                # Vẫn đang trong code block, update real-time
                self._update_code_block(state)
        else:
            state["text_buffer"] += token
            
            # Check xem có mở code block không
            if "```" in state["text_buffer"]:
                pass
                # Tách text trước ``` và phần sau
                open_pos = state["text_buffer"].find("```")
                text_before = state["text_buffer"][:open_pos]
                after_marker = state["text_buffer"][open_pos + 3:]
                
                
                # Hiện text trước ``` (nếu có)
                if text_before.strip():
                    # Finalize text label hiện tại
                    if state["current_text_label"]:
                        formatted = self._format_streaming_text(text_before)
                        def update():
                            if state["current_text_label"] and state["current_text_label"].winfo_exists():
                                state["current_text_label"].configure(text=formatted)
                        self.after(0, update)
                
                # Detect language - có thể nằm trên cùng dòng hoặc dòng tiếp theo
                # Tìm newline đầu tiên sau ```
                newline_pos = after_marker.find('\n')
                if newline_pos == -1:
                    # Chưa có newline, language có thể chưa đầy đủ
                    # Chờ thêm tokens
                    if len(after_marker) > 20:  # Quá dài, coi như không có language
                        language = "text"
                        code_start = after_marker
                    else:
                        # Chưa đủ data, giữ nguyên trong text_buffer
                        return
                else:
                    # Có newline, lấy phần trước làm language
                    language_line = after_marker[:newline_pos].strip()
                    code_start = after_marker[newline_pos + 1:]
                    
                    
                    # Validate language (chỉ chấp nhận chữ cái, số, dấu gạch)
                    if language_line and all(c.isalnum() or c in ['-', '_', '+', '#'] for c in language_line):
                        language = language_line.lower()
                    else:
                        # Không phải language hợp lệ, coi như text
                        language = "text"
                        code_start = after_marker
                
                
                # Chuyển sang chế độ code block
                state["in_code_block"] = True
                state["code_language"] = language
                state["code_buffer"] = code_start
                state["text_buffer"] = ""
                state["current_text_label"] = None
                
                # Tạo code block UI
                self._create_code_block_ui(state)
            else:
                # Text thường, update label
                self._update_text_label(state)
    
    def _update_text_label(self, state: dict):
        """Update text label với content mới"""
        if not state["current_text_label"]:
            # Tạo label mới
            state["current_text_label"] = CTkLabel(
                state["wrapper"],
                text="",
                wraplength=650,
                justify="left",
                font=ctk.CTkFont("Segoe UI", 13),
                text_color=UITheme.TEXT,
                anchor="nw",
            )
            state["current_text_label"].pack(anchor="w", pady=4, fill="x")
        
        formatted = self._format_streaming_text(state["text_buffer"])
        display_text = formatted + "▌"
        
        def update():
            if state["current_text_label"] and state["current_text_label"].winfo_exists():
                state["current_text_label"].configure(text=display_text)
        
        self.after(0, update)
    
    def _create_code_block_ui(self, state: dict):
        """Tạo UI cho code block mới"""
        
        # Finalize text label trước đó (xóa cursor)
        if state["current_text_label"] and state["text_buffer"]:
            final_text = self._format_streaming_text(state["text_buffer"])
            def finalize():
                if state["current_text_label"] and state["current_text_label"].winfo_exists():
                    state["current_text_label"].configure(text=final_text)
            self.after(0, finalize)
        
        state["current_text_label"] = None
        state["text_buffer"] = ""
        
        # Map language names
        lang_display = {
            "python": "Python",
            "javascript": "JavaScript",
            "js": "JavaScript",
            "typescript": "TypeScript",
            "ts": "TypeScript",
            "html": "HTML",
            "css": "CSS",
            "java": "Java",
            "cpp": "C++",
            "c": "C",
            "csharp": "C#",
            "cs": "C#",
            "php": "PHP",
            "ruby": "Ruby",
            "go": "Go",
            "rust": "Rust",
            "swift": "Swift",
            "kotlin": "Kotlin",
            "sql": "SQL",
            "bash": "Bash",
            "shell": "Shell",
            "json": "JSON",
            "xml": "XML",
            "yaml": "YAML",
            "markdown": "Markdown",
            "md": "Markdown",
        }
        
        display_lang = lang_display.get(state["code_language"].lower(), state["code_language"].upper())
        
        # Tạo code block frame
        def create_ui():
            try:
                code_frame = CTkFrame(
                    state["wrapper"],
                    fg_color=UITheme.SURFACE,
                    corner_radius=12,
                    border_width=1,
                    border_color=UITheme.BORDER,
                )
                code_frame.pack(fill="x", pady=5)
                
                # Header
                header = CTkFrame(code_frame, fg_color="transparent")
                header.pack(fill="x", padx=12, pady=(8, 4))
                
                CTkLabel(
                    header,
                    text=display_lang,
                    font=ctk.CTkFont("Segoe UI", 10, "bold"),
                    text_color=UITheme.MUTED,
                ).pack(side="left")
                
                # Textbox cho code
                code_textbox = CTkTextbox(
                    code_frame,
                    font=("Consolas", 12),
                    fg_color="#0f121a",
                    text_color="#d4d4d4",
                    wrap="none",
                    height=100,  # Bắt đầu với height nhỏ
                )
                code_textbox.pack(fill="both", expand=True, padx=12, pady=(6, 12))
                
                state["current_code_block"] = code_frame
                state["current_code_textbox"] = code_textbox
                
            except Exception as e:
                pass
        
        self._safe_after(0, create_ui)
    
    def _update_code_block(self, state: dict):
        if not state["current_code_textbox"]:
            return
        code_content = state["code_buffer"]
        captured_tb  = state["current_code_textbox"]
        def update():
            try:
                if captured_tb and captured_tb.winfo_exists():
                    captured_tb.configure(state="normal")
                    captured_tb.delete("1.0", "end")
                    captured_tb.insert("1.0", code_content + "▌")
                    captured_tb.configure(state="disabled")
                    captured_tb.configure(height=max(100, min(500, (code_content.count('\n')+1)*20)))
            except Exception as e:
                pass
        self._safe_after(0, update)

    def _finalize_code_block(self, state: dict, code_content: str):
        if not state["current_code_textbox"]:
            return
        captured_tb    = state["current_code_textbox"]
        captured_frame = state["current_code_block"]
        state["current_code_block"]   = None
        state["current_code_textbox"] = None
        def finalize():
            try:
                if captured_tb and captured_tb.winfo_exists():
                    captured_tb.configure(state="normal")
                    captured_tb.delete("1.0", "end")
                    captured_tb.insert("1.0", code_content.strip())
                    captured_tb.configure(state="disabled")
                    captured_tb.configure(height=max(100, min(500, (code_content.strip().count('\n')+1)*20)))
                if captured_frame and captured_frame.winfo_exists():
                    header = next((c for c in captured_frame.winfo_children() if isinstance(c, CTkFrame)), None)
                    if header and header.winfo_exists():
                        already = any(isinstance(w, CTkButton) and "Copy" in str(w.cget("text")) for w in header.winfo_children())
                        if not already:
                            def _do_copy(btn=None, _c=code_content.strip()):
                                try:
                                    self.clipboard_clear(); self.clipboard_append(_c); self.update()
                                    if btn and btn.winfo_exists():
                                        btn.configure(text="✅ Đã copy!", fg_color=UITheme.SUCCESS)
                                        self.after(1500, lambda: btn.configure(text="📋 Copy", fg_color=UITheme.SURFACE_ALT) if btn.winfo_exists() else None)
                                except Exception:
                                    pass
                            cb = CTkButton(header, text="📋 Copy", width=90, height=26,
                                           font=ctk.CTkFont("Segoe UI", 10),
                                           fg_color=UITheme.SURFACE_ALT, hover_color=UITheme.SURFACE_SOFT,
                                           text_color=UITheme.TEXT, corner_radius=6)
                            cb.configure(command=lambda b=cb: _do_copy(btn=b))
                            cb.pack(side="right")
            except Exception as e:
                pass
        self._safe_after(0, finalize)
    
    def _finalize_stream_buffers(self, state: dict):
        if state["in_code_block"] and state["code_buffer"]:
            self._finalize_code_block(state, state["code_buffer"])
        if state["current_text_label"] and state["text_buffer"]:
            final_text   = self._format_streaming_text(state["text_buffer"])
            captured_lbl = state["current_text_label"]
            captured_buf = state["text_buffer"]
            captured_wrapper = state.get("wrapper")

            def _fin():
                try:
                    if captured_lbl and captured_lbl.winfo_exists():
                        # Nếu có LaTeX trong text_buffer → render rồi thay thế label
                        if MATPLOTLIB_AVAILABLE and has_latex(captured_buf):
                            # Ẩn label text ban đầu
                            captured_lbl.configure(text="")
                            # Render từng segment
                            sub_segs = detect_latex_segments(captured_buf)
                            for stype, sdata in sub_segs:
                                if stype == "text":
                                    if sdata.strip():
                                        lbl = CTkLabel(
                                            captured_wrapper,
                                            text=self._format_streaming_text(sdata),
                                            wraplength=650,
                                            justify="left",
                                            font=ctk.CTkFont("Segoe UI", 13),
                                            text_color=UITheme.TEXT,
                                            anchor="nw",
                                        )
                                        lbl.pack(anchor="w", pady=2, fill="x")
                                else:
                                    is_blk = stype == "latex_block"
                                    ltx = LaTeXBlock(
                                        captured_wrapper,
                                        latex_expr=sdata,
                                        is_block=is_blk,
                                    )
                                    ltx.pack(pady=(2, 4), fill="x" if is_blk else None, anchor="w")
                        else:
                            captured_lbl.configure(text=final_text)
                except Exception:
                    pass
            self._safe_after(0, _fin)
        
        # Thêm action bar (copy + reload) vào cuối wrapper sau khi stream xong
        def _add_action_bar():
            try:
                wrapper = state.get("wrapper")
                if not wrapper or not wrapper.winfo_exists():
                    return
                
                # Kiểm tra đã có action bar chưa (tránh duplicate)
                for child in wrapper.winfo_children():
                    if isinstance(child, CTkFrame) and getattr(child, "_is_action_bar", False):
                        return
                
                action_bar = CTkFrame(wrapper, fg_color="transparent")
                action_bar._is_action_bar = True
                action_bar.pack(anchor="w", pady=(0, 4))
                
                def _copy_full():
                    full = state.get("text_buffer", "") + state.get("code_buffer", "")
                    # Lấy text từ tất cả label trong wrapper
                    try:
                        all_text = []
                        for child in wrapper.winfo_children():
                            if isinstance(child, CTkLabel) and hasattr(child, "cget"):
                                t = child.cget("text")
                                if t and t != "▌":
                                    all_text.append(t)
                        copy_text = "\n".join(all_text) if all_text else full
                        self.clipboard_clear()
                        self.clipboard_append(copy_text)
                        self.update()
                        btn_copy.configure(text="✅", fg_color=UITheme.SUCCESS)
                        self.after(1500, lambda: btn_copy.configure(text="📋", fg_color="transparent") if btn_copy.winfo_exists() else None)
                    except Exception:
                        pass
                
                btn_copy = CTkButton(
                    action_bar, text="📋",
                    width=28, height=28,
                    font=ctk.CTkFont("Segoe UI", 13),
                    fg_color="transparent",
                    hover_color=UITheme.SURFACE_ALT,
                    text_color=UITheme.MUTED,
                    corner_radius=6,
                    command=_copy_full,
                )
                btn_copy.pack(side="left", padx=2)
            except Exception as e:
                pass
        
        self.after(100, _add_action_bar)

    def _format_streaming_text(self, text: str) -> str:
        """
        Format streaming text để hiển thị bullet points
        
        Args:
            text: Text đang streaming
            
        Returns:
            Formatted text với bullet points
        """
        if not text:
            return text
        
        # Xử lý từng dòng
        lines = text.split('\n')
        formatted_lines = []
        
        for line in lines:
            # Nếu dòng bắt đầu bằng dấu -
            if line.strip().startswith('- '):
                # Thay - bằng bullet point •
                line = line.replace('- ', '• ', 1)
            elif line.strip().startswith('-'):
                # Trường hợp không có space sau - (vd: "-item" → "• item")
                # Chỉ thay dấu - đầu tiên trong phần stripped (bỏ qua indent)
                stripped = line.strip()
                indent = line[: len(line) - len(line.lstrip())]
                line = indent + '• ' + stripped[1:]
            
            formatted_lines.append(line)
        
        return '\n'.join(formatted_lines)
    

    def _finalize_stream_bubble(self, wrapper: CTkFrame, stream_label: CTkLabel, full_text: str):
        """Sau khi stream xong: xóa bubble tạm, render bubble hoàn chỉnh với code blocks"""
        wrapper.destroy()

        # Render lại đúng chuẩn (có parse code block)
        self.add_bot_message(full_text, save_to_memory=True)

    def call_ai_api(self, user_message: str) -> str:
        """Fallback non-stream API call (dùng cho send_ai_message)"""
        
        if not self.token_manager.can_chat():
            pass
            return "❌ Bạn đã hết token! Vui lòng nâng cấp tài khoản."

        provider_id = self.settings_manager.get_provider()
        provider = AI_PROVIDERS[provider_id]
        url = provider["BASE_URL"]
        model = provider["MODEL_NAME"]
        api_key = self.api_key_manager.get_key()


        if not api_key:
            pass
            return "❌ Không thể lấy API key! Vui lòng kiểm tra kết nối."

        messages = [{"role": "system", "content": self._get_dynamic_system_prompt()}]
        messages.extend(self.memory.get_context_for_api())
        messages.append({"role": "user", "content": user_message})


        try:
            pass
            response = requests.post(
                url,
                json={"model": model, "messages": messages},
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json",
                },
                timeout=(5, 55),  # ✅ FIX: tuple timeout
            )
            
            if response.status_code == 200:
                data = response.json()
                content = data["choices"][0]["message"]["content"]
                tokens = data.get("usage", {}).get("total_tokens", 100)
                self.token_manager.add_usage(tokens)
                return content
            else:
                error_msg = f"❌ Lỗi API: {response.status_code}"
                try:
                    error_detail = response.json()
                    error_msg += f"\n{error_detail}"
                except:
                    pass
                return error_msg
        except Exception as e:
            pass
            import traceback
            traceback.print_exc()
            return f"❌ Lỗi kết nối: {str(e)}"
    
    def disable_input(self):
        """Disable input controls"""
        try:
            self.entry.configure(state="disabled", placeholder_text=_t("CHAT_INPUT_PH_BUSY"))
        except Exception:
            try: self.entry.config(state="disabled")
            except Exception: pass
        self.send_btn.configure(state="disabled", text="⏹")
    
    def enable_input(self):
        """Enable input controls"""
        try:
            self.entry.configure(state="normal", placeholder_text=_t("CHAT_INPUT_PH"))
        except Exception:
            try: self.entry.config(state="normal")
            except Exception: pass
        try:
            self.send_btn.configure(state="normal", text="⏎")
        except Exception:
            pass
        # Đảm bảo tag EntryNoReturn vẫn còn sau khi re-enable
        try:
            tags = list(self.entry.bindtags())
            if "EntryNoReturn" not in tags:
                if "Text" in tags:
                    tags.insert(tags.index("Text"), "EntryNoReturn")
                else:
                    tags.insert(0, "EntryNoReturn")
                self.entry.bindtags(tags)
        except Exception:
            pass
        try:
            self.entry.focus_set()
        except Exception:
            pass
    
    def scroll_to_bottom(self):
        """Scroll chat to bottom"""
        def _do_scroll():
            try:
                if hasattr(self, "chat_area") and self.chat_area.winfo_exists():
                    self.chat_area.update_idletasks()
                    self.chat_area._parent_canvas.yview_moveto(1.0)
            except Exception:
                pass
        try:
            self.after(100, _do_scroll)
            self.after(250, _do_scroll)
        except RuntimeError:
            pass
    
    def toggle_sidebar(self):
        """Toggle sidebar - swap full <-> mini trong grid col 0"""
        if self.sidebar_visible:
            # Thu gọn: ẩn full sidebar, hiện mini
            self.sidebar.grid_remove()
            self.sidebar_mini.grid(row=0, column=0, sticky="nsw")
            self.sidebar_visible = False
        else:
            # Mở rộng: ẩn mini, hiện full sidebar
            self.sidebar_mini.grid_remove()
            self.sidebar.grid(row=0, column=0, sticky="nsw")
            self.sidebar_visible = True
    
    def show_quick_actions(self):
        """Show quick actions menu — dùng CTk popup thay tk.Menu (tránh system menu Windows)"""
        popup = tk.Toplevel(self)
        popup.overrideredirect(True)
        popup.attributes("-topmost", True)
        popup.configure(bg=UITheme.SURFACE_ALT)

        # Vị trí ngay tại con trỏ chuột
        mx = self.winfo_pointerx()
        my = self.winfo_pointery()

        frame = CTkFrame(
            popup,
            fg_color=UITheme.SURFACE_ALT,
            corner_radius=10,
            border_width=1,
            border_color=UITheme.BORDER,
        )
        frame.pack(fill="both", expand=True, padx=1, pady=1)

        def _close():
            try:
                popup.destroy()
            except Exception:
                pass

        def _make_item(icon_text, cmd):
            def _run():
                _close()
                self.after(50, cmd)
            btn = CTkButton(
                frame,
                text=icon_text,
                anchor="w",
                height=34,
                font=ctk.CTkFont("Segoe UI", 12),
                fg_color="transparent",
                hover_color=UITheme.SURFACE_SOFT,
                text_color=UITheme.TEXT,
                corner_radius=6,
                command=_run,
            )
            btn.pack(fill="x", padx=4, pady=2)

        _make_item("📎  Đính kèm file",  self.upload_any_file)
        _make_item("⚙️  Cài đặt",        self.show_settings)

        # Tính kích thước sau khi pack
        popup.update_idletasks()
        w = frame.winfo_reqwidth() + 10
        h = frame.winfo_reqheight() + 10
        popup.geometry(f"{w}x{h}+{mx}+{my - h - 4}")

        # Đóng khi click ra ngoài
        popup.bind("<FocusOut>", lambda e: _close())
        popup.lift()
    
    # ──────────────────────────────────────────────────
    # ATTACHMENT TRAY — giữ file/ảnh chờ người dùng gõ yêu cầu rồi mới gửi
    # ──────────────────────────────────────────────────

    def _refresh_attachment_strip(self):
        """Vẽ lại thanh attachment strip — nằm bên trong input_frame, trên ô nhập text"""
        # Xóa chip cũ
        for w in self.attachment_chips_frame.winfo_children():
            w.destroy()
        
        if not self.pending_attachments:
            self.attachment_strip.pack_forget()
            return
        
        # Pack attachment_strip vào đầu input_frame (trước entry_row)
        self.attachment_strip.pack_forget()
        try:
            input_frame = self._input_frame_ref
            children = input_frame.winfo_children()
            first_non_strip = None
            for child in children:
                if child != self.attachment_strip:
                    first_non_strip = child
                    break
            if first_non_strip:
                self.attachment_strip.pack(in_=input_frame, fill="x", padx=12, pady=(10, 0), before=first_non_strip)
            else:
                self.attachment_strip.pack(in_=input_frame, fill="x", padx=12, pady=(10, 0))
        except Exception:
            self.attachment_strip.pack(fill="x", padx=12, pady=(10, 0))
        
        for i, att in enumerate(self.pending_attachments):
            chip = self._make_attachment_chip(self.attachment_chips_frame, i, att, for_welcome=False)
            chip.pack(side="left", padx=(0, 8), pady=4)

    def _refresh_welcome_attachment_strip(self):
        """Vẽ lại attachment strip trong welcome screen"""
        if not hasattr(self, 'welcome_chips_frame') or not self.welcome_chips_frame.winfo_exists():
            return
        if not hasattr(self, 'welcome_input_box') or not self.welcome_input_box.winfo_exists():
            return
        
        # Xóa chip cũ
        for w in self.welcome_chips_frame.winfo_children():
            w.destroy()
        
        # Xác định chiều cao gốc dựa trên loại welcome screen
        _is_pro_welcome = (getattr(self, "ui_mode", "free") == "pro") and self.is_pro_user()
        _base_h = 120 if _is_pro_welcome else 108
        _chip_h = 70  # chiều cao thêm khi có chip (1 hàng chip ~70px)

        if not self.pending_attachments:
            self.welcome_attachment_outer.pack_forget()
            try:
                self.welcome_input_box.configure(height=_base_h)
            except Exception:
                pass
            return
        
        # Tăng chiều cao để chứa chip
        try:
            self.welcome_input_box.configure(height=_base_h + _chip_h)
        except Exception:
            pass

        # Pack strip vào đầu welcome_input_box (trước welcome_entry)
        self.welcome_attachment_outer.pack_forget()
        try:
            input_box = self.welcome_input_box
            children = input_box.winfo_children()
            first_non_strip = None
            for child in children:
                if child != self.welcome_attachment_outer:
                    first_non_strip = child
                    break
            if first_non_strip:
                self.welcome_attachment_outer.pack(in_=input_box, fill="x", pady=(10, 0), before=first_non_strip)
            else:
                self.welcome_attachment_outer.pack(in_=input_box, fill="x", pady=(10, 0))
        except Exception:
            self.welcome_attachment_outer.pack(fill="x", pady=(10, 0))
        
        for i, att in enumerate(self.pending_attachments):
            chip = self._make_attachment_chip(self.welcome_chips_frame, i, att, for_welcome=True)
            chip.pack(side="left", padx=(0, 8), pady=4)

    def _refresh_all_attachment_strips(self):
        """Vẽ lại cả 2 strip (chat + welcome) cùng lúc"""
        self._refresh_attachment_strip()
        self._refresh_welcome_attachment_strip()

    def _make_attachment_chip(self, chips_frame: CTkFrame, index: int, att: dict, for_welcome: bool = False) -> CTkFrame:
        """Tạo 1 chip file đính kèm kiểu ChatGPT (icon lớn + tên + loại + nút X)"""
        # Xác định loại file và màu sắc icon
        fname = att["name"]
        ftype = att["type"]
        ext = fname.rsplit(".", 1)[-1].lower() if "." in fname else ""
        
        code_exts = {"py", "js", "ts", "jsx", "tsx", "java", "cpp", "c", "cs", "go", "rs", "php", "rb", "swift", "kt", "html", "css", "json", "xml", "yaml", "yml", "sh", "bat"}
        img_exts  = {"png", "jpg", "jpeg", "gif", "webp", "bmp", "svg", "ico"}
        doc_exts  = {"pdf", "doc", "docx", "txt", "md", "csv", "xlsx", "xls", "pptx"}
        
        if ftype == "image" or ext in img_exts:
            icon_text  = "🖼️"
            icon_bg    = "#1e1e35"
            icon_color = "#7878e0"
            type_label = "Ảnh"
        elif ext in code_exts:
            icon_text  = "📝"
            icon_bg    = "#1a2e1a"
            icon_color = "#5db85d"
            type_label = f".{ext.upper()}"
        elif ext in doc_exts:
            icon_text  = "📄"
            icon_bg    = "#2e1a1a"
            icon_color = "#e07878"
            type_label = f".{ext.upper()}"
        else:
            icon_text  = "📎"
            icon_bg    = "#1e2530"
            icon_color = UITheme.MUTED
            type_label = "Tệp"
        
        # ── Outer chip card ──
        chip = CTkFrame(
            chips_frame,
            fg_color=UITheme.SURFACE_ALT,
            corner_radius=12,
            border_width=1,
            border_color=UITheme.BORDER,
            width=220,
            height=56,
        )
        chip.pack_propagate(False)  # Giữ kích thước cố định
        
        # ── Nội dung bên trong: icon | text | X ──
        inner = CTkFrame(chip, fg_color="transparent")
        inner.pack(fill="both", expand=True, padx=0, pady=0)
        
        # Icon box (vuông, màu nền riêng)
        icon_box = CTkFrame(
            inner,
            fg_color=icon_bg,
            corner_radius=10,
            width=44,
            height=44,
        )
        icon_box.pack(side="left", padx=(6, 8), pady=6)
        icon_box.pack_propagate(False)
        CTkLabel(
            icon_box,
            text=icon_text,
            font=ctk.CTkFont("Segoe UI", 20),
            text_color=icon_color,
        ).place(relx=0.5, rely=0.5, anchor="center")
        
        # Text block (tên + loại)
        txt_frame = CTkFrame(inner, fg_color="transparent")
        txt_frame.pack(side="left", fill="both", expand=True, pady=8)
        
        short_name = fname if len(fname) <= 20 else fname[:17] + "…"
        CTkLabel(
            txt_frame,
            text=short_name,
            font=ctk.CTkFont("Segoe UI", 12, "bold"),
            text_color=UITheme.TEXT,
            anchor="w",
        ).pack(anchor="w")
        
        CTkLabel(
            txt_frame,
            text=type_label,
            font=ctk.CTkFont("Segoe UI", 10),
            text_color=UITheme.MUTED,
            anchor="w",
        ).pack(anchor="w")
        
        # Nút X (góc phải)
        def _remove(idx=index):
            if idx < len(self.pending_attachments):
                self.pending_attachments.pop(idx)
            self._refresh_all_attachment_strips()
        
        CTkButton(
            inner,
            text="✕",
            width=20,
            height=20,
            font=ctk.CTkFont("Segoe UI", 9, "bold"),
            fg_color="transparent",
            hover_color=UITheme.DANGER,
            text_color=UITheme.MUTED,
            corner_radius=10,
            command=_remove,
        ).pack(side="right", padx=(0, 6), pady=0, anchor="n")
        
        return chip

    def upload_any_file(self):
        """Upload bất kỳ loại file nào — đính kèm vào tray"""
        filepath = filedialog.askopenfilename(
            title="Chọn file đính kèm",
            filetypes=[("Tất cả file", "*.*")]
        )
        if not filepath:
            return
        
        file_info, error = self.file_manager.read_file(filepath)
        if error:
            pass
            messagebox.showerror("Lỗi", error)
            return
        
        self.file_manager.add_file(file_info)
        att_type = "image" if file_info.file_type == FileType.IMAGE else "file"
        self.pending_attachments.append({
            "type": att_type,
            "name": file_info.name,
            "file_info": file_info,
        })
        
        # Nếu đang ở welcome screen → hiện chip ở đó, không chuyển sang chat
        is_welcome = self.welcome_frame is not None
        if is_welcome:
            self._refresh_welcome_attachment_strip()
            if hasattr(self, 'welcome_entry') and self.welcome_entry.winfo_exists():
                self.welcome_entry.focus_set()
        else:
            self._refresh_attachment_strip()
            self.entry.focus_set()

    # Keep old names as aliases for compatibility
    def upload_file(self):
        self.upload_any_file()

    def upload_image(self):
        self.upload_any_file()
    
    def send_ai_message(self, message: str):
        """Send message to AI without showing in chat (used for file uploads)"""
        
        # Disable input
        self.disable_input()
        
        # Show loading indicator
        loading_frame = CTkFrame(self.chat_area, fg_color="transparent")
        loading_frame.pack(fill="x", pady=8, padx=20)
        
        CTkLabel(
            loading_frame,
            text="⏳ AI đang xử lý file...",
            font=ctk.CTkFont("Segoe UI", 11),
            text_color=UITheme.MUTED,
        ).pack(anchor="w")
        
        def fetch_response():
            pass
            try:
                response_text = self.call_ai_api(message)
                
                def update_ui():
                    try:
                        # Remove loading indicator
                        loading_frame.destroy()
                        # Add bot response
                        self.add_bot_message(response_text)
                        # Re-enable input
                        self.enable_input()
                    except Exception as e:
                        pass
                        import traceback
                        traceback.print_exc()
                
                self.after(0, update_ui)
            except Exception as e:
                pass
                import traceback
                traceback.print_exc()
                
                def show_error():
                    try:
                        loading_frame.destroy()
                        self.add_bot_message(f"❌ Lỗi khi xử lý: {str(e)}")
                        self.enable_input()
                    except:
                        pass
                
                self.after(0, show_error)
        
        threading.Thread(target=fetch_response, daemon=True).start()
    
    def show_settings(self):
        """Show settings - redirect to real settings"""
        self._show_settings_real()
    

    # ==================== CHỨC NĂNG SIDEBAR ====================

    def _show_search(self):
        """Tìm kiếm đoạn chat — overlay hiện đại, hiện tất cả chat ngay, lọc realtime"""
        username = getattr(self, 'auth_manager', None) and self.auth_manager.get_username() or ''
        if not username:
            messagebox.showwarning("Chưa đăng nhập", "Vui lòng đăng nhập để sử dụng tìm kiếm.")
            return

        # ── Overlay phủ toàn bộ cửa sổ chính ─────────────────────────
        overlay = tk.Frame(self, bg="#0a0c12")
        overlay.place(x=0, y=0, relwidth=1, relheight=1)
        overlay.lift()

        def _close_overlay(e=None):
            try:
                overlay.place_forget()
                overlay.destroy()
            except Exception:
                pass

        overlay.bind("<Button-1>", lambda e: _close_overlay() if e.widget == overlay else None)

        # ── Hộp tìm kiếm căn giữa ─────────────────────────────────────
        BOX_W, BOX_H = 620, 540
        box = CTkFrame(overlay,
                       fg_color=UITheme.SURFACE_ALT,
                       corner_radius=16,
                       border_width=1,
                       border_color=UITheme.BORDER_BRIGHT,
                       width=BOX_W, height=BOX_H)
        box.place(relx=0.5, rely=0.5, anchor="center")
        box.pack_propagate(False)

        # ── Thanh tìm kiếm ────────────────────────────────────────────
        top_bar = CTkFrame(box, fg_color="transparent", height=52)
        top_bar.pack(fill="x", padx=14, pady=(12, 0))
        top_bar.pack_propagate(False)

        CTkLabel(top_bar, text="🔍",
                 font=ctk.CTkFont("Segoe UI", 14),
                 text_color=UITheme.MUTED,
                 width=24).pack(side="left", padx=(2, 4))

        search_var = tk.StringVar()
        search_entry = CTkEntry(
            top_bar,
            textvariable=search_var,
            placeholder_text=_t("SIDEBAR_SEARCH_PH"),
            font=ctk.CTkFont("Segoe UI", 13),
            height=38,
            fg_color=UITheme.SURFACE,
            border_color=UITheme.BORDER,
            border_width=1,
            text_color=UITheme.TEXT,
            corner_radius=10,
        )
        search_entry.pack(side="left", fill="x", expand=True, padx=(0, 8))
        search_entry.focus()

        CTkButton(top_bar, text="✕",
                  width=30, height=30,
                  font=ctk.CTkFont("Segoe UI", 12),
                  fg_color="transparent",
                  hover_color=UITheme.SURFACE_SOFT,
                  text_color=UITheme.MUTED,
                  corner_radius=15,
                  command=_close_overlay).pack(side="right")

        # Đường kẻ ngăn cách
        CTkFrame(box, height=1, fg_color=UITheme.BORDER).pack(fill="x", padx=0, pady=(10, 0))

        # ── Khu vực kết quả ───────────────────────────────────────────
        result_scroll = CTkScrollableFrame(
            box,
            fg_color=UITheme.SURFACE_ALT,
            corner_radius=0,
        )
        result_scroll.pack(fill="both", expand=True, padx=0, pady=(4, 10))

        # ── Hàm tính nhãn thời gian ───────────────────────────────────
        def _time_label(session) -> str:
            try:
                d = datetime.fromisoformat(session.timestamp).date()
                today = datetime.now().date()
                diff = (today - d).days
                if diff == 0:   return "Today"
                if diff == 1:   return "Yesterday"
                if diff <= 7:   return "Past week"
                if diff <= 30:  return "Past month"
                return d.strftime("%d/%m/%Y")
            except Exception:
                return ""

        # ── Render danh sách session ───────────────────────────────────
        def _render(sessions):
            for w in result_scroll.winfo_children():
                w.destroy()

            if not sessions:
                CTkLabel(result_scroll,
                         text=_t("SIDEBAR_NO_RESULTS"),
                         font=ctk.CTkFont("Segoe UI", 11),
                         text_color=UITheme.MUTED,
                         fg_color="transparent").pack(pady=30)
                return

            for s in sessions:
                title = s.title if len(s.title) <= 50 else s.title[:48] + "…"
                time_str = _time_label(s)

                def _open(sid=s.id):
                    _close_overlay()
                    self.after(80, lambda: self.load_session(sid))

                # Mỗi item là 1 row ngang với icon + title + time
                row = CTkFrame(result_scroll,
                               fg_color="transparent",
                               corner_radius=8,
                               height=46)
                row.pack(fill="x", padx=10, pady=2)
                row.pack_propagate(False)

                # Icon
                icon_lbl = CTkLabel(row, text="💬",
                                    font=ctk.CTkFont("Segoe UI", 13),
                                    text_color=UITheme.MUTED,
                                    fg_color="transparent",
                                    width=30)
                icon_lbl.place(x=10, y=13)

                # Title
                title_lbl = CTkLabel(row, text=title,
                                     font=ctk.CTkFont("Segoe UI", 12),
                                     text_color=UITheme.TEXT,
                                     fg_color="transparent",
                                     anchor="w")
                title_lbl.place(x=48, y=13)

                # Time label bên phải
                if time_str:
                    time_lbl = CTkLabel(row, text=time_str,
                                        font=ctk.CTkFont("Segoe UI", 10),
                                        text_color=UITheme.MUTED,
                                        fg_color="transparent",
                                        anchor="e",
                                        width=80)
                    time_lbl.place(relx=1.0, x=-90, y=15)

                # Hover + click trên toàn row
                def _enter(e, r=row): r.configure(fg_color=UITheme.SURFACE_SOFT)
                def _leave(e, r=row): r.configure(fg_color="transparent")
                def _click(e, fn=_open): fn()

                for w in [row, icon_lbl, title_lbl]:
                    w.bind("<Enter>", _enter)
                    w.bind("<Leave>", _leave)
                    w.bind("<Button-1>", _click)
                if time_str:
                    time_lbl.bind("<Enter>", _enter)
                    time_lbl.bind("<Leave>", _leave)
                    time_lbl.bind("<Button-1>", _click)

        # Hiện tất cả chat ngay khi mở
        _render(self.memory.chat_sessions)

        # ── Lọc realtime khi gõ ───────────────────────────────────────
        def _on_type(*args):
            keyword = search_var.get().strip().lower()
            if not keyword:
                _render(self.memory.chat_sessions)
                return
            matched = []
            for s in self.memory.chat_sessions:
                if keyword in s.title.lower():
                    matched.append(s)
                    continue
                try:
                    content = self.memory.load_session_content(s.id)
                    if content:
                        msgs = content.get("history", content.get("messages", []))
                        for msg in msgs:
                            if keyword in str(msg.get("content", "")).lower():
                                matched.append(s)
                                break
                except Exception:
                    pass
            _render(matched)

        search_var.trace_add("write", _on_type)
        search_entry.bind("<Escape>", _close_overlay)

    def _show_apps(self):
        """Danh sách ứng dụng / công cụ nhanh"""
        win = ctk.CTkToplevel(self)
        win.title("Ứng dụng")
        win.geometry("420x480")
        win.resizable(False, False)
        win.transient(self)  # Chỉ hiển thị trên cửa sổ chính
        win.grab_set()

        win.update_idletasks()
        sw, sh = win.winfo_screenwidth(), win.winfo_screenheight()
        win.geometry(f"420x480+{(sw-420)//2}+{(sh-480)//2}")

        CTkLabel(win, text="⚙  Ứng dụng",
                 font=ctk.CTkFont("Segoe UI", 15, "bold"),
                 text_color=UITheme.TEXT).pack(pady=(18, 4), padx=20, anchor="w")
        CTkLabel(win, text=_t("TOOLS_TITLE"),
                 font=ctk.CTkFont("Segoe UI", 10),
                 text_color=UITheme.MUTED).pack(padx=20, anchor="w", pady=(0, 14))

        scroll = CTkScrollableFrame(win, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20)

        apps = [
            ("💬", "Chat mới",          "Bắt đầu đoạn chat mới",             self.new_chat),
            ("🔍", "Tìm kiếm",         "Tìm kiếm trong lịch sử chat",        self._show_search),
            ("⚙", "Cài đặt",          "Cài đặt AI, giao diện, token",       self._show_settings_real),
            ("🛒", "Đăng ký / Nâng cấp","Mua gói Pro tại shop GromGPT",       lambda: webbrowser.open(SHOP_URL)),
        ]

        for icon, name, desc, cmd in apps:
            row = CTkFrame(scroll, fg_color=UITheme.SURFACE_ALT, corner_radius=10)
            row.pack(fill="x", pady=4)

            CTkButton(row, text="",
                      width=44, height=44,
                      font=ctk.CTkFont("Segoe UI", 20),
                      fg_color=UITheme.SURFACE_SOFT,
                      hover_color=UITheme.BORDER,
                      text_color=UITheme.TEXT,
                      corner_radius=10,
                      command=lambda c=cmd: (win.destroy(), c())).pack(side="left", padx=(10, 0), pady=8)

            inner = CTkFrame(row, fg_color="transparent")
            inner.pack(side="left", fill="x", expand=True, padx=12, pady=8)
            CTkLabel(inner, text=f"{icon}  {name}",
                     font=ctk.CTkFont("Segoe UI", 12, "bold"),
                     text_color=UITheme.TEXT, anchor="w").pack(anchor="w")
            CTkLabel(inner, text=desc,
                     font=ctk.CTkFont("Segoe UI", 10),
                     text_color=UITheme.MUTED, anchor="w").pack(anchor="w")

            CTkButton(row, text="→",
                      width=34, height=34,
                      font=ctk.CTkFont("Segoe UI", 14),
                      fg_color="transparent",
                      hover_color=UITheme.BORDER,
                      text_color=UITheme.MUTED,
                      corner_radius=8,
                      command=lambda c=cmd: (win.destroy(), c())).pack(side="right", padx=10)

        CTkButton(win, text=_t("BTN_CLOSE"),
                  font=ctk.CTkFont("Segoe UI", 11),
                  height=36, fg_color=UITheme.SURFACE_ALT,
                  hover_color=UITheme.SURFACE_SOFT,
                  corner_radius=8,
                  command=win.destroy).pack(pady=14, padx=20, fill="x")

    def _show_projects(self):
        """Quản lý dự án - nhóm các đoạn chat theo dự án"""
        win = ctk.CTkToplevel(self)
        win.title("Dự án")
        win.geometry("460x520")
        win.resizable(False, False)
        win.transient(self)  # Chỉ hiển thị trên cửa sổ chính
        win.grab_set()
        win.update_idletasks()
        sw, sh = win.winfo_screenwidth(), win.winfo_screenheight()
        win.geometry(f"460x520+{(sw-460)//2}+{(sh-520)//2}")

        CTkLabel(win, text="📁  Dự án",
                 font=ctk.CTkFont("Segoe UI", 15, "bold"),
                 text_color=UITheme.TEXT).pack(pady=(18, 4), padx=20, anchor="w")
        CTkLabel(win, text=_t("PROJECT_TITLE"),
                 font=ctk.CTkFont("Segoe UI", 10),
                 text_color=UITheme.MUTED).pack(padx=20, anchor="w", pady=(0, 12))

        # Load projects từ memory/settings
        projects_key = "projects"
        projects = self.settings_manager.get(projects_key) or {}

        scroll = CTkScrollableFrame(win, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=20)

        self._render_projects(scroll, projects, projects_key, win)

        # Nút tạo dự án mới
        def _new_project():
            name = ctk.CTkInputDialog(text="Tên dự án:", title="Dự án mới").get_input()
            if name and name.strip():
                projects[name.strip()] = []
                self.settings_manager.set(projects_key, projects)
                for w in scroll.winfo_children(): w.destroy()
                self._render_projects(scroll, projects, projects_key, win)

        CTkButton(win, text="➕  Tạo dự án mới",
                  font=ctk.CTkFont("Segoe UI", 12, "bold"),
                  height=38, fg_color=UITheme.ACCENT,
                  hover_color=UITheme.ACCENT_HOVER,
                  corner_radius=10,
                  command=_new_project).pack(pady=(8, 6), padx=20, fill="x")

        CTkButton(win, text=_t("BTN_CLOSE"),
                  height=34, fg_color=UITheme.SURFACE_ALT,
                  hover_color=UITheme.SURFACE_SOFT,
                  font=ctk.CTkFont("Segoe UI", 11),
                  corner_radius=8,
                  command=win.destroy).pack(pady=(0, 14), padx=20, fill="x")

    def _render_projects(self, scroll, projects, projects_key, win):
        """Render danh sách dự án"""
        if not projects:
            CTkLabel(scroll, text="Chưa có dự án nào.\nNhấn '➕ Tạo dự án mới' để bắt đầu.",
                     font=ctk.CTkFont("Segoe UI", 11),
                     text_color=UITheme.MUTED,
                     justify="center").pack(pady=30)
            return

        for pname, session_ids in list(projects.items()):
            pframe = CTkFrame(scroll, fg_color=UITheme.SURFACE_ALT, corner_radius=10)
            pframe.pack(fill="x", pady=4)

            hdr = CTkFrame(pframe, fg_color="transparent")
            hdr.pack(fill="x", padx=10, pady=(8, 4))

            CTkLabel(hdr, text=f"📁  {pname}",
                     font=ctk.CTkFont("Segoe UI", 12, "bold"),
                     text_color=UITheme.TEXT).pack(side="left")

            # Nút xóa dự án
            def _del(pn=pname):
                if messagebox.askyesno("Xóa dự án", f"Xóa dự án \"{pn}\"?"):
                    del projects[pn]
                    self.settings_manager.set(projects_key, projects)
                    for w in scroll.winfo_children(): w.destroy()
                    self._render_projects(scroll, projects, projects_key, win)
            CTkButton(hdr, text="🗑", width=28, height=28,
                      fg_color="transparent", hover_color=UITheme.BORDER,
                      text_color=UITheme.DANGER, font=ctk.CTkFont("Segoe UI", 12),
                      corner_radius=6, command=_del).pack(side="right")

            # Thêm chat vào dự án
            def _add_chat(pn=pname):
                if not self.memory.current_session_id:
                    messagebox.showinfo("Thêm vào dự án", "Vui lòng mở một đoạn chat trước.")
                    return
                sid = self.memory.current_session_id
                if sid not in projects[pn]:
                    projects[pn].append(sid)
                    self.settings_manager.set(projects_key, projects)
                    for w in scroll.winfo_children(): w.destroy()
                    self._render_projects(scroll, projects, projects_key, win)
            CTkButton(hdr, text="+ Chat hiện tại", height=26,
                      font=ctk.CTkFont("Segoe UI", 9),
                      fg_color=UITheme.SURFACE_SOFT,
                      hover_color=UITheme.BORDER,
                      text_color=UITheme.MUTED,
                      corner_radius=6, command=_add_chat).pack(side="right", padx=4)

            # Liệt kê chat trong dự án
            sessions_in = [s for s in self.memory.chat_sessions if s.id in session_ids]
            if sessions_in:
                for s in sessions_in:
                    title = s.title[:36] + "…" if len(s.title) > 36 else s.title
                    def _open(sid=s.id):
                        win.destroy(); self.load_session(sid)
                    CTkButton(pframe, text=f"  💬  {title}",
                              font=ctk.CTkFont("Segoe UI", 10),
                              height=28, fg_color="transparent",
                              hover_color=UITheme.SURFACE_SOFT,
                              text_color=UITheme.MUTED, anchor="w",
                              corner_radius=6, command=_open).pack(fill="x", padx=8, pady=1)
            else:
                CTkLabel(pframe, text="  (Chưa có đoạn chat)",
                         font=ctk.CTkFont("Segoe UI", 10),
                         text_color=UITheme.BORDER).pack(anchor="w", padx=12, pady=(0, 8))

    def _show_group_chat(self):
        """Đoạn chat nhóm - tạo/quản lý nhóm chat nhiều người"""
        win = ctk.CTkToplevel(self)
        win.title("Đoạn chat nhóm")
        win.geometry("440x400")
        win.resizable(False, False)
        win.transient(self)  # Chỉ hiển thị trên cửa sổ chính
        win.grab_set()
        win.update_idletasks()
        sw, sh = win.winfo_screenwidth(), win.winfo_screenheight()
        win.geometry(f"440x400+{(sw-440)//2}+{(sh-400)//2}")

        CTkLabel(win, text="👥  Đoạn chat nhóm",
                 font=ctk.CTkFont("Segoe UI", 15, "bold"),
                 text_color=UITheme.TEXT).pack(pady=(18, 4), padx=20, anchor="w")
        CTkLabel(win, text=_t("SETTINGS_WDMATCH"),
                 font=ctk.CTkFont("Segoe UI", 10),
                 text_color=UITheme.MUTED).pack(padx=20, anchor="w", pady=(0, 16))

        info_frame = CTkFrame(win, fg_color=UITheme.SURFACE_ALT, corner_radius=14)
        info_frame.pack(fill="x", padx=20, pady=(0, 16))

        features = [
            ("👥", "Chat nhóm nhiều người",       "Tạo phòng chat với nhiều thành viên"),
            ("🔗", "Chia sẻ đoạn chat",           "Gửi link đoạn chat cho người khác"),
            ("📊", "Thống kê nhóm",               "Xem hoạt động của nhóm"),
        ]
        for icon, name, desc in features:
            row = CTkFrame(info_frame, fg_color="transparent")
            row.pack(fill="x", padx=16, pady=6)
            CTkLabel(row, text=icon, font=ctk.CTkFont("Segoe UI", 18),
                     width=32).pack(side="left")
            inner = CTkFrame(row, fg_color="transparent")
            inner.pack(side="left", padx=8)
            CTkLabel(inner, text=name,
                     font=ctk.CTkFont("Segoe UI", 11, "bold"),
                     text_color=UITheme.TEXT, anchor="w").pack(anchor="w")
            CTkLabel(inner, text=desc,
                     font=ctk.CTkFont("Segoe UI", 9),
                     text_color=UITheme.MUTED, anchor="w").pack(anchor="w")

        CTkButton(win, text="🌐  Theo dõi cập nhật",
                  font=ctk.CTkFont("Segoe UI", 12, "bold"),
                  height=38, fg_color=UITheme.ACCENT,
                  hover_color=UITheme.ACCENT_HOVER,
                  corner_radius=10,
                  command=lambda: webbrowser.open(SHOP_URL)).pack(pady=(0, 8), padx=20, fill="x")

        CTkButton(win, text=_t("BTN_CLOSE"),
                  height=34, fg_color=UITheme.SURFACE_ALT,
                  hover_color=UITheme.SURFACE_SOFT,
                  font=ctk.CTkFont("Segoe UI", 11),
                  corner_radius=8,
                  command=win.destroy).pack(pady=(0, 16), padx=20, fill="x")

    def show_personal_menu(self):
        """
        Menu cá nhân - cả 2 trường hợp đều hiển thị giống nhau:
        - Sidebar THU GỌN: popup bên phải sidebar_mini
        - Sidebar MỞ: popup ở cùng vị trí tương đối
        Cả hai đều sử dụng tk.Toplevel popup giống hệt nhau
        Menu tự động ẩn khi mất focus và hiện lại khi focus trở lại
        """
        try:
            pass
            
            username = getattr(self, 'auth_manager', None) and self.auth_manager.get_username() or ''
            fc       = username[0].upper() if username else "?"
            

            # ── Đóng nếu đang mở ──
            try:
                if hasattr(self, "_personal_panel") and self._personal_panel:
                    pass
                    if self._personal_panel.winfo_exists():
                        self._personal_panel.destroy()
                    self._personal_panel = None
                    return
            except Exception as e:
                pass
                self._personal_panel = None

            # ── Helper: build nội dung menu vào bất kỳ container nào ──
            def _build(container, close_fn):
                pass
                try:
                    # Header
                    header = CTkFrame(container, fg_color="transparent")
                    header.pack(fill="x", padx=14, pady=(12, 6))

                    CTkLabel(header, text=fc,
                             width=36, height=36,
                             font=ctk.CTkFont("Segoe UI", 14, "bold"),
                             fg_color=UITheme.ACCENT, text_color="white",
                             corner_radius=18).pack(side="left", padx=(0, 10))

                    name_col = CTkFrame(header, fg_color="transparent")
                    name_col.pack(side="left", fill="both", expand=True)

                    # ── Username row + animated checkmark ──────────────
                    _pm_is_admin = self.is_admin_user()
                    _pm_badges = []
                    if _pm_is_admin:
                        _pm_badges.append(("ADMIN", "#ff6b35"))
                        _pm_badges.append(("PRO",   UITheme.ACCENT))
                        _pm_badges.append(("VIP",   "#c084fc"))

                    uname_row = CTkFrame(name_col, fg_color="transparent")
                    uname_row.pack(anchor="w")

                    CTkLabel(uname_row, text=username,
                             font=ctk.CTkFont("Segoe UI", 12, "bold"),
                             text_color=UITheme.TEXT, anchor="w").pack(side="left")

                    if _pm_badges:
                        _ck_sz = 15
                        _ck_cv = tk.Canvas(uname_row, width=_ck_sz, height=_ck_sz,
                                           bg=UITheme.SURFACE_ALT, highlightthickness=0)
                        _ck_cv.pack(side="left", padx=(5, 0))
                        _ck_base_pm = _pm_badges[0][1]
                        _ck_seq_pm  = [_ck_base_pm, "#ffffff", _ck_base_pm, "#aaffee"]
                        _ck_stp_pm  = [0]

                        def _draw_ck_pm(cv, col):
                            cv.delete("all")
                            cv.create_oval(1, 1, _ck_sz-1, _ck_sz-1,
                                           fill=UITheme.SURFACE_ALT, outline=col, width=1)
                            cv.create_line(3, 8, 6, 11, width=2, fill=col, capstyle="round")
                            cv.create_line(6, 11, 12, 4, width=2, fill=col, capstyle="round")

                        def _anim_ck_pm():
                            try:
                                if not _ck_cv.winfo_exists(): return
                            except Exception: return
                            _draw_ck_pm(_ck_cv, _ck_seq_pm[_ck_stp_pm[0] % len(_ck_seq_pm)])
                            _ck_stp_pm[0] += 1
                            _ck_cv.after(450, _anim_ck_pm)

                        _draw_ck_pm(_ck_cv, _ck_base_pm)
                        _ck_cv.after(600, _anim_ck_pm)

                        # Badge pills dòng riêng
                        badge_row_pm = CTkFrame(name_col, fg_color="transparent")
                        badge_row_pm.pack(anchor="w", pady=(2, 0))

                        def _mk_badge_anim_pm(lbl, colors, step):
                            def _tick():
                                try:
                                    if not lbl.winfo_exists(): return
                                    lbl.configure(fg=colors[step[0] % len(colors)])
                                except Exception: return
                                step[0] += 1
                                lbl.after(600, _tick)
                            return _tick

                        for _bt, _bc in _pm_badges:
                            _pill = tk.Frame(badge_row_pm, bg=UITheme.SURFACE_ALT,
                                             highlightbackground=_bc,
                                             highlightthickness=1, bd=0)
                            _pill.pack(side="left", padx=(0, 3))
                            _bl = tk.Label(_pill, text=_bt,
                                           font=("Segoe UI", 7, "bold"),
                                           fg=_bc, bg=UITheme.SURFACE_ALT,
                                           padx=4, pady=0)
                            _bl.pack()
                            _bs = [0]
                            _pill.after(400, _mk_badge_anim_pm(_bl, [_bc, "#ffffff", _bc], _bs))

                    email_label = CTkLabel(name_col, text="Đang tải...",
                                           font=ctk.CTkFont("Segoe UI", 10),
                                           text_color=UITheme.MUTED, anchor="w")
                    email_label.pack(anchor="w")

                    plan_label = CTkLabel(name_col, text="",
                                          font=ctk.CTkFont("Segoe UI", 9, "bold"),
                                          text_color=UITheme.ACCENT_LIGHT, anchor="w")
                    plan_label.pack(anchor="w")

                    CTkFrame(container, height=1, fg_color=UITheme.BORDER).pack(fill="x", padx=10, pady=4)

                    def _item(icon, label, cmd, color=None, has_arrow=False):
                        row = CTkFrame(container, fg_color="transparent", height=38, corner_radius=8)
                        row.pack(fill="x", padx=6, pady=1)
                        row.pack_propagate(False)
                        CTkButton(row,
                                  text=f"  {icon}   {label}",
                                  font=ctk.CTkFont("Segoe UI", 11),
                                  fg_color="transparent",
                                  hover_color=UITheme.SURFACE_SOFT,
                                  text_color=color if color else UITheme.TEXT,
                                  anchor="w", height=36, corner_radius=8,
                                  command=lambda c=cmd: (close_fn(), c()),
                                  ).pack(side="left", fill="both", expand=True)
                        if has_arrow:
                            CTkLabel(row, text="›", font=ctk.CTkFont("Segoe UI", 14),
                                     text_color=UITheme.MUTED, width=18).pack(side="right", padx=(0, 8))

                    # Chỉ hiện nút nâng cấp nếu user CHƯA phải Pro — dùng is_pro_user() đã xóa cache
                    is_pro_check = self.is_pro_user()
                    
                    if not is_pro_check:
                        _item("🛒", "Nâng cấp Pro", lambda: webbrowser.open(SHOP_URL), color=UITheme.ACCENT_LIGHT)
                    else:
                        pass  # Pro user: không cần nút chuyển UI mode nữa
                    
                    _item("✧", "Cá nhân hóa",   self._show_personalize)
                    CTkFrame(container, height=1, fg_color=UITheme.BORDER).pack(fill="x", padx=10, pady=3)
                    _item("⚙", "Cài đặt",       self._show_settings_real)
                    _item("?", "Trợ giúp",      lambda: webbrowser.open(f"{KEYBOX}/help.php"), has_arrow=True)
                    CTkFrame(container, height=1, fg_color=UITheme.BORDER).pack(fill="x", padx=10, pady=3)
                    BITCOIN_ADDRESS = "bc1qza5xqetzhmpvfq5rvhgrmazej33h55advuvk4p"
                    _QR_B64 = "iVBORw0KGgoAAAANSUhEUgAAAMgAAADICAIAAAAiOjnJAAABCGlDQ1BJQ0MgUHJvZmlsZQAAeJxjYGA8wQAELAYMDLl5JUVB7k4KEZFRCuwPGBiBEAwSk4sLGHADoKpv1yBqL+viUYcLcKakFicD6Q9ArFIEtBxopAiQLZIOYWuA2EkQtg2IXV5SUAJkB4DYRSFBzkB2CpCtkY7ETkJiJxcUgdT3ANk2uTmlyQh3M/Ck5oUGA2kOIJZhKGYIYnBncAL5H6IkfxEDg8VXBgbmCQixpJkMDNtbGRgkbiHEVBYwMPC3MDBsO48QQ4RJQWJRIliIBYiZ0tIYGD4tZ2DgjWRgEL7AwMAVDQsIHG5TALvNnSEfCNMZchhSgSKeDHkMyQx6QJYRgwGDIYMZAKbWPz9HbOBQAABd70lEQVR4nO29WdBtSVYetjL33mf8zz/cujV0DXS3oLuhW24kBglMt8Nh6YUHB3aEgxABEcbuB0uWHx2yDY6Qww4/8EBYvPoBtzVYaHiR1BqsAVoghy2DGQw0bkRT0F093Br+8Ux7yFx++G5+tc7eZ+97/jvULeCuqKg49/z75M5cuXLNa6W789zz8gyeweMG/7Qn8Az+cMIzwnoGTwSeEdYzeCKQxxi990VR1HW93W4nk0nmJcYYQhCRF1988fu+7/v+7J/9sx/96Ec//vGPZ1mW57n3XkRU1Tn3tOf/DN5TePvtt19//fXXX3/985///Oc+97mrq6uTk5Obm5ssH5VlOZ/Pm6ZRVe+9Wxyf5nmeZdlyuTw9PfXer5bXWZZ993d/92c+85nv//7vPzo6CiFkWVbXtfc+yzK8Q1VF5Blt/RGE5XI5n8+dc5/97Gd/8id/8q233tqWtfcedNI0zXw+d2d37qoqaKuqqu12ezSf/uW//Jd/9Ed/dDqd1nU9Ho9FBL952it6Bk8ZYozb7XY2m4nI9fX18fFxCOGnf/qn/+v/5sfn8/nV1VWe59Pp9Pr62r30gVdijJvNxjlXFMUnP/nJv/I//eTHPvYx0BPGqqpqMpk81RU9g/cFQP+JMYoINKKqqlT1N7/w/33mM5954403ptPpO++8IyLupQ+8sl6vi6KYz+evvvrq3/t7f+94MR+NRiJyc3Mzm826jOqZdvUMmqYRkTzP8U8VWS7XP/ADP/Drv/7rzjnvvVfVoiiqqnruuec+//nPP/fcGYlmsViAquq6vv97VVDrM/gjC3VdQ3fK8zyEEEJomub6enl0NPvH//gff+QjH1kulzFGH0IAiX32s5/Nc39zsyqKAkNAPReRPM9BodLR1vnMM/ijANZiq6oKxlyWZcfHR1dXN6NR/lM/9VN37twpy9I751ar1U/8xE984hOfEJHFYi4idV03TeOcU1V8ANNzCVpvegZ/RACKOKTWaDSCW8o5F4KenCxE5Nu//dt/7Md+zDnnFsen3/md3/mzP/vPQ1DvnXPyTHt6BrcFcpe6DkWRfepT/44XkR/+4R8WkSxzZVk9vbk9gz/Y0DRRRPI8E5E//+f/vPvWb/vEv/7X/zpJwFAU2TOO9QxuCyoCo857EZGmif5Tn/rUYjFXlRC0KDLQ3TN4BreCEBQkFYKKSJ77/NOf/rSIxHjfNfXMQfUMHgJANt6LqhOR1WrjP/7xj+MP3ktdh+yZJHwGtwcQj4g4JyHoeDz2r776Kv79DJ7BowDSYUTEe5fn3pVVUxRZjKKqWeZUxT8jsmdwS4Dy7r00Tcxzryp+VGROJPOSeXHyYKpCeIeOeNLpEwI7Pj4/xBv5E0ybEaoBqKpKkvuXn+kNhgNZRLbbLb7Bh6ZpbPjLfuZ7bUwshIB/tl7U+vxUwL56vV4/YDKqmb//fyfiRB2ffmBouSxLpDzwyc1mM51On+ji8aKmaRCZQlpYURS3eqlzDlMVM3kupwutHCHkQjZNg5QjhLxijKpqH2NwTETqus6yzHsP3zQmTPQyMIKR8ae+lzLQ24L3AO2cPF7XNA3Dfd3JIE6DLD/V2xCWiCDFVFXLsnxvEmlARvabqqqKong463W73Y7HY+ccFjL8MLffkiB2mnjEUCICtPBLSxD4hoN0KRI0NPDS9x4wf7uK4fl0CWv/adgLdV1PJhO8AHgJIWCgR1zGABRFgeXhvRBATAk6EGKMzjmES7Fnk8mkS7IEMI+qqsbjcQgBCF0ul0imzfPcOVdV1Wg0wpf8K77ECHmek+sURTEej5F4CbzjFev1ejab4ZAMvLRvUbdD5W0A+8ukUJxDcv2DQBPgJA3DarXi/3G2gOUnB5jhZrMBK+ZZv9UgOHZ7l9AHIoI8SSv47F9BQMfHx0AjPuBL++R2u8WHsiz5W+6cqiIL5ZCXtuAJIRxgyQMzvLm5GZgMpgrRiQ+3ICzsLuFJq+0AaCdYWwihLEswnocYCmvuW46FsiwlZbGx0qRpGujaNFzAqieTCaQqOXfTNEAxTgJ+oqpVVUFRw5POubqugfa6rvte2jfJR8ftALj7Dk/PvVbV9XrdN5kuYd1Ox6JOCsEEyfjAXz0KdJGYZRlE260GGY/H2+0W07Y6aR+4wbQzhyRJ74FHfIOJAcV4jPo4PkAyOhPhaImz4Ze24IlqIGp0JhDK8GHWjo51C46F5Hc13FsSS39yADOQB5c61m0HkUSjmHxVVQPrhVbHpWVZRvxAtCF/UpLk4gd8r0YCtrgOkuM4MTulgZfuhUfF7IMASl5d15jeALvSfRzrFlTvnMMp5z6JcRHRfBjW75gwiHmD/9lXELM82TgucALZV1MAkfdgNPwT/4fS0z3cLXZFZ5Km06lJv8YElsslTiQ4H8Sc9369Xnvvx+Mx6gbwPXZFkw6KDyAgZMm5ZEngjVYFDCEAgUAsJgbDM4RAx1gIAUsDKQNXmC0W673HsHhsAIgc4ITbV5YluDLGubVfqUV0hwDJ006Oxs4waeP4wpGIb66vr1vDwptQFAXJCJzS8gwOhQlMp9P5fC67zAy0i28WiwVe1DQNNPeyLKHZqOrl5aWaQ0mtaL1eUwfCn/AMqnZpRtjpaYeRY6vg5sAu8nTZfYWRiBmSQDEOPUlYPh4TkclkgkFGo5FVAVV1uVxiSnjYmggtwOSJWDslynq7QXvhkZT37ijEHZiHps2mBbQX+kgKOq92tBmuXNO+giagC2OTgHpgZDqdOudAZzzWsmus2Rm25lzXNbBDEQZC5JcmKHZfDSf2sZ2c/Gg0wqsp4/B/cvcsyyzvVNWqqmipUJHHWzBDbD+8EnYo7Rw5VDrooJkC2Gw2TdOs12u8lB6+p0xYWPZsNmuahmuLPaCqqOXHY1VVoUqWg69Wq+PjY4wJpoXvaUDZhzEH6DdAdFcQ43saOE3TbDYboIBOB4wJ5Nr5E1kkOzxZFAWxDxG5Wq1IeXgdeScZlWVgVuiT4PAW6n8tnqSJ+i2rBncfjUZwBxBLBM68b0d4znGALeqeMmFRGcLMhvVirBMzsIqtJRcujJyGTpQQAo5XjBEHkfJIEuMkqXnv4V10KS5kZwIUlGXZ4k9ANHbIMksC44OSOCXdbFB1SSikidFolGXZeDwGB0ULDBFZLBY0MPM8BxKwRjWeZ/zKWk6r1Yoqb8vphZ8Tt5QGfTsSQiCbvLy8nM1mZKJPXxQCTRAEasR2HwCDQJ8lLx6a8XhMdUR3CYuDQJJCW6c1YE85xRBPvKqWZRljpBTeC3VdW3/gxcUFV4QNoLLM4KmazTs9PcV+7/VogNYtu3ImhmjnQCUMA+oulXBw+O51VxO1O/VAbzAIAj+3SupTJizbJuTq6oqunT6gaQm+Mp/PrcZjo5BYJPcYctMKXFWFd4pnTlU3mw2U3+12e3Z2BqtNjIWY5/lisbCT4ba1LA/aIicnJ/Z5qjv0fPInyEqAvMPD+C00P9m1lugpxeDWgnPO4dVYWos4NpsNnuFC8D2QcO/ePRu6hro5AGoMF/v9+4iwiOXhcAExyI5IIUHc9RmCY2EjWzaB1Q+wnu12Cy5IdPAVNoAKpNPTYefAmdizTlc7fnh0dGQnw3dx763+RK8KFo5GPzTf+D2lHln1eDymGQGgcUPzjaeC/Jhck8RK46ZvO/I8B9IwJYuopy8KxWjH3T+1oOvebA3edUC3Im7YmD7jAACao89iL1gHWEsc4/9N0+CNfJhcp2ka7jR3hWq1PT98C70GHJxz4zztbDEydUEuDe9tIb8VsOpD9d7t4G+Hh70VYb3fO/pNp1MmQknaG2Q+7YXVaoUf4nkc+r7B67pmDwLQFnyYy+XSMgMROTo6qusajGGxWKgqPJzciRgjfZ54YDQaVVU1n8+ZRlHX9Xw+x+CgKpj3eZ5jntPpNIQATWA+n19eXooI3LDk8RC1t409PAU4hB77yNOO80Q5lv3rcJhdVa+ursh+KGv6ZtKS45BTqrrdbqlywQyEjIDCZI2ssixb7ISPUVm0Wo7uSmpJgrKr6athVGByNI+ur69byH+/caz3O2HNZjMmukC62a6CXaAzEPRn1fwuQHhZYcfBWzuqxjFB1yVgOp1a5xn4nyYzXpPXgC02xfhFMSymYbcQep71fo1GIzxQVVXXPHofEtbtshvsk7qb4kdphQcGYu/4bWtA+xkCxX4TTNZvS9ttAUNs3nvIIEjSvQ+3wpT8jIDgdrsFNcQYW+mU8G7A12VHK4qCZCopqcGODHEJcdZaOKcNkoJkh/AdjUY4XXgA+2dNSCy2u5wuqrvgnCOKuntqhx2gEH2UDNKnAszSRNMbq9MM/KppmtFohFyuvpxxSToWGCG2EKoPUqMoyEBhGAdK+mg0Qr4Qdw4fyrKEasVgIv86mUyqqnLO4a/4LQYB9cNAsxnM3nuQIAtYkFmqxon1voX3u/JeVZVNCIZratiXISJstXNzc9OSERZghOd5Ph6PKWKgJCG8g9Hgb2M/YLjRRQSfyVpwsrMsw2dNuZAYH+o5B4egHI/HWFdRFHTn6r60EfirbFj9/Q6HSNA+gWrHedLKO5UnGUwF0eRoGE6yAFAN0t3Qm51SyzGmu7p8C/ClVexoEsJQwMy5QDwDmg4hMGSpqS2ZlfvWiaXvex3rKXAsLnsymTyQpVP8MYFCRCBTbPqezSiHQEH+EDlZq+elmJ0Gz+DmwXFKNSjP89VqBW3jgUujDOV77969ix8iW4vDdgF6FXX2mCrDHvjSFthX0Ak8QGGq6r1HAMNy/UeEJ0VYfaKKJtJsNttut3Vdn56eDqB7AEII8/kcLAcJSSDBGCNbiC8WC6g70HmRSC4iqprnObwAIYSjoyNo6CICNYvx7xjjfD4/Pz+nkBqPx9PpFNn3yLIaQMLV1RWCg1StoPlRI8as8E8IWbAulzIcUe2zWCwgHJFaPYCW0Wh0dXVF8U0J27cjKB+aTCZMTnw8cAij6+N7dpzDRSG5lEuhYusWaolCy6i7I+OvreArRgPVtlYKxnZ1dWUxiPkg0OtMSY8VphwcKTSUaMPnmwlVfBKknOd5URSj0Qh8IqY0CkRCkRelHROM6UY2bYbI72KJTpkH1mzZ2JHdoPejH8v3QCt2hh16CMICzxOTXYgtpw5OZw/4Aew4uwqO73ZTo7AW68fqqv9ignoDQM4nJoXa/sqOyZC2fQt+BXJUE81s8fg+HUtMsLJvR7BxIFky+/cvYfXh2h5fm1lgf3s4x4IE1N3tJw+zzp6zszNmFMZOLTLfZdVqm7MAO67PQdq3WAIMQz6810HKyTODVEyC6OEOUvaVgMNFeuwMC3z1wLDDFPLeEVbfb21iEw2c1uwPJCymhopIURRQZZhoheiHfZ0lFCS5WxATCV4sFmB+NEVZjbM3pDOwZ7PZDI+t12ubdsyXiuHfHJOhG07g8JCOze9bLpdN0zwwPU5Vz8/PNXUxISH+QSIsVd1ut1zqarVqPXwgYVGsULyKyPHxsZqUBPsrLhgKlpoME57UvUKKCg0SQUF2LX2uj6pYGG2XYKsbJJXZiMjR0VErU5L/tMlY4HA6yFqYJ815DqS9M/UI59wy8veju6FvBpLsIBwOpL8N7E0foJFETEn0+BLsSoyjC3nS1oZHLXxVVbC/JNETp5Hn+Wg0YuMezg0S1jl3c3MDcm+F87rARC5Nom273eLqK5tS0TQNUiqQCiEiwA9s3hjjbDajUkViHXjvdDrFOccE1us1epbsBWvtouHKbfdiL9yCsFrJRgwwsfhOUqRlQDqoKhZpC+74Q7ArTdZ4yweDm6QkaR4w+NUwOaDGZrOApeV5jo1hnI6555wV/w/ZgdoQGomSAn+aHGmI+pF04GazzxPwQ78b6NRUoepSSTRy3rGvq9UKcR469KljYYbOOVvXT6cXn+EhUdXhkkDkQFMtg/sXmImmnwBTpQ+FQxidhYuLC3Jm2MxY29nZGazWQ1zee8H61sVwHT4AXt3qvjIej5FdTjcB1KmyLLsNOawItq/uc/dD89CUUtHKsWEedisSMJlMfMqSQLqpphTq1pJbvwopc1WTkEU2dl9qMl4EywBTHYhfDQBlbl3XL774ouxWlanq9fX1MHk8ko5lUztijC11B8CT9BDArQWbgTcVp82mrHDZEGqatASmFcBpCS8DZtvKArUo43JahEWigQTElPjqEILVh8QUMILj0oYA8yYnaznt8C7aldrxtMG7u7eYooVn7/0Dc9v7gEVNdiOYU3lIjcyjKu8sJoabezabcTZgJLSeHgK6QgSD2yJENSoUmwuoaYdCkSSm/UE0dbDwKUwmk2Hnme7WsVmMO1MSg2dAGaQ87VSz2WoOEhxygcjt4PhukR3+urf8i7akTbB+iFYatlItz/PpdGq7HJDW9/rzHg9h0Q+Jfy6XSxaPt+YKlfxWQIqkQw+Dn52dxVQ2DnHQKtlTk0JudxEDYlHWXe5NdlEfYYkITEsaBwgp+lSai9pGGw+2jRJ4sqHgt7paqDHE8D0NQ/IGZClaat5bsIoaQEyMVde3xTze0ioQohwHEoZL2x+VsLhJrAQUU2JQFEUfnR0ILqXnksnziBPj0XRVBFKwuyy9p1tLktyhB8u+q2Ul7dWx8CuY7vwrY+HcYGZQYfmtkdH4iZQHQ8+mrZLcwV+50vV6PVxibxk8cf5wNp21A8iuLH/FSRhIx31UUWgpt6oq+pFb8v4hGLJPXU1s4pEkycJtpoXvvbd7THeriMznc6u1AG5ubkTk+PiYhphdy17CIl9BDJjz9N6zZNn257CBBBx01PJzLd1+f1yjna1lhLbOh3/lS2E54a99HSUfCHnqx0QtzRI0K9dv28boFqnJMI/ZtDimdj/YFZ6qh+NY3FrX6R9stWP4wLBsuH/g+AH94Ych1fMEU6WIRkjIrcNC4m5LWZsP7b23P2QIiKYDjfDpdGoTtrAlTIluaY2aSg6xRv5fUlofCx55yDFJtADFcqhTS2pmhManj9gMF4NouvLZpdwKNQbTwCu0k5p8Cz+WRRP3Hq8nRWIS2u810eQHan2GvCdxiOlZBQWiSc02sOyQqrvga2hSp2gmXrYS0jEyMzAHEuHFkC+JCQ1nJRE0HoOyhWnbTHamRHMy+AALkVvFk4wlMys1mG6DZIey25oGz1vV/hCqIkLCbn95MXYJJ0bHG72AD2y1ZeEx9HnnpH1KyG/6G4J3uYUY36PbbX2O/yOfP0u9e+EFtW5Pn1LkBibvTa2HnQnXbjkW8aCqZIokMng78SX0wuVySQnLbpoYodtp2CIZnImHCpiZTCbwUqpxdT4WIEotklvb2trT8LB93m/BsVC7gs/4gBngBPM0DIcFKCzEBEyYCyq73nbYI4wNQy8GMdGDADRFk2XaBaSvkIe1Egf2ookqsz3ltFTohoYkKorCsiv8BGgBijjnqqomkwmoEOIbpwJsmOYI58bvHx0wK2dynTUZ0bZ/TmtPuZW3jfbcgrDY590lczSEwDpx+pzG4zH8wnthuVxKkizOOWAcO401I0hHuTMej1HcDF+DSw4qMdhhgbJFkAWY/dC6JG3zAIfzqcRqPp8D+1CNQ6otA3sDNqBmcXtoXiDgE03O3Xa7RcwESIM4pogHYrmvkP6YyWMBn3rEEclksbZJcWtPGeIc3tY90FLsh2Fvn3cOdUhDcE0ZCiB/JusBGPO3yjv4EPzsXTajyWBkBLoLtJjI+exLdbCCA2hpZQdwJhiZq+b8AXTEa3KIbDYb237IrhSVPDS+yrJ8OL9UH1gMqLF5W9vaQjKffAp93sld9YCG4OyPYCMkaP2IOdhgp02JAbCKBhIkS/3+uP17CYs7J6a/3oC7AepUK3eKgTyactik6XSK9fLJVuycWziQY4Of0O1Ox9tw9sStwPr/atNf3m7r3j09ZFsfibDU+PXha+Guu6QStZJr+6C15tZf7QkT4+Kih7p1pPDeaOI2LaBjRoz508JLi2MRRyQLe8Slp++D1fzwJ+T22KiITaOz83HOAXutYPzj5Vj43Let3T0leoc3tEtYtzgQms5Qk7ooIXFFkiEK426YbeiupINajYNis5fUZM5gz+B/wvd4EhINoXHYjH0vxfO2QJ761l6gAiSpFwNNSN4fge8ZidpsNuBzzD/BOJgVkl7YtM2ZrqSazChVhQcLNdOcyfCOHg5iOJBFi93W7p4SvbdTsOSWOpZ9Mj4og5Td0lrkbAOoVMChYFJYeJMazz2AHLTSoZvi2Eco9jPPopqgL/7qjKPBApvr8WEmRjvnKFVt4wZGclr90+zk+dlOqcWx6LwAZVvdwBZr2P7QXAUqrVtIcM5xry0rotUMRcVOSR/UevlRRWFrlAHCwh5YHLGs5ejoyModEpBt7M4O7JoiktbWHahP2ktYYjJDOAd8T/Gqpn+1dkQqdpdxPU2SEaikm4NDEWx8bb1et8Jt9hVMerGbikQSoNFuLUvcWrTuUtoSvmxlcXWD3/jQ2lzqAC3V6gnqWK1RBgirNWDr0AAQgLMnya6TP7dYYM3nbQnLkhcbYksn2YFareyG/yyfQHs0PM8ApSUO/Amti3lCeE7IJJbLZSvLiPyG47AyghFxvhQD0ti0CJQkBGiC3NzcMGSuu8FvxAm0kyTI2wwYLjyEJJ44Ydkcm/V6bQsJW2nBYu7qYGIJijZjjKvV6uzsDI8xzGJfeghh2f1zJrlZUjAbfk40W8NQfJ49mJmuKSJIT6XEn06ntHM5f4sx29y7MQ0mJRWvoniQ7UYkxYW0J6cAFGYzHO1hs0TJ5A5QuV0dubXtYo/ERiiLTLVQU8QxTBLvBccCwP/BlBJSEn9o24RaS4T/l1Qil2WZDb8fTlgAcB1SgA28IG5jJ2+n6nfv5+FKq6qyiVOowpBUWFzXNTamTo3jNfksaP213HK0EBkt5dKur6+poeIbG/y21oyIoAOAGibEX3UTDGEfQBWu03VRfK/1ER5CEu8FYXE2dC6L0Z1l129JWQMXNn5IQdNq0mJfeghhUbWyG8kORC75SpBdTicnlSpLNJLu4GB+KejDrov7YetjqSpZFCGQzJFtqTRysoPph8PEoVaxIScMHzI0ek30YXmn9WxLUglmsxkOQAhhu92SS1lOudlshosT3zvC8rsNHbuDhBAuLi74mdz46uqKyU/AOPHYbYR8OMdq5XWpyaMHdH3rjAw6k4usqqvVivKRoS2wIsyQpYtqTpfVsiFSW85PXkwnIovFwnsP/GCS5+fnMPGYiNbK6mR3+xAC4mZcOFwJrdVZsL5JVV2v13x+u92SHN8XohBbwrwONdfv8nxoUj7o0bbL9qnsyfbHXq/Xw80F+ggLTVq4eOvt5Ku71gb3xtqArb/S1RRMjU0webbYcn5vV9cyJ7Pdjtz4CWtY8CUVPqJ0rwNTjO2MBDLaAbxxne+y2Aim8wWhJVgHSOJhHKSSkhp0N6xBdNDDSVUJGbQQMUhVo2bDFBS3W6VIiDHit0VR3NzcQA2C9kB2iNFa7+1ClmVwS2LZ9ifYNuaQSIofMPVeTIJNTKFcK7yso9XSDTADVzsOgO3nGdNFhHbONt3KDsgsHRZjYiPoWWCQW4yfme9CUJmnnZVCfCbPc9bs0y9tEdh37eMA3OLRzWbD5GiiA7ibzWa16ai+Wq3olcnSjXuwDYmmwlxv5EzzIPsrJm+gOxTTMnEyUFIspp2aFQEWrHFAVoEAc54ufNPUghtkhywl0BwvlOf04BlnzypMgDZjTJcJwBUsiYzYaddyCwrT6XTK/Ai+iEEFaz1Iun4Rn8n1J5MJI61I+JRk1QJ7YKLZbn95SQXiMZWnDsQkbgEtbjYMsF2pD0ItIJrAt1kTd3x8zB1thVd1X1OQJrWvkF3fMd/Ov9LFSs2paZqB7Abpb86B0ta+UlIq+62SV2+K+OgXIBqtyGiVNtnVdbsaIUeUeXbslKymjUCWZSyovLm5sZFyi08RGY1GLIbDl60wA8SFxbAe1mKzC4+kY2Gd1jqwwYrtdsvMCpuFCNPP3q1oXe2WuKlsWbBRM0l9sCU1v+MgVLz2zrylVFlnIx9o+YHAfqy6Q8dVNGk/TNnrI2gGfFgmPpvNyLn3Ytj60zV1Y9NdS1N37VYkRhONwdziQTev9ZuoaZ9km2JiSod0p2nBoyrvNgOEJEWHjfYo4FjMfD7PU5uorL/xmu6ebxswgYvSnnKwDaYJQHh1gUPxRVTG0fhP0z4V5iZpuwQ7MViF1kVC/xNcndY95r1v+Qv4k1ZVNKnHIta66e3+IWfQClNNdyxYrk90tWIeLWzbhIsH3kG3Fx6JsGwMgXNq/dwG+Cwj2auiUpw15opo2NitHBVa/txpxl/ZtaGLMgt2qixC5JJZzmrfAoKGuKcHAUohnrRZAK012koHNU6s7Xbboga7UtrLcTdgRxdrCy20JDJT2INJZrsXF4COQfrdFpXSEzc8HB6Pu4HK0DvvvENbF80OWiEROpFPTk7wmWYIwyynp6e0ZhtzUbaanEbZbbdnKczehAu9fi+88847asSKBXIsS6A0U1C+wV+BBdJhy+J6610j0/LeHx0d2dxLaMdgtIvFgn9arVbgVSQd/Mk6YqxzAUYAzxsSuO0mYiaz2Qxnu5UEph21T3Z5823hsYnCkHpF0B2s+1qKiYnTtbixGPGvKYzfQiXA7144aMehOLBaahfYx8xKGY0ay6BRQ9RGtYkhahWqlWodVbeN1qqbEKqmVg11WSnQE7Uq8Smo1uv18v7HqKGpmqrGY1/5ylc+//M/92P/7Y+//PLLeF2oG41al6hg9s7d51gxNqpB9d0zSa5PB7Iad24rqcYql4hCRhNEx59AxzZ4T7TQ/yLGeXE4iyG8pw7SPqCmicNHdmV905Kyr1D0gu+hQMgux8JfWz37dV/PY3yPt5Rl+Xf/5t/RSrXWWnWtuo1VjNcarzQua9WV6rXqUrXRoLHWJmgAAWgMGqNG3aouVWuNqo1qoxpqDUFrjUGjhkbrMlZR9W//7Z/5lm/+cOEkE5mPJ3XZNLVG1RA1agixVN2qVnVdWuVMdlU962QG0FMqRvJa3mMTjWySY4t6grm4oHnQrQVPn7BcD0D2I9W65f7Wnq6NbCcM6WCzkxeLhWWidgL4p71iTlMqC5CoQXUTtLpPIFsNUZeqF9pc16pL1SvVa9VGVbXWANJRjRqDNqq1rhu9abSOqumvlYZw/xmta900GpoYLi8vNTb/2Wf+0/l4lIloVI1aBm1Ub1bXUSvV9Xp9rhosrRCoADCPBfapDVDadjdivNbozkLjCX9tiWB8ALdDweYD0TtAEk+TY9GtgpiU7QeEdBTkMlDfbE1PdtXkerf7OYDSxPIq215MVbXear3WsF2rXqjeaCx1G8ubuF7GqKXqRnULwooao8b7FFRH1Vp1q9uNrjeqG9VN1DJqE8v7DCyq6jbqutK6CaqqoalUw3/1l/5LJxLqpq5Do/r25VXUUDV4T7Xdrq2tY7s24J/Mi2qFlZB4gw+gJ6gfvMLTIr9rNNiGH6HT/HIvep8mYfl+kF0Nsdm9PFw7Tk6un1ERUN7e7ud4OKTO1bprdsUYIU3KstRYa32tzfWNhnPVa9WSUq++z5wwmMb7sk7vc7fQqJZabbTaJPqrVRutotYxaGi0aao6bNdV3aiuN2Xatvq/+M//ouq7wrOJkK+1aq163/lEPtSKUGnKl8K0GO8DSltd11rl8HTGdt0cRBfjPA9E7wBJPDWOlaeOeKQV/AQCvnsnJTiWNaxa6CMNtXTb1kWYraQoVdWm1PpS9WaleqW6BGFVtW5LLVWroPVWmxuNF6o3UTVq0LjUcKNN0KiqodFwX7m6j7lKNUAsQlw2qu9cLcHCyrqqQ6Ma6lBFDUEtukFe2kpCtBE66w9TVd5MxiQzMRePYRDbg06M0dNyzLa8hpZjddH7QJIgYT2p+wq1J7qC/guyG0+E+uVT3S1+yzi3c242mwGVqOok6sHAONTNzQ2CaPP5HCJgPp/TSlqv19RFmqbxzvlsIuIziVHESz2KjTgVaSSuRWrxG/GNxCA+c24l4kVKUSdaScjFxUxE0KMgVuKjiIrk0hzXUogX9ZLlcjSdi0jTSJEXQVTl/tlommqUF87h5GDvd2T99fU1Qjcicnl5eXp6aruMQJe/ubmhHx+BSCwWpY4hBEQ8M9N9WEy+LkMItbkbBmTEjMUueg8kgPf6IszJZIKJklevViu0OCeXluSLp12D27aBKfbTQXhEUjezLMsWi8VqtcJ+MIosIlmWfehDHwJVhdQMKNRRpFCR3Mexq0VWoqWEUuq1SBC3lbgRX4lXiZn4sUgu2oh60bFELxpFgmgUjZIFERGfiVvIqCrkVNxURWIUHAFV3VTNaFSsyvV0PBWJRe5Fooh4n4dwn5gQcsbFn8fHxzghIYTT01NcvAhswKxeLpfYZgTQmqZBsT+wByJAcgDZG9g/6Mmnvj3IGUGGQZZlIGLgvIvewzf6veZYdV33Xexem6Yu7B2CcC/8h6AtSclV6H5OBzeYcDerAvz5B3/wByXxyyzLrq6uTo5PJIhzkmkt8VLqt+Xe69ev/5vzr//+5vpt70rxm+hrFQnOB1dEycVFp97FooiSx5hpyLVxUje6dePR6OTu8UsfPX7tO+T5j8j4JSfzTDNxvq5DUWReChGZjOdVKHPRAqHP+6kEPsvzGO4n1eDiz7qumRGqqrbwBJRBrZyJD3C4i0jTNPgr/Kj4raqOx2P4w8SkLWny1CO3AlTVh96+xKQu3KKNUd3pJ8bn5/M5Mxj5V0wLayPjpQgnz18ul3fu3AENtSQ3g4CcQ57n6/XaemhCukEZLMquApwJ7/2FX/iF7/3e7+U33ntRkShSieRvSfn61S/+o2/8zq+67c3pvAjN1mkVs1IEwsU5KbIs10y22+2smGcq9XI7djopopO60VLG4+umeKcsstMPf/Djn1587Htl/rK4U4kjyQt1EkTKGAqfeZFQr0e5cy4v8nETnLhcVPPc1XUJpHFHJSWBrVar09NTMBibUAWEIxgwnU5Xq5VlS0BFVVUnJyd9Bb3wATF9HCk6cbfPFObT+tKCPsqd0Mipoie9aZoXX3zx3r17IoKGMKrKFJ+qqmzhAxgsVvvmm2++8MILaK4nIkdHR6Aq+GaoCfIwgWNBNMQYERcLqVmN7YqL3MjuzLMse+mll7LUAStZplJXMsprufrS1a/+/cvf+z9fzFchW8ebzdE4U41NUwYJhS8yl0stTVXrSI5Ho2Z9Eet4Z3rmYrW5fqcYu/FI1tfN8fjk5PSF8/rrX/7lf/TqzcXJn/p+mY4ky0UaJ7mIeJfaexaTWK1EYgh6585z5+dX4n3T1BCCktor+FR0fnV1dXJyAq+6T7dj1ukOC00tr7gLRVGUZYnO0MjWHygTt7KFB49fgsOxd8vh1HLrxmsxXYINXmq7iuHnp6enKCmBR8p7X5bl0dEReDXia0ABYLlc3r17t3WZRZaaUOJhZFpOJpP1eo2UNOfc8fEx71qigrKXY+V5jrshQY73fcqh9iKib1/9q58+/+1/Mt383tm0LjebUV7U27KYjH1W1FF9zHM/KmImIUatXAH9z438oqkr58rsZCKrm6oJms+kOLqq403pF3e++eRDf2r8b/85GX9AJBc/CpK/uy1Nc3Y02ZbBe6miSD6WELLMN3VJ2uqyB7R3g+mDpQEDIgIvVwuBwB60rmGaYITDeshsY0jEzgf6Y3U51u0aryEtOMYIxguqwtTX6zVY1OXlZUxt0Hh/BlwJYEjwi1IVRc9n+ABxMqB0gzmh8fV0OkWclfl6MUbopHW6sSPLMmqpLWiahpXQRJx3KrKSr/3GW6//30d6fjpaZc15FtaTPB6Ns4loFpsiRg1ab+t6XTfbxk8Xy1VVh2Z0vNDcxzxzo/zi3tfV62gyKjTWy3dm8fLVk+ao+dpXvvAL8tbroqXESiS8i2iVPM+rMowKF6PMZjMJQZwLKaWYAK8V9juEcHR0BKoCTmKMoCoo11g7/iTJa8o05ar/Dlv8Ca4fpI9zuyXxRerEh8PtmoLQzwa3U50uWgKpQcDjAayTLaCYdyUi6EjONH5J+w3sQFuCA0JTJ098D3uQzmgIfnTTa7Xo2AsIhDH7W1wt4eL8K/+v296byDKWqzzLZ/Pj1apxxbyptdyUonk+PfbTkzhZNNOzt5aueP5D4fju25vq69vySlQXk8WLd0of6lhKHmczNxltXPMNF74yKy4uvvxbIhvRSrSR5FRwTkQl99LUqiIh1AK/RWqt3qTeJ5wtQjTUq8bjMf1Vzjnkh0EHmk6n0D1YyrZYLJypIuwC/jSfz6G/U1aEEHClj4gsFgvKqAPhFoQF5gyKQcY0cxOY7o3PsCnAnCH+ELFhf/2YGg8VRQFyZGaptezw2GQyISeDYKUnpqoq9gzOsqwevA/cSha4hkW3F1/9nUmsCo0SJYbC5afBHdVb0Vjk2UR9tm7CVR2uNVuNjp//1k9N/qO/uPjEp6+Ks8VrH3PHd796frMOrlEf1WvMRLy4GHWrcZO76t43fk+kFqlEVKKKiETxKlpLiDKfjkSkamrRKF6jNqyYcM6hS2BVVVTA89TmFPO3+ha6S9L6qesaVwyJiC2pHQDc7wc7FPYQtOSQbnO1eUGHwC0IC+4T7DFkHPL5VZW6IdpBQWCzrf5ms4HFiynCQgEiyrLE7CmkQWp0FY5GIxaShxCQEg60tvLsbLO87sytT/l+ZEmDuLB++82RSK75eHp3U8+W28lo+lKtU18cZaNp41woCn9yUh1N74Vx9dwnpfi2N65P/N1vX/z7P3r33/0PR0cvlc1IdS5uEZrZdjOqmrEbnUl+sqzj8vpKtLrv7nLoUiwi4pwU3q03lYhoFD8ZiQYxjXTh5ET6IQ4zG0XR/gCSbcSa9bFQ3sFgDrxgB5dcXF9f8+ICjJ+llr6g9UNp5bZ+LFrCMEZw8SSy4RhRYc8Muiem0yn694Mt2TvW6cO0SneTemACyM9wRklAtvs5r63vs4cxJhSy+w6RGEQrp/VoNFrf1PPZ1LmmDJXLijybVXHT1HVxcvrcJ75HvuWPyzr6Ly1HH/zTIi++2bx0dPycuJf0zS9cr6tXj8Z+I1KrSp6NfXRxuy1DJuPJxMVSJIg48V6i+ERY6qSOqiLeSRCJVS0qWZ4Dt1RomGyI/p90NGD+cD6xvCCYHO77W5vnVVWtVis4ffr4Dc5znZo9o8e4df1gfNy0eDip3NpB2mrp4VKHZygBqGHCCtlnF6oVdH/+kK4RpuqG1H6NxBFSlwFIBLyIvjSmInFMfKAnWpIvkWndZGkxRp+JaJNP3LLcnEwmZRW9C6N8GcN1LWd5PhPXNE0us1ek+LC89oEPvHpH6ufEjZ//yKdOzkbixr/11avjaV5UbxdSiPNVrptQeed8Md7E0hc6rktpKhlPVUbOwx3jVERygbYSVES8hCgqGqKlKqZGgT1j2lg4FsjEGLt2SRVjUD+y1AtuoNyDOPep7o14g1bDNMBbOUgfQ4tLTcVJCPbZ1hRYJNVJMTVrcK7gJ3QWwGyElYdDBmF/34JNRsMwmlgZO/yYiIiL6qK4WlwTnYj4PGomTaw3KrXLmqvrt975xf/rK//856q3M/EvSpZLWL32TS8c3z2T4ujbvvvPvPyJT391M16XflM3MYs+984VhR9PfO42myIE0SiSBclURFyDMA7CiiKi4kXEqRe9v5d0nXvTfQ+og8UTQmBPnr2Q9bQR7MMB8JmZC38eCzyGgaxXnbokWCjOnJjIFKOhqI3GCJq88DSP6WgFpvhzb2pl9wL4pTdFoTqYbeEkjHSby6Z206DjUZNnWo+y6PxVXWwnLsbqS+vzySjOJc6kfuPyt3/hZPOGe/4FeeU73Ssfd3ef/9Cr33nvn/2N4ub3py56F5qYTbQ4Df6mKle3EB0C/t00De/xAhk5c+Us8dm9l8ACwlZsLh/NfT5dYL4JVAXY17cyAPfC42nKG1L/dIRoJpPJdDpdLpc+FbPHdMFGNIXzkiqhkVqEJ4vUjB/KI5gZK/Rj6rHeN5PJZII7m0GXwVynswfUi/g8hlyD0ygSnboi+FzLUC+repsXbjr2zx3P5OhYosg4vPPGb3z1l//pW//i737jX/0LiXl0L8s3fc/JN32bm89jrLxuY1hLU0qUwuW3Qi4YM6QhsQpdlggEJ8OFfrEH4JVo0vUFUAMG7GXunaSOAY9OVfK4CAsHAi6TV155BRbE0dERrD/MlbEaGIk4fM8999x0OrUJxHA9468wsJ1zGEpERqMRfFp9M+EEWg0peyDzMfOxcOq8hExK79biV+KaUVbkMgv1dLmU2fRE8lpkKZvzi69/ZVJt3c31W1/8LVlv/ehUNtnk7vOS+xA2uawmfhn1uhGt83Fwt/M/Y7GoaAKjWi6XMVWXIDa/3W6Pjo7QO2kv0JUF1R5+nwH3JhSyO3fu4KXwxB4+7T54DITFlePMXV9fg2MhXCUpvCCJf4Bj0bQBx/Kp7wWPbJ5uBFFz6SZ86IdwLHqAekG9RHHqg/cqPtOYSRDXRBdFMslGzjmXFXV2PHv1W0W9hLp6815WzOvpS/H4m45f/qhoJtFLkTc3V02oQpToCz92wddb3dbZbUJrqV0xAl/8kgkdtHJ4HUafjtX0XIfR917wKqCLXSpuM/H98Hh0LEkV3KADlBfTw1TvXgYJgOeTGZ44LlTM2VaFggzqJ1O2+4gGGMQ0rGmzf+oqXqRxvnG+aKJ3rvE++iKWmWizcRe6KKrR8/LqHxedSxVHr37zn/wP/mO53EqYyGufkHwiNxdSf+PmjS+6ah3yk6U0ebbJslpjmblSXDtKMwBwYkGpsu068tSkngYjzl4fBlQViK12L/Dpey8a0MWUmyW79+Y9NDweUYhdh0YF1gIpBjd9ke79ln1WIRUpcHJahcFctsbsl7queY1qH9AqZGCg91EVp0i38k7wWWqXyejYjc6y0UzHxzf+OZm/LJLLOJPf/Q3ZvCUv3pVXXpNi1qhvljdf+CefW7/ztbE242zaNKMyjKIbOcnyzLvbsCymo2GDbeoVODeWw+jWA61CW3E5oGhCk3MmK/rRqUpuRVh4H401OjYZq7F6OmjFMi2GisHVeZ6oENA21HTJAFVvujPEtFDbC95cHweuOUxYIj5KoZKpiLom+KbJYu18rbPGv3SxPTt+7btk8rx4lfrer//Lv/rlf/BX3vw7/6N88Z9IvJf5mN996ePf9T3j0Wgcgt9uZi7P3HHTzEdyJJV3LpN+cTwZ3/c8kZGTmGAhMuHRMifb4UeSdkuuRnegpLJ6qLnEKsDSGXihdX1JcmXbDItWK68Hwi0Iy1pzeCvue2UOv3XRQn2ezWaQcbD1QD3ee6S7sPALq2KhnJomR7aAhyELBha7oMmphnjZAzQt51Uyr5nTPDppMo1ZUBdG09HNtlmH5yv/wcXz3yp+JuNQnX9pni3nzT198ze//v/805vXv+AkSDGSD39kNh6N8jB120I3hWgmuWgRNe9D72Zbi8i2DFmWOe+RekVGi2wF8J4B5tGkVu+aKkdWq5Xtx/Tmm2+yhKRFFsAzAHIGHRLU1Jsw6gydDx3FDqeW22U30NcC/snoCqxiYoHXrOEkgRtDluOBo6MjRM5h7NBHxZOUpxad4HkXFxfIbHygJazJfzafzxFrG+JYzkfxWcyd+iaLTdZE14irljf3Xnzh5df+vf/kE9/3o89/9LvERYnnv/P6Ly+3m8lo+sI0C29/bfO1N2Szjsu1iPgiF9/4eDGJ7xR6nUsTXNHoSGU/TU8nhRM5XkxDCBojePB2u0U2MJLVptNptXujeAuyLIMGsl6v0XINdRPYhaqqzs7OLi4u6HfgD9frNdMJ8Y1PHVCgaeBLkHtIF95qiu0cCLdQ3mmYYLWr1QoBZsaSgRFb9bDZbKBLUfF0KYcYVwEyNU9TPx0omy3xilbvzF8dSA9iahsmgzzVXr+zw/8aL00Uic6LFk6LxWyWPX9HXn5ZslfEBymvZRw/9tFPuJPs/Ld/7Xr7zsmHv23x0T8po5EfBWmW1XY1aRqVKrrMSSnqnWTeDwmOLJPrm42Iz81pgUq6WCw2mw0T2PuA2MD/6WFnmUld18hm1nSdHVgU2iTfR4Bz4AhMToHij17OKHthgpONnj0QbkFYWZah9gOIgJgjm8FGonxb0gYjIIMEG6y5aRpmUCGiDMsZKwQ5unRvBzUwPA9k0T7YC6AqlIshpDpoPDfqa/WluFokujD1MpNQNFUVX//CdPoP5Y99lzz3MZm9IMFnz31CXvgTd/+tPychiJtL9oJIJdsvy2/+87i5rqIPo7lmeYyZaOmlyf3YyX7+2gRRlSKXGH3TNMhrUNXZbHZ9fQ0ESuJJfU5z0BNoKMa4Wq0Wi4XtLcPwA+qg+EOE3SBDYcvnqcOllTAiwrKXWxV+AW4hCkMIyMHIUjei9XoNquLia9NcFHKT1XAMePnUh66qKmQe4yjAKoSQjemyZJ5mnxpdPPBWbWoDcFL3ShMXUUUYfAi+yaIUUXwYuVjMJye+qX//V/7Zb/zTv/a7v/J/SFzLN96Qr78p1Vzc85LPJVPZfkOar8nVr7/+i/8g1+jcTPyxc1MvhWtENQYXEBnsQp5JiPf9IDCZcWCur69bGuHwYhnvDyFg42laMgINT7WmmCOsKNjjPrXcxQgtfRRsnqrOcK7bnjUe/ijY4OXlJXOIwV0h+CTxCUkZB6AkynjMm45Q1rK1fHesHJfUr/H8/JylbQ/kxtBn2e7sAx/4wNXVVf/TUUQq74P4iWqmVfCb4Cab62p6urjr12V5PhmPxfmv/vrPb5b1t/zANy9/91fdm780H6/WF5fvfO1LRfjG3fG6iIULi7xunI8uaKNSuVHp5sH1oreJdblaZpPjLPehiXnu67q+c+cOAg8oeZIUwts7Avg6nNJZln39618/OztDvA9Zayyhk8TybeUPTE4mb7LwldFJ3hzI1NyByXThFoQFZwHqziRlSVuLFIVZ7BYEonHOZeYyQfggqqoCU2lRFTQwilfoW6hmBlKWyyXKdfomiUPMdN6Li4thp1fwEmLWSC5SikqmUTROp0flahXym9OT2QsvFNK8Gc5ff+2F1yTeq978tesv/su3rn73bD6/48vlxRsymnh/GkIWpfKZZhK8F8ml8b70U3FTEZ9JcOJFRZw4kSaIdzKeH4nzZdWMR7mqFkWBql3kOUI4Dkye6EXGx9nZGdg8+T1zjSTdugiygHi1KTE2cZmRb/wT5IUcp1u5G25BWJQpmhpoc/v5DP3FYprCW5sZPgsx7l3QGUeWfd48hFfzPJ/P5zc3N9Zb0wImx0EhpWeV4+Ok1nU9LkRCnB2f1Rcj9eN1XM5UstoXfiTOucL7YpTp9Zd/9n922enzk+fH8VxWvzLZ/sbF6mtHmU5iLZvtSbYYZyOX+TJWdYzONT4L4qrMxyx/Llu8IroQ9U4bcVmom2w0FvGjTFzC/KjIRCWGOsvfTXRjscmASUv05qnXJq1smETEMMJr9lIZ2U3UbmkLXbb0EH3e3+sSeyR5glBOTk6urq6oDex93jmHQCFWC6Y4UHPCRgMkIEnnFcwSXxZFIZJLcXLn+W/50htfyHN59fROttnIRkTqpqkbV8W8zsN2Vi+b6usrd6++PPGXX7heXkxlO8mdq1ex2rjQxBg2zcV4Np1OXKUSY3CZC0GvluXpRz8sxULUiwbJMi9OxKuqihMnIWieuRgbKJiqaoUgutgPFEHQDIeLgVWfdHKSKOH9edgde0h4bHdZHwiwRMBIoP2cnp4OeKeAbhFZrVawHobF/Hw+R1Wjbc9M1ohB7vcI3ajUJ4sP/enTux9t5KiKsiqXjVxLtsmzzdhXMx+PMjnN43G+msm9UfWV9dd+a1Ze3Bk3UyldXI2KejzVbLw9OvZFvvXN0tWlxCzGhfjni8krL3/wo+noehHvPJUYkcSYM9RkpyMED1ye56huGFgpinjpzaImhGVKyptFN9sB5eEJwS0KVgn0DgzwxgEefnFx8eKLL8L7Be71wFx1G14YNn1pKEELpgiAOoIU+/uk2QSpG4lvL3/pb375t/73E/3KsVxPokoTnStCCNFXWS7OBdHg1DufN5I7PwqN1nWdixsVmXdBQ6WhqpraZZN8draJ03Uzmhy/NHnlOyef/oyMXpIokuWiXsU5n9eh8S73XqLGwmcigvYgeZY3MeDg4aTRd7MX6LFDSxWaQfAy8KxS6+0b57GAdgpWnxRhDTAhZPxYcab9SZ42PTWmgqcBQvSpcybTAZAcBxWN3pCqqkb5SBqRuJLtv7n81b9/74v/Ylx/fe62Z7NJXTaxCVAgMxdF60zQ2mBaB6nVu7woisI5jXFbV+ujSdEEFT8t4/x8O2mKFz70sT+d/8k/I6cfk+xYoojPkAftvY8qzomqhNjMRpMQg09uCZ9ihXAEwCPQhxmLFlAPgg3swpClerjRaASfYt+OPDq8d4Q1fETAPMqyhIk38DDVbfCeA0ty2VRj76Kg11dVM3K5Vms3vpHqjetf+YfnX/7l7TuvL8bOa3TqvRZOfSYq2rhYSgx5PqqiROclL4JzQaKXKvOqzVYlb+KklEWx+GPPf/BPTD/yp+Tsg1KciOaS5eK8qlMHo1CiiAbNMpc5l+c+NjGKeOdd5plNdKDriHEFG2a2n+kLfeBQjwLvHWH1nTO8GyIJ9qBPNah7n4daikNMIThczMS3IOsQdYt4V1mWFKO1RnW+qtZzH5xfS/O23Pvixe/98sU3fvfq8p1MfCZTF0eZZE4lk0qlyTJVJ424qom1BvU6ygU9F8aT+fjo+ePnPnz22rfLBz4h/kRkLFku3gtbqzmnKupktS4Xs/HN8ubVl15erpZeZDIbNbWUdQUORCGYm2ZrXUxKqo0LIZycnFxfX+PznTt3zs/PWZLpUw+Zvs16dHhfcCz8sOtl6IOYms9IEhOxv5+O7NZI8UsSJZlZELmOm5Efj8XnWklYiV6Jv5Z4LT6KeokziYU0TpwTH8Q1EiopDIrgu69rKQpRJ24i7kjkWORIZC5O7v8n0sTgXeacVEHyTETEqXgn3jnvReL9uh3WYIkR/QMqPBwK1i8d0i1f8/kcrR/kD5kolJ5lS8rFhgMQmjvTjxioltT7EHOl6i27jT1uBX/rb/2tH/zBH4zp4jjJXSlBxGeSj0VcFNFS9FKyUiSK5hJnIiPRTFwQmw6qUSSKigjSF5w4Ly4TV4gUIuMouTN5Dar3k7K2dSwKryq5E1FxibBAOZrCBntXitA+w3xkzPinDXWICPw4susjtImpmhohIToHJ76ma2Bu5QhNa2wT1mNrbrsXXOfKk+yWfd7H4zE726KyYHjZe5O0MIEPfvCD9tLsoE2p1U1c16oxaqxVt6qh0upS41JjxRsDVFV1HXXZaB3RWTlutVlrs9Z6q6EKTVXrux28N6pVxP0Aen5xFaKir22juqljo3qzXKvq9fX14mgGpjafTQZW6vdd7pL39HnHN4w65+kKHTuUmp62qM4g9uBiPJASuiQRHnvX5L2w95ImJskc0uddUuxITb/o26oL7ELzIz/yI6p6fn6eeGEIdVOuVRtt1miAHDTW9+mp0dgoKKbUq41erVQ3qfM7LhHQSrXRJmqpet3oZdCNaq2qWqlWeDCqbrbVZltF1SZo3US7Fuv13rvSrOc6KkK+2+ed2aQ8VOyA53ouacpNuxF9KtfK3ZawmJIg6Vo5nhhCM9jnndUZmupPhp3Ifh+QvLIs+/Ef//H7q2hC3FbapGsCStWg6+srjelqk+Z+y/dSdavvrPRiqbpSLUEvoKpatdE64Jn7Dd+DVrG+rjbnqmG52mzLGpitw7vXDsYYmdh+yEq7F+j19XnPTAm4T5nyLaXFYjuktq4Y+YG3mwyTxBMnrL6LMFl3q4f1eScW+OTASwfAp1IiEfkLf+EvLJdLjYkyatUyaNQYErFE3mIC3lTX+k6p72y1LsmxAm8B0M06goVF1bouw/3LJraqbLofqm1Z16WGqBpiqLmj3f1urXTUc+UnoNvnnX/K0+2Q2Ius5yJMvqh75t+PhCU9V/eywT8vINFkNvNhfNmYuzbPz8/xAbrnANMamDYeAGa/4zu+43/9Xz4L4gibOjahLDdRa9Vqvbm6T1CB91PUqsuoy6jbqAHSLcYk5/BkDBoqbTYaa421algvV7EJquFv/PW/+k2vvTIqMicyKrK62kJxI+uyk+yu1PVcUqyq19fXRKwtu+i7p5gPAxWZudMQObqIXj8E03rvCIucGUSg5j4gex+dptJnSc3cJHUZaV1Yst1uMcID87G6UKXrHjPTSHM8Lr7lmz/4Yz/+l37uX37+9a9+pVRda3O5uWy0Ul2rrlWrd/UtUFjcqq5Va+hXZeJSqpU2Sy0vNaw01rHR11+/9/M//0v//X/3P3z8o9+cieC/cSaZiIZK4/0qePw/3md1vStlFxBeaXZzc0NNH1/yMXqGg7lLAs+QyCy2KTfZG/JAMthLEu+RjsV5Y2sp7KrObbbc7yz1RNR9Z5rV1X0Q9wFeTT73bmqRQ3RYxEupWqrWGlbVTdS16vI+bYV0e0nYIaz0vEYNmcjUy1RkJJKJeDcStxCZi3jvJBMZFS4TwWdramJ1UbWqQ99KKQd1914gAr6kNKREo6SDlCDOrXvZ+nckebwOJIO9JEHCuoXTDMwZfZtk19Drgs2LIl7wjW29x0FQE+JM82OEwCSVGAA1HEeSZ4HFlsQRsm+JcZdaLcKDhYSw+8qsilN4kCTTmGmUqNNi5qRQGYkUVdmIOPFS1UGcJE+V9yL4lIk48VFkG6USqUWiSNRGdCNSOqdRJYpUtao4510USbQs765CpMjf9RTQq4mgcjQXk8TUGsTuCFbE+A8PfJY6G9iWZjE16QMGkNNnNRZbKEtgEegDieRdaBHdMNibqOu6fvHFFwdGnkwmmPRoNMLNuY25dCqEwBtEJWmOeWoB1aTbVnndGU/bzpaYejKe1BgjxURMuZRqtH5aqSxcsXiAFO4e3L28EDCABPR7FqMXgsS7YCUXjRjQBG+L0NQdhFOivoXBIR9OTk5CCEBCY656RI2C7qqbsuvy0F1tjHK5tX1d5OhDi0K7x2VZrtdre4tpFzabTTTXBequBMQsQwhXV1dd5keWDu4V0i2gCEhTloEyupd/9Gn3eZ6jd5SkDiXWBPPpamdKW1rp2iOGhoGlCi7dAIrl9D1sp4rmH5pu4Caq6Vi2Sip+a917eD7u3gDfB2J61/JLq8JvNpth59aj6lgt/vFAALHz9GjHa4XpQgjaPu8kLywV+n7TNChzbRneONbWy4ewIBFNe5uORMYfornJnRIB47BPNT26B666BVYpdM4N7FCrjlR3fZUgKbKNkC4QBN1YNz0ijDi93FYeDB5p/NAWXeIyCzslvMJGLPbCIxGWPd/oIT6Ao73MrHV7oCZvij2pVOBc6t/Hn1NAWBiPx7b+JNu9QAFNACRdYmsrAtRsGxq72cgJnd14OAxCHxLAbECdmKckWdMFu8G8hJILt+JPjdcGDnTc/WHPBrkUtgknHKEOuxH4XlKfd0m6BKShdQlhp/pW+kiEhXGtmjUMkOiYHKdFn4p1OkgnBMHP8EdbMrVGNYWgrTYhv9nrmMAzvO2YZmP3SdDBdDotzIXnDwF2zLt37w4gEM+QmjUREPg9Nw8Pgzh4RFvLV7NTLccNJWzrvc45tMGuzW3tNOSHMfCoopDnAAu+urrqe9KeY7b3IPtt8WdJeUWyLw5o31inWzDJeFryjh5/hmz5Txqq9D4DgGL4qS0tWke2PqyOtd1uWeXbshK6YA+JGK6jZoMteqmMI8nbBqHxGPFMWQZyQVOWsiyJ/9lshsWSHBkX4akeUKkflbDU0DvH6rNxrMvKIgUdnmz0Kkutc2Q3WwZAt54N+JBiOO2Wn1BMtLs1ZzzZUkr4E+u8EKPVDvTn6EMCiSCm1qC4mbFvHKqJJH2YkDhUNE3EBPWgk8Tkq+NLMaA9GJgGTcvWtlbpcl4mSrSOwbB/q0tYt07+4vvwIaZeyC1ghhocS3QHS+rpG1M7QyZJYncZmg2mHMCiCancmkp1oQ10Z5inFtNIKowxtpJMiH2gmxugiYMCuvPpQwsudyFpulTRAFSganc+nw93JgKV86V2QE1XVyBiw85YJEcsMKSLJDhnn26VtgpG69WsFUB302iasmDCuk9bGIIW0Q0ANb4Wkxg4rDbexzPR3aEWMwDhx+SCIgMj37b+YkzARsGcc900iu4ZHcAJ52O3YYDTgK+0lmlRdMh7rdOYHMsOJbsR1QE2CRIHZSCcPxD+a1lgXO9e9PbBI3EstLzCZ3ygHtMFliIxDZJsLIQwMpetS0omlkQTmhwQMUZKvcbcG0DfOlHgUvdzZEKSCYXhdtw9gDNKWTlKN2/3PW9raFl7bRtTHdIOFFyKoRt8SexBMpAu2UO/C3LLPu+YMPmoS/1I96L3EOzdhxbRDQBIG7TP2B9UvL0WOGwZalc8NAzySErBI8XYIDQftgeC4tXOHw/zmitcYUXhC7gVxwJXYMkrvhwoZgRbghZCJh1jbCXu0bbfC9x76oi6q5sSP7CF+3wfjPxwKHQ27NtW7gvmL7vJIy309kGXYz1MSMfezpWnVuzdc7N3g+kawQxsZZJLKR92O6lq8Bk1PoKQgg9ACja4RdD2dRYGCEuMuc5Cl+GH8dJWaaj1xJL4BkQqniQRSBJkkuoEJQVhBzgW1QA8z1t3BwBv505Rsu9F7154JMJq2QXDyixte/wTBgt3l91E8dJumwoAcSq7LUm4hdYFgDExSa7TznYvNvcCuyBpcs0zyWQvAON8hdVRxCSi2Ky6vS+lAQuw+X3WyXJgIwZ28hjOWUCvB45p3Y1d9PbBo3IsaqZ4DfNZ93Ist0+JtqKNgCU5oynbEci9KCh5pkNgiua7wRndNRpoMbTWMrwrrYet8O17mNa+GKpCTyV6XkJqKtE3TjC5tXYcG1FwKYQwoGMNL6eLCp5h+30fervwSMo7Z8DcJhSa9s0Vd7v51InQ3gBACxbopsiwQV8sskkN3/krlLDymVb3c0k3Y0PFkV2F7EBAThhZckj3dA78BC1D6fugZ+Twi7iYxyIiMPhJKN603oOvYcBbm92yz7uaOKnNmelD74Fw6zuhg7noXPbJr9aM6QiBMymm5mDcLVzTqMn2IQr4gc2SmctG2iU20chUzF2YMV002iIITULc6m2t8DMGobPNe89ui2L0P1oe6Hkppo0nj5ykW82w3wPoiinvSpPyqimbksOKyHq95mKlv887/Yj8p901S2dYMvPh8EF2D2SrufxB0OJmA2ClSdM0jCX1PW8DDvYVVjYtl0tWgA28FAQHF/wDrxCCLwNUaCvmLJrI88nD4deAn52aMnRkSTTtU9tq/Ja+71apCCffygNr2TFdaFkqaB8syWvD1JIu5qFC4Qp7fLDcBd4Q+6IWxmazmb3i74FpNl14JB2rZTzrIFWxjAn/RKyKOruasPQDo9o04/FPGWSTFqG2gmUymRRFATqzap9VjAiM4VhD1UZ+OLcW/7ZZCZj29fU10vRYFdi3zLIs8SLssa33stQMPGDvgU8gkKYcA184Ht3aGzZRtkqtRcsh2nYLHomwrNoOTgOXSZ//V1OYs2tQADs0Xy8vL/vG4em5uLiweZUDqivuzbbtmXmDgSWdFq6Pj4+th92aIDYajRiUPSEhBGRAWLKzlrkld4jXPhAjZ+lDxv9xVbPNZtt7IGkas0aX5AJ+by1TIo0cGi3ahslgLzyqVRh3M0ItDXWftJFj3XUHsEDlQK5ri6KGVUgGBG11BumDLSdFpKoqS/EcgbUrlKfcBihSUJ9b5Wv4CX300LWtW4v5XgPLlBSfYI0T0rslOfBs1Th+wlRKEgS0FDG3ZS8WCzvbpmko+Gw2h+WLt4VHJSw1ftiWsGsBhbr1HJLa1By4uq4HPG9UKbBVqkozcy+0LG0rNGmK92lC6CUMErF+9tPTU5tPIanoSFUvLy9DCLaNgnRSCFtpYX0rvby8JD21gFW+pA+Mj4al9nX8YGdLhbIsS96QQ8nectH1TW8YHomwUPBvv+nbXbuj0+mUcsSni5xk18s37PFrzUF6PGfWiwPiG4/H5+fn1uYgdepu8NVWlbW2BDIFCUwE6i5oM4FYCo8N09Rw9pzxag4cCXhnrCcT37fqeHmbUnelmjLAGGqczWbQ8FruCU4VLlnra6jr+vBcTjugPiLH0t0EMRa6tGBvRoDN82yxlgFC0XSzJl493BGk5fFXo+1GU7GjyUNGmmjN05l2GlYhQ3vcVqkn/sSMDDUUHFILZDzJ+3n7VmpfZPsMiMn7wxKwUssmg6luaglxNbKF1iWPnN2OA2mgBY+HsDhK33Y+BLTyQiUdcfQAVnPIxGgPltXZYgoOyKwbWwTb9cLHTnckRpmYCc76T/ap58MchyNbVZI63178uJQ9JsYiYwjVtvew07bIb5UEt/4qyafVt5u4BtCuhXGLVgrrwCBdwnoMXd6KooDrj6cE4edbQUg92fh/XKxQVRW9c9x7uAHRyxXfsJCfuhHzLTkmmlTDAzncnhqlV7LrsEUAAI3mxUgoNADHZ5rJuOeN83SpjBYtElzKy+P/QyrTxXtxm5UMptd1V4qQw2H4fhfG43ErHwb+4fV6TR0GZ8k9IQdplzzt5LjIR7kDvSVAnXOLxQIqJ5UPGtJ8km8Erm0zEu40jx2q8HTX39vlWGg6xaNs1Q6mLmVZhiOkqjc3N5R9akK2UArzPJ/P5zaTU4zTlS+NKU0PrML+aS/Haq1079bIgzjW1dUVNEXeNM4/gQvymwFPxJMShZIyAvYKmtsCEUoxZBXtVlYqHTDWmLdJY/j/+fk5cceonF2R23XNy66CyGi6JLlPamaSOOODVo1T1bquQSh4I8VrK+KrqQxYkwwaJqzuShnDuBVhaad3Bt+LEKcesK1PhLDyPMdO2ErIPRlog8DBkSlK9d97b5VWPlnXNU4S6Q+yeLvdcnqaTluMsaqqlu3ZWlGXY3URDcYjHWbDUjOehNVq1Sq3srsoKXHDOmt4YGgE2P3uEtbelfKvhxNWMFd3c0VFUTCKwFndKrvhsXEsl2p8Dx+nC1Y9txRgHV2t8dlerFUhTv+ktX2wT5CYdpwWYQHRVqXt+sNk13SgwQvfOkdm1ZomUWIVLN31Ntv5WDfmXsLqrpQxt4fgWHu9LSLCwMlw2vsTUd5dCqTQj/cQtAVncZ7ny+WSl7iib0eMEfF8qJBoJYIH0AwdCq+m7AasLU93X1FEosRlMpmsVivkDvStCC9CC2vQIrxB8IJCr8pMl2JKNwQGoAtrcrqCB6NER1PZcQgBDnEgbb1eYxXb7RY5Kpm5i28v7F3pQxjmSGdgJ2aYF5gVTiCz7m437t5DMAwtjuVS2ok+VGC8O7JdhhWFFH9gjcGkSZF54EnwiWDqY0OnbUbrvX2ikAGWljHYytZvzaFlnFv/JJEmnYgvxRnTzy0e9nKs1kr5V7uWw0VhV9Bb98cDN+6JiEKrirb+1IIu7bcGbz1gMaimlnwYeDcT0Wd/aEXt3j0OppVP14psAT3+0mkECmg5vWwaLYflP23OO4eiGmf9ohiWZrJNZaYR2nr73sXaqbaSHR6asJ7gbQWPEUIIQOhqtTo7O4NPqA9QKV+WJXpTkdBPTk6qdIMt/EbUTyGVgPT1es2sNxG5ubmxKN4LcNhClvEeF8ycSjrCLzh+WbrFdLVa4Um06xCTH7terzFhEfHe80INRGCYUuucw3tPTk5ijKjmvXPnDm7axuAYuW+xIpJlGakzxojoYYyROsl4PB5mFnugRXSHwHvJsUajEcPY0ZS/DY/vUl+QVvkU9/vk5ITP79Wj8dka8wPAofLdluvOOZwHazTwRVAWrZSkjWJd9tlgn/e9nfStpmV7qOxdrJ2/9RECHlp5f78TluwGGYgF3wP8K33xLfShIoUMCR9alr+aUBox1VdBGULoa7kOaEnG1lv42TYYoq5J6PZ550plt5M+v28VofQtFiYCuizRafI+cjc8IcKazWYsZmTazEDgwvoI8nRjL0Zu+bHsZa0tXyXbbPC3w+lvGKTbcp1KT9cxuxfb7EIL8gKv6uvz3tdJv5VWxMLgvsWqaov0bbOM8BQdpN3pPgnlnX8dLsltxU05CAIDtu+SnUk3uqIp/oPDbem1C9rfch1KHuxZ689kEphdLCKbYBWUg9TTuSje8Li3k76qIioqqbnX3sZPdrHguFRJaSe9L0I6T4iwcOc2kxTsrvQBUQz1ExeMS7IQkZ4bUmzYuiu5Ac65m5sbjrNcLoft0L6W6xjZtslkP18KO1JGN0WRGs/ePu99nfSZwG3RiEzUvYtlbArfk3pseHS4nZ/+QSQsSflYXKGaVk9d0OS2bpUdF6ZPuq0ZtPKxlcFCjzamNCB/Ofl6t+W6TVWtzf0utg0fwDoOmK1q6aDo9Hlv/ZbhQi6cViHX2LdY66JTI/geJW3mKRAW0zyoitpXD4tC3VV4uXJ8ybwAghiRxNsZ8H9WoHtTCUNc2ykhgUc6CWeUKfRS2pd2Y526awTobgmyGFczjQBMj84nu1LMgazROt5YUZyb7qxUvOhv86Z3gc1TPZwSuiTxxAmrz8lE9m5r51uDH0hYTLvDVlFMQG4i6ZTGTuvEY2OI2RbFIDXq4uKC4iDfbSTJBs98GOnneC+iIsh3gG6nqqvVqpXfrKbOwlIt7na0iBWRs7MzrIgrtVEErM5mRtjlYBqy68e3XAq6Gkzpt95660Ay2EsST5lj4ZSMx2MsuBVjPpCwVqsVGY+1wEEo8CK2iIb+LQ5LAQo7jue7FT/hCFaaoFaRn61wsR9CJ2UZJNjyuZPf2NsPmtRgsmWUkWOR1qG9Ud0uzN0I5Gpkz/AdUFW9vr623oSH6Lb6viCsVskbLBH720MIi3pAK6xhQ3hQ211qOgD/QlEUJCzuZat0eDabQYeFyhJjtHVjsuvwbK3Le2/Lr2ezGcQf3gWztOVxaGVTqSEpTdaGfTKa3Ics3baqu92OZTf4Y+eP7Na+nX24aO/TF4UtIwhyysqIwzkWIq8tE1KMgLODWFeQiJydna1WK7IrTQnmRVF02zSuVitKK2+K/iSF8PY6I3hXYKslmO0TRKOEfg01VFWWJdvUwC4Dm2EDN3axz9L9HWR+nIb1bxFXmprmMcOWLeD1DyjHsvaOGEPa/vYQwuLBktTjABtp69PJxgpzEXCrtAawXC5b0Qw1YktNPLh1yQUBXR7wXqazkjVG01WVk6c7lN9ja1vuIrIxGwlGtBSvtnX9tIhtscl0OrXNyefzeavAq2VeDO19Dzx9wrI2CPfS+khuZRVeX1930/GsqmTNaRIZeZKF1iQtrlttP1qKCxuHAHglk0spD3aoVl9GSEaI9Wga02nHFcw2hSFdK2Q7/IqR7BjEZrR2wS6callIN9M8MDbahfeOsPqAlnZfJsaBhGVte7IiSAQbf7DTc53L3FsUCaBtbxUavjruRvFalxLg/yTrrui3un9mGm4zG5Eb0zSNZaJsgSyJIzJAbqdEhV17etzpbji5G6x8XDrW40mbQd86iHbb7rwLNEy61c8hta2y5AI0IVAaUm14CAH+ITEsBIEtSd3SIRE4uEvNS/HPGKM9zfaQcJOQQQ/iiKlRFrxuJEReKYjiY/yfmaVqLojHn+yLMFtuTJZuAOWqkUqKhzEmx4+pEXKeetZZX1ersKy1TCTtxN02wWwFQDTa88MrI/dt/n54t8OzPqhpHQFPaqflK3iSTzcrHT4JSRuPkVvDtobabDZW/JFeLTpAeTy+ki6SBIkAswPr5UHEA6DUkFryxRjZc5tz2DsOZ4W3W7HV997WzwfQCNbCeA7cZlg4Aww2WdySILYJn8uy5CDOOYtecCBqDswV2ztz7iBGfgwcC1uIcCk+46DfCiABMSee8jzPJ5MJDqikU2vvlYid7udw8JCkSF74p7XL4FTcC840eJGUFf7AbsddILcgwxugFQg7Hg8cg4FeD4yBEuAbY+MG5sI753gSiBbi0LbvJ3rxw2hK9auqGm5u0ILHQFgxZZjgUN7c3EAy3gp8ynWEFGOG5Ha75SW2WeqQ2aTrg0mIIYSjoyOctuVy6dOVwdQwXFKwKEEG0lA1hcacUcAHMNA3jqScFlVFAYUVoy3AscGLwCfiYGLjer2G9MQxzlO3SGdkYp5uYwjmrl5Jos0lGY0F8uwR/+S42+22WzD9AGjpX4dAV3lnnwVJbsPbciyMY61Fl8qFW03GnWnG7Dvdz7u9/KNx7WSpAaQkTbkP7M2GYtRqfGgRR98gatqD25z9vWAdBNT/Bm4toCsYa2cIEuvl5J2JZIuJNFtnlW3fL50MfTauOoQkHrNVaIvipZMBcgh0zzG/UWPIkM/3dT/Xjr+HGG9lzA03PrW0XhSFDap0CWtgHPsBMxlur8BjdggOOQ3XuQMW35ONtR5mJmNd17ZxEmW3FQgc+VYXCDw2HUtMKOohdCw11lBLA4CsFBEU1POASqoWxJOIG9bppjFJuhHYm3OOPcfw2wEdy2pCEPG26KULA+jGA9aoDD0XLzDHBv+EZBxQa+iQIwzoWCiOIIZbWmydbknxJqXbORdTX27dTTI7CFpEdwi0OJYzlpc8FLsCcOdIoK6jcdNgll0mR+mJue1tHWbDw0XnVsS9BMENUCM7DudYuhvpU9NsYi+wt6rsXpc6AC7ZGXb7anOflH2dFQJcUUw3A7TK0EFhTEobvlh+jyikG/CQCJGNRegtHQoPDa15dytJWg/vBZRDcRsGnuTS+HCWZWz12dJguiEpC1bD6/psHx1aV35G47u3D7RchigRI0pb24pn/C0vwtRdx3WM0XXPXx/UdV2k25Hx4pZL6UkAJm2PGrtJHw706IAmHqjoAELqWeWSN4ukCbGrna5lA6twzq3Xa9jLA06EWwGu0YOUt1cs4bovZqK2PFWtQey2ZlnGPW3SrZz8Zni7Wwavp0lJFPT9El4+GGLOOVSE1v23+D0WoPqFNg3O5GjfahBJRCnGidr3vPW10laCzisiTIFX1el0Sj/7XtDkCQOv3W63j4uqcB2GpgD5crnEi5Ari3tAcCzJsaitbjYb8iq7rXZP8SUPoQ5WlPDE8i1OU49rZzynw7/nCQAJx/6Q86MDzzfYbJ7nkN19Wu3A5MmBoPQM10cgHRlo6XI4lCPHdL/t8PzhlFqtVkhDuLi4sOWyDw1YKaqug7n7CdyLr8PkLbvtMh67rdxT8GPmCEE77OP0YFeQDJiS6wr+PoURc7XTWq1W0+n0QEn6cAA1hWR0oBRrgZq+yJoCc4e8mqoGPIT2UOED/OMDPk9wDp8unLqV83oYSLKtKXHJICbv/fX19fHxsf3rcrlk/k9rW1t7CkF5c3Mz4FGTRFjYHfzk3f41LV9lF5j3QxY1bIQ/LsBmQBQyo+1WIzjnJpMJfMrOOe/9xcXF8E8uLi5AVdC7ocrEGEFMmnoqwbrsG4QOJIST8fDt/Nf9QDKlTUfXDHHlU1EGyyvoagH7aZqmta3cU8QAmLUxrPNotzDky1/+8muvvUa1biDmEEJYr9egXAhgMMzHeAq7AM20qiqoVjiFjbkfuvv8wGghhJubGzS7GmB+/NPl5eVisWjlQfD4obhv+GhBYffpLi5I9sdiG4LQV6sVW0J01ZjtdrvdbrFeAjiKGMWI20ozllIPGWCwxAcwZs0CPOZ+7dd+7ZOf/CR/Q/uiD+CVBhN+OMH0cICpL5fLh1DeEVFB3zNM3ubp9r0OEhM/oYDQdFce+AE3aS/gAOAZNZktD/ROHQg06EJqPU+N0E7MRmOV2QedqJRLSSJQH+0DVqb3TYa4heri/tpf/99+6Id+yHsJQbPMicjjWfQz+KME4MBV1YxGuYjUdfC/+Iu/qPf9ra5pnqB99wz+EANk+2iUbzalqhRF5j/3uc8lFn27FMFn8AwIzkmMEqNMJuO6bkTE37t372d+5mdEBIT2jGk9g4eAponeQ1GT0Sj/6Z/+7P8PcsAGGzBRvF4AAAAASUVORK5CYII="
                    def _show_donate_popup(close_fn=close_fn):
                        close_fn()
                        try:
                            if hasattr(self, "_donate_win") and self._donate_win and self._donate_win.winfo_exists():
                                self._donate_win.lift(); return
                        except Exception: pass
                        dw = tk.Toplevel(self)
                        self._donate_win = dw
                        dw.title("💛 Ủng hộ GromGPT")
                        dw.resizable(False, False)
                        dw.grab_set()
                        dw.update_idletasks()
                        W, H = 340, 430
                        sx = self.winfo_rootx() + (self.winfo_width() - W) // 2
                        sy = self.winfo_rooty() + (self.winfo_height() - H) // 2
                        dw.geometry(f"{W}x{H}+{sx}+{sy}")
                        dw.configure(bg=UITheme.BG)
                        pf = CTkFrame(dw, fg_color=UITheme.BG, corner_radius=0)
                        pf.pack(fill="both", expand=True, padx=20, pady=16)
                        CTkLabel(pf, text="💛  Ủng hộ tác giả", font=ctk.CTkFont("Segoe UI", 15, "bold"), text_color=UITheme.TEXT).pack(pady=(0, 4))
                        CTkLabel(pf, text="Nếu bạn thấy GromGPT hữu ích,\nhãy ủng hộ tác giả qua Bitcoin:", font=ctk.CTkFont("Segoe UI", 11), text_color=UITheme.MUTED, justify="center").pack(pady=(0, 8))
                        try:
                            import base64 as _b64m; from io import BytesIO as _BIO
                            from PIL import Image as _PI, ImageTk as _ITk
                            _pil = _PI.open(_BIO(_b64m.b64decode(_QR_B64))); _pil = _pil.resize((180, 180), _PI.NEAREST)
                            _ph = _ITk.PhotoImage(_pil); _lb = tk.Label(pf, image=_ph, bg=UITheme.BG, bd=0); _lb.image = _ph; _lb.pack(pady=(0, 10))
                        except Exception: pass
                        addr_var = tk.StringVar(value=BITCOIN_ADDRESS)
                        CTkEntry(pf, textvariable=addr_var, font=ctk.CTkFont("Consolas", 9), fg_color=UITheme.SURFACE_ALT, border_color=UITheme.BORDER, text_color=UITheme.TEXT, state="readonly", height=32, justify="center").pack(fill="x", pady=(0, 8))
                        st = CTkLabel(pf, text="", font=ctk.CTkFont("Segoe UI", 10), text_color=UITheme.ACCENT_LIGHT); st.pack()
                        def _cp():
                            try: self.clipboard_clear(); self.clipboard_append(BITCOIN_ADDRESS); st.configure(text="✅ Đã sao chép!"); pf.after(2000, lambda: st.configure(text=""))
                            except Exception: pass
                        br = CTkFrame(pf, fg_color="transparent"); br.pack(fill="x", pady=(4, 0))
                        CTkButton(br, text="📋  Sao chép địa chỉ", font=ctk.CTkFont("Segoe UI", 11, "bold"), fg_color=UITheme.ACCENT, hover_color=UITheme.ACCENT_LIGHT, text_color="white", height=36, corner_radius=8, command=_cp).pack(side="left", fill="x", expand=True, padx=(0, 4))
                        CTkButton(br, text="Đóng", font=ctk.CTkFont("Segoe UI", 11), fg_color=UITheme.SURFACE_ALT, hover_color=UITheme.SURFACE_SOFT, text_color=UITheme.TEXT, height=36, corner_radius=8, command=dw.destroy).pack(side="left", fill="x", expand=True, padx=(4, 0))
                    _item("💛", "Ủng hộ tác giả", lambda: _show_donate_popup(), color="#F5A623")
                    CTkFrame(container, fg_color="transparent", height=6).pack()

                    # Load email/plan — luôn lấy từ server, không dùng cache
                    def _load():
                        try:
                            # Xóa cache trước
                            if "user_info" in self.auth_manager.cache.cache:
                                del self.auth_manager.cache.cache["user_info"]
                            uname = self.auth_manager.get_username()
                            if uname:
                                ck = f"pro_status_{uname}"
                                if ck in self.auth_manager.cache.cache:
                                    del self.auth_manager.cache.cache[ck]
                            # Lấy plan mới nhất từ server
                            pro_status = self.auth_manager.check_pro_status()
                            plan = pro_status.get("plan", "free")
                            info = self.auth_manager.get_user_info() or {}
                            email = info.get("email", "") or username
                            pt = {"free": "Gói miễn phí", "pro": "Gói Pro ✓",
                                  "premium": "Gói Premium ✓"}.get(plan.lower(), plan.capitalize())
                            def _upd():
                                try:
                                    email_label.configure(text=email)
                                    plan_label.configure(text=pt)
                                except: pass
                            container.after(0, _upd)
                        except: pass
                    threading.Thread(target=_load, daemon=True).start()
                
                except Exception as e:
                    pass
                    import traceback
                    traceback.print_exc()

            # ══════════════════════════════════════════════════
            # SIDEBAR MỞ → overlay bên trong sidebar (place từ dưới lên)
            # SIDEBAR ĐÓNG → Toplevel bên phải sidebar_mini
            # ══════════════════════════════════════════════════

            if self.sidebar_visible:
                # ── Hiện trong sidebar ──────────────────────────
                try:
                    # CTkFrame: width/height phai truyen vao constructor
                    self.sidebar.update_idletasks()
                    sw = self.sidebar.winfo_width() - 16

                    panel = CTkFrame(
                        self.sidebar,
                        fg_color=UITheme.SURFACE_ALT,
                        corner_radius=14,
                        border_width=1,
                        border_color=UITheme.BORDER,
                        width=sw,
                    )
                    self._personal_panel = panel

                    def _close_panel():
                        try:
                            panel.place_forget()
                            panel.destroy()
                        except Exception:
                            pass
                        self._personal_panel = None

                    _build(panel, _close_panel)

                    # Tinh toan chieu cao sau khi build xong
                    panel.update_idletasks()
                    ph = panel.winfo_reqheight() + 12
                    sh = self.sidebar.winfo_height()
                    y_pos = sh - ph - 8
                    if y_pos < 0:
                        y_pos = 4

                    # CTkFrame dung place voi x, y — KHONG co width/height
                    panel.place(x=8, y=y_pos)
                    panel.lift()

                    # Click ra ngoài panel thì đóng
                    def _outside_sidebar(e):
                        try:
                            if not panel.winfo_exists():
                                self.unbind("<Button-1>", _sid_bind)
                                return
                            px = panel.winfo_rootx()
                            py = panel.winfo_rooty()
                            pw2 = panel.winfo_width()
                            ph2 = panel.winfo_height()
                            if not (px <= e.x_root <= px+pw2 and py <= e.y_root <= py+ph2):
                                try:
                                    self.unbind("<Button-1>", _sid_bind)
                                except Exception:
                                    pass
                                _close_panel()
                        except Exception:
                            pass

                    _sid_bind = self.bind("<Button-1>", _outside_sidebar, add="+")
                    panel.bind("<Escape>", lambda e: _close_panel())

                except Exception as e:
                    pass
                    import traceback; traceback.print_exc()
                    self._personal_panel = None

            else:
                # ── FIX: Dùng CTkFrame trong main_container thay vì Toplevel
                try:
                    pw = 270
                    panel = CTkFrame(self.main_container, fg_color=UITheme.SURFACE_ALT,
                                     corner_radius=14, border_width=1,
                                     border_color=UITheme.BORDER, width=pw)
                    self._personal_panel = panel

                    def _close_popup():
                        try:
                            panel.place_forget()
                            panel.destroy()
                        except Exception:
                            pass
                        self._personal_panel = None

                    _build(panel, _close_popup)
                    panel.update_idletasks()
                    ph = panel.winfo_reqheight() + 12
                    self.main_container.update_idletasks()
                    if hasattr(self, 'sidebar_mini') and self.sidebar_mini.winfo_exists():
                        self.sidebar_mini.update_idletasks()
                        px = self.sidebar_mini.winfo_x() + self.sidebar_mini.winfo_width() + 4
                    else:
                        px = 56
                    container_h = self.main_container.winfo_height()
                    py = container_h - ph - 8
                    if py < 4: py = 4
                    panel.place(x=px, y=py)
                    panel.lift()

                    def _outside(e):
                        try:
                            if not panel.winfo_exists():
                                try: self.unbind("<Button-1>", _outside_id)
                                except: pass
                                return
                            wx, wy = panel.winfo_rootx(), panel.winfo_rooty()
                            ww, wh = panel.winfo_width(), panel.winfo_height()
                            if not (wx <= e.x_root <= wx+ww and wy <= e.y_root <= wy+wh):
                                try: self.unbind("<Button-1>", _outside_id)
                                except: pass
                                _close_popup()
                        except: pass

                    _outside_id = self.bind("<Button-1>", _outside, add="+")
                    panel.bind("<Escape>", lambda e: _close_popup())

                except Exception as e:
                    pass
                    import traceback; traceback.print_exc()
                    self._personal_panel = None
                    
        except Exception as e:
            pass
            import traceback
            traceback.print_exc()
            messagebox.showerror("Lỗi", f"Không thể mở menu cá nhân: {e}")

    def _show_personalize(self):
        """Mở Settings và chuyển đến tab Cá nhân hóa"""
        self._show_settings_with_tab("👤  Cá nhân hóa")

    def _show_settings_with_tab(self, tab_name: str = "⚙  Chung"):
        """Mở Settings và chuyển đến tab cụ thể"""
        self._initial_tab = tab_name
        self._show_settings_real()
    
    def _show_settings_real(self):
        """Settings đầy đủ 8 tab: Chung, Thông báo, Cá nhân hóa, Ứng dụng,
           Kiểm soát dữ liệu, Bảo mật, Quyền kiểm soát, Tài khoản"""

        win = ctk.CTkToplevel(self)
        win.title("Cài đặt")
        win.geometry("720x600")
        win.resizable(False, False)
        # Chỉ hiển thị trên cửa sổ chính, không topmost
        win.transient(self)
        win.grab_set()
        win.update_idletasks()
        sw, sh = win.winfo_screenwidth(), win.winfo_screenheight()
        win.geometry(f"720x600+{(sw-720)//2}+{(sh-600)//2}")
        win.configure(fg_color=UITheme.BG)

        # ── Layout chính ──────────────────────────────────────────────
        main = CTkFrame(win, fg_color=UITheme.BG)
        main.pack(fill="both", expand=True)

        _sidebar_col = UITheme.SIDEBAR_BG
        sidebar = CTkFrame(main, width=210, fg_color=_sidebar_col, corner_radius=0)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        # Shadow / border bên phải settings sidebar
        _ss = tk.Canvas(sidebar, width=8, bg=_sidebar_col, highlightthickness=0, bd=0)
        _ss.place(relx=1.0, rely=0, relheight=1, x=-8)
        def _draw_ss(e=None):
            _ss.delete("all")
            if UITheme.is_light():
                # Light mode: chỉ vẽ border mỏng
                h = _ss.winfo_height() or 600
                _ss.create_rectangle(0, 0, 1, h, fill=UITheme.BORDER, outline="")
                return
            h = _ss.winfo_height() or 600
            for xi, col in [(0,"#0b0e16"),(2,"#0d1119"),(4,"#10141e"),(6,"#131823")]:
                _ss.create_rectangle(xi, 0, xi+2, h, fill=col, outline="")
        _ss.bind("<Configure>", _draw_ss)
        _ss.after(50, _draw_ss)

        right = CTkFrame(main, fg_color=UITheme.BG, corner_radius=0)
        right.pack(side="left", fill="both", expand=True)

        # Nút X
        CTkButton(right, text="✕", width=30, height=30,
                  fg_color="transparent", hover_color=UITheme.SURFACE_ALT,
                  font=ctk.CTkFont("Segoe UI", 14), text_color=UITheme.MUTED,
                  corner_radius=6, command=win.destroy
                  ).place(x=8, y=8)

        # ── Content panel (bên phải) ──────────────────────────────────
        content_panel = CTkScrollableFrame(right, fg_color="transparent")
        content_panel.pack(fill="both", expand=True, padx=0, pady=0)

        active_btn = [None]

        # ── Helpers ───────────────────────────────────────────────────
        def clear_content():
            for w in content_panel.winfo_children():
                w.destroy()

        def section_title(text):
            CTkLabel(content_panel, text=text,
                     font=ctk.CTkFont("Segoe UI", 20, "bold"),
                     text_color=UITheme.TEXT, anchor="w"
                     ).pack(fill="x", padx=32, pady=(20, 18))

        def divider():
            CTkFrame(content_panel, height=1, fg_color=UITheme.BORDER
                     ).pack(fill="x", padx=32, pady=4)

        def row_dropdown(label, desc, options, key, default=None):
            """Hàng có label + dropdown bên phải"""
            f = CTkFrame(content_panel, fg_color="transparent")
            f.pack(fill="x", padx=32, pady=(10, 2))
            left = CTkFrame(f, fg_color="transparent")
            left.pack(side="left", fill="x", expand=True)
            CTkLabel(left, text=label, font=ctk.CTkFont("Segoe UI", 13),
                     text_color=UITheme.TEXT, anchor="w").pack(anchor="w")
            if desc:
                CTkLabel(left, text=desc, font=ctk.CTkFont("Segoe UI", 10),
                         text_color=UITheme.MUTED, anchor="w",
                         wraplength=340, justify="left").pack(anchor="w", pady=(2, 0))
            var = ctk.StringVar(value=self.settings_manager.get(key) or default or options[0])
            def _cb(v, k=key, sv=var):
                self.settings_manager.set(k, v); sv.set(v)
            om = CTkOptionMenu(f, values=options, variable=var,
                               width=130, height=30,
                               fg_color=UITheme.SURFACE_ALT,
                               button_color=UITheme.SURFACE_SOFT,
                               button_hover_color=UITheme.BORDER,
                               dropdown_fg_color=UITheme.SURFACE,
                               font=ctk.CTkFont("Segoe UI", 11),
                               text_color=UITheme.TEXT,
                               command=_cb)
            om.set(var.get())
            om.pack(side="right", padx=(10, 0))
            return var

        def row_toggle(label, desc, key, default=True):
            """Hàng có toggle switch"""
            f = CTkFrame(content_panel, fg_color="transparent")
            f.pack(fill="x", padx=32, pady=(10, 2))
            left = CTkFrame(f, fg_color="transparent")
            left.pack(side="left", fill="x", expand=True)
            CTkLabel(left, text=label, font=ctk.CTkFont("Segoe UI", 13),
                     text_color=UITheme.TEXT, anchor="w").pack(anchor="w")
            if desc:
                CTkLabel(left, text=desc, font=ctk.CTkFont("Segoe UI", 10),
                         text_color=UITheme.MUTED, anchor="w",
                         wraplength=360, justify="left").pack(anchor="w", pady=(2, 0))
            saved = self.settings_manager.get(key)
            val = saved if saved is not None else default
            var = ctk.BooleanVar(value=bool(val))
            def _cb(k=key, sv=var):
                self.settings_manager.set(k, sv.get())
            CTkSwitch(f, text="", variable=var, onvalue=True, offvalue=False,
                      width=46, height=24, progress_color=UITheme.ACCENT,
                      command=_cb).pack(side="right")
            return var

        def row_button(label, desc, btn_text, btn_color, btn_cmd, danger=False):
            """Hàng có nút bên phải"""
            f = CTkFrame(content_panel, fg_color="transparent")
            f.pack(fill="x", padx=32, pady=(10, 2))
            left = CTkFrame(f, fg_color="transparent")
            left.pack(side="left", fill="x", expand=True)
            CTkLabel(left, text=label, font=ctk.CTkFont("Segoe UI", 13),
                     text_color=UITheme.TEXT, anchor="w").pack(anchor="w")
            if desc:
                CTkLabel(left, text=desc, font=ctk.CTkFont("Segoe UI", 10),
                         text_color=UITheme.MUTED, anchor="w").pack(anchor="w")
            CTkButton(f, text=btn_text, width=90, height=30,
                      font=ctk.CTkFont("Segoe UI", 11),
                      fg_color=UITheme.DANGER if danger else UITheme.SURFACE_ALT,
                      hover_color="#aa2222" if danger else UITheme.SURFACE_SOFT,
                      text_color="white" if danger else UITheme.TEXT,
                      border_width=1 if not danger else 0,
                      border_color=UITheme.BORDER,
                      corner_radius=8,
                      command=btn_cmd).pack(side="right")

        def row_label(label, value_text):
            """Hàng label + text bên phải"""
            f = CTkFrame(content_panel, fg_color="transparent")
            f.pack(fill="x", padx=32, pady=(10, 2))
            CTkLabel(f, text=label, font=ctk.CTkFont("Segoe UI", 13),
                     text_color=UITheme.TEXT, anchor="w").pack(side="left")
            CTkLabel(f, text=value_text, font=ctk.CTkFont("Segoe UI", 12),
                     text_color=UITheme.MUTED).pack(side="right")

        def row_entry(label, placeholder, key):
            CTkLabel(content_panel, text=label,
                     font=ctk.CTkFont("Segoe UI", 12),
                     text_color=UITheme.TEXT, anchor="w"
                     ).pack(fill="x", padx=32, pady=(12, 4))
            saved = self.settings_manager.get(key) or ""
            var = ctk.StringVar(value=saved)
            e = CTkEntry(content_panel, placeholder_text=placeholder,
                         textvariable=var,
                         font=ctk.CTkFont("Segoe UI", 12),
                         height=38, fg_color=UITheme.SURFACE_ALT,
                         border_color=UITheme.BORDER, border_width=1,
                         text_color=UITheme.TEXT,
                         corner_radius=8)
            e.pack(fill="x", padx=32, pady=(0, 4))
            def _save(*_): self.settings_manager.set(key, var.get())
            e.bind("<FocusOut>", _save)
            return var

        def subsection(text):
            CTkLabel(content_panel, text=text,
                     font=ctk.CTkFont("Segoe UI", 14, "bold"),
                     text_color=UITheme.TEXT, anchor="w"
                     ).pack(fill="x", padx=32, pady=(18, 4))

        # ══════════════════════════════════════════════════════════════
        # TAB FUNCTIONS
        # ══════════════════════════════════════════════════════════════

        def tab_chung():
            clear_content()
            section_title("Chung")
            divider()

            # Theme — áp dụng ngay
            theme_f = CTkFrame(content_panel, fg_color="transparent")
            theme_f.pack(fill="x", padx=32, pady=(10, 2))
            left_tf = CTkFrame(theme_f, fg_color="transparent")
            left_tf.pack(side="left", fill="x", expand=True)
            CTkLabel(left_tf, text="Giao diện", font=ctk.CTkFont("Segoe UI", 13),
                     text_color=UITheme.TEXT, anchor="w").pack(anchor="w")
            theme_map = {"Hệ thống": "system", "Sáng": "light", "Tối": "dark", "Hacker ⚡": "hacker"}
            theme_map_rev = {v: k for k, v in theme_map.items()}
            saved_theme = self.settings_manager.get("theme") or "dark"
            theme_var = ctk.StringVar(value=theme_map_rev.get(saved_theme, "Tối"))
            def _on_theme(v):
                key = theme_map.get(v, "dark")
                self.settings_manager.set("theme", key)
                UITheme.apply(key)
                ctk.set_appearance_mode("dark" if key == "hacker" else key)
                # Đóng settings và rebuild toàn bộ UI
                self.after(120, lambda k=key: self._rebuild_ui_for_theme())
            CTkOptionMenu(theme_f, values=["Hệ thống", "Sáng", "Tối", "Hacker ⚡"], variable=theme_var,
                          width=130, height=30, fg_color=UITheme.SURFACE_ALT,
                          button_color=UITheme.SURFACE_SOFT, button_hover_color=UITheme.BORDER,
                          dropdown_fg_color=UITheme.SURFACE, font=ctk.CTkFont("Segoe UI", 11),
                          text_color=UITheme.TEXT, command=_on_theme).pack(side="right")

            divider()

            # Màu điểm nhấn — áp dụng ngay
            accent_f = CTkFrame(content_panel, fg_color="transparent")
            accent_f.pack(fill="x", padx=32, pady=(10, 2))
            left_af = CTkFrame(accent_f, fg_color="transparent")
            left_af.pack(side="left", fill="x", expand=True)
            CTkLabel(left_af, text=_t("SETTINGS_ACCENT"),
                     font=ctk.CTkFont("Segoe UI", 13),
                     text_color=UITheme.TEXT, anchor="w").pack(anchor="w")
            accent_colors = {
                "Xanh dương": "#4a90d9",
                "Xanh lá":    "#27ae60",
                "Tím":        "#8e44ad",
                "Cam":        "#e67e22",
            }
            saved_accent_name = self.settings_manager.get("accent_color") or "Xanh dương"
            accent_var = ctk.StringVar(value=saved_accent_name)
            accent_preview = CTkFrame(accent_f, width=22, height=22, corner_radius=11,
                                      fg_color=accent_colors.get(saved_accent_name, "#4a90d9"))
            accent_preview.pack(side="right", padx=(0, 8))
            def _on_accent(v):
                self.settings_manager.set("accent_color", v)
                hex_color = accent_colors.get(v, "#4a90d9")
                accent_preview.configure(fg_color=hex_color)
                # Áp dụng vào UITheme runtime
                UITheme.ACCENT = hex_color
                UITheme.ACCENT_HOVER = hex_color
                self._show_toast("🎨 Màu đã thay đổi", f"Màu điểm nhấn: {v}\nKhởi động lại để áp dụng đầy đủ.", 3000)
            CTkOptionMenu(accent_f, values=list(accent_colors.keys()), variable=accent_var,
                          width=130, height=30, fg_color=UITheme.SURFACE_ALT,
                          button_color=UITheme.SURFACE_SOFT, button_hover_color=UITheme.BORDER,
                          dropdown_fg_color=UITheme.SURFACE, font=ctk.CTkFont("Segoe UI", 11),
                          text_color=UITheme.TEXT, command=_on_accent).pack(side="right", padx=(0, 6))

            divider()

            divider()

            # ── Ngôn ngữ giao diện (thay thế Ngôn ngữ AI) ──────────
            lang_f = CTkFrame(content_panel, fg_color="transparent")
            lang_f.pack(fill="x", padx=32, pady=(10, 2))
            left_lf = CTkFrame(lang_f, fg_color="transparent")
            left_lf.pack(side="left", fill="x", expand=True)
            CTkLabel(left_lf, text="Ngôn ngữ giao diện",
                     font=ctk.CTkFont("Segoe UI", 13),
                     text_color=UITheme.TEXT, anchor="w").pack(anchor="w")
            CTkLabel(left_lf, text="Chuyển đổi ngôn ngữ của toàn bộ giao diện ứng dụng.",
                     font=ctk.CTkFont("Segoe UI", 10),
                     text_color=UITheme.MUTED, anchor="w").pack(anchor="w", pady=(2, 0))
            _lm_s = LangManager()
            _cur_lang = "🇻🇳 Tiếng Việt" if _lm_s.lang == "vi" else "🇺🇸 English"
            lang_var = ctk.StringVar(value=_cur_lang)
            def _on_lang_ui(v):
                new_lang = "vi" if "Việt" in v else "en"
                LangManager().set_lang(new_lang)
                self._refresh_ui_language()
                self._show_toast("🌐 Đã đổi ngôn ngữ",
                    "Giao diện đã chuyển sang " + ("Tiếng Việt" if new_lang == "vi" else "English"),
                    2500, "info")
            CTkOptionMenu(lang_f,
                          values=["🇻🇳 Tiếng Việt", "🇺🇸 English"],
                          variable=lang_var,
                          width=140, height=30,
                          fg_color=UITheme.SURFACE_ALT,
                          button_color=UITheme.SURFACE_SOFT,
                          button_hover_color=UITheme.BORDER,
                          dropdown_fg_color=UITheme.SURFACE,
                          font=ctk.CTkFont("Segoe UI", 11),
                          text_color=UITheme.TEXT,
                          command=_on_lang_ui).pack(side="right")

            divider()

            # Auto scroll
            row_toggle("Tự động cuộn xuống",
                       "Tự động cuộn chat xuống cuối khi có tin nhắn mới.",
                       "auto_scroll", True)

            divider()

            # Tắt/bật streaming
            row_toggle("Streaming (hiện chữ từng ký tự)",
                       "Hiện phản hồi của AI theo thời gian thực. Tắt để nhận toàn bộ cùng lúc.",
                       "streaming_enabled", True)

        def tab_thong_bao():
            clear_content()
            section_title("Thông báo")
            divider()
            row_dropdown("Phản hồi",
                         "Nhận thông báo khi GromGPT phản hồi các yêu cầu mất thời gian.",
                         ["Đẩy", "Email", "Tắt"], "notif_reply", "Đẩy")
            divider()
            row_dropdown("Đoạn chat nhóm",
                         "Bạn sẽ nhận được thông báo về tin nhắn mới từ các đoạn chat nhóm.",
                         ["Đẩy", "Email", "Tắt"], "notif_group", "Đẩy")
            divider()
            row_dropdown("Đề xuất",
                         "Nhận cập nhật về các công cụ, mẹo và tính năng mới từ GromGPT.",
                         ["Thông báo đẩy, Email", "Chỉ đẩy", "Chỉ Email", "Tắt"],
                         "notif_suggest", "Thông báo đẩy, Email")
            divider()
            row_toggle("Âm thanh hoàn thành code",
                       "Phát âm thanh khi GromGPT hoàn thành viết code.",
                       "notif_code_sound", True)

        def tab_ca_nhan_hoa():
            clear_content()
            section_title("Cá nhân hóa")
            
            # Phong cách và giọng điệu
            row_dropdown("Phong cách và giọng điệu cơ bản",
                         "Thiết lập phong cách và giọng điệu phản hồi của GromGPT. Điều này không ảnh hưởng đến tính năng của GromGPT.",
                         ["Chuyên nghiệp", "Thân thiện", "Ngắn gọn", "Sáng tạo"],
                         "persona_style", "Chuyên nghiệp")
            
            divider()
            
            # Đặc điểm
            subsection("Đặc điểm")
            CTkLabel(content_panel,
                     text="Chọn các tùy chỉnh bổ sung dựa trên phong cách và giọng điệu cơ bản của bạn.",
                     font=ctk.CTkFont("Segoe UI", 11),
                     text_color=UITheme.MUTED, anchor="w", wraplength=440
                     ).pack(fill="x", padx=32, pady=(0, 12))
            
            row_dropdown("Âm áp", None,
                         ["Giảm xuống", "Mặc định", "Tăng lên"], "persona_warm", "Giảm xuống")
            row_dropdown("Nhiệt tình", None,
                         ["Giảm xuống", "Mặc định", "Tăng lên"], "persona_enthusiastic", "Giảm xuống")
            row_dropdown("Tiêu đề và danh sách", None,
                         ["Giảm xuống", "Mặc định", "Tăng lên"], "persona_list", "Tăng lên")
            row_dropdown("Biểu tượng cảm xúc", None,
                         ["Giảm xuống", "Mặc định", "Tăng lên"], "persona_emoji", "Tăng lên")
            
            divider()
            
            # Hướng dẫn tùy chỉnh
            subsection("Hướng dẫn tùy chỉnh")
            CTkLabel(content_panel,
                     text="",
                     font=ctk.CTkFont("Segoe UI", 11),
                     text_color=UITheme.MUTED, anchor="w", wraplength=440
                     ).pack(fill="x", padx=32, pady=(0, 8))
            
            # Textbox cho hướng dẫn tùy chỉnh
            saved_custom = self.settings_manager.get("persona_custom") or ""
            custom_text = CTkTextbox(content_panel,
                                    font=ctk.CTkFont("Segoe UI", 11),
                                    height=100,
                                    fg_color=UITheme.SURFACE_ALT,
                                    border_color=UITheme.BORDER,
                                    border_width=1,
                                    text_color=UITheme.TEXT,
                                    corner_radius=8)
            custom_text.pack(fill="x", padx=32, pady=(0, 4))
            custom_text.insert("1.0", saved_custom)
            
            def _save_custom(*_):
                self.settings_manager.set("persona_custom", custom_text.get("1.0", "end-1c"))
            custom_text.bind("<FocusOut>", _save_custom)
            
            divider()
            
            # Thông tin về bạn
            row_entry("Nghề nghiệp", "hacker mũ đen", "user_job")
            row_entry("Thêm thông tin về bạn",
                      "hacker thiết bị thật", "user_info")
            
            divider()
            
            # Bộ nhớ
            subsection("Bộ nhớ")
            
            # Info box về bộ nhớ
            info_box = CTkFrame(content_panel, fg_color=UITheme.SURFACE_ALT, corner_radius=8,
                                border_width=1, border_color="#09111e")
            info_box.pack(fill="x", padx=32, pady=(8, 12))
            
            CTkLabel(info_box,
                     text="GromGPT có thể sử dụng Bộ nhớ để cá nhân hóa các truy vấn theo công cụ tìm kiếm, như Bing. Tìm hiểu thêm",
                     font=ctk.CTkFont("Segoe UI", 10),
                     text_color=UITheme.MUTED, anchor="w",
                     wraplength=420, justify="left"
                     ).pack(fill="x", padx=12, pady=12)
            
            row_toggle("Tham khảo bộ nhớ đã lưu",
                       "Cho phép GromGPT lưu và sử dụng bộ nhớ khi phản hồi.",
                       "memory_enabled", True)
            row_toggle("Tham khảo lịch sử đoạn chat",
                       "Cho phép GromGPT tham khảo các cuộc trò chuyện gần đây khi phản hồi.",
                       "history_ref_enabled", True)
            
            # Nút quản lý bộ nhớ
            CTkButton(content_panel,
                     text=_t("BTN_MANAGE"),
                     font=ctk.CTkFont("Segoe UI", 11),
                     height=36,
                     width=100,
                     fg_color=UITheme.SURFACE_ALT,
                     hover_color=UITheme.SURFACE_SOFT,
                     text_color=UITheme.TEXT,
                     corner_radius=8,
                     command=lambda: messagebox.showinfo("Bộ nhớ", "Tính năng quản lý bộ nhớ sẽ có trong phiên bản tiếp theo.")
                     ).pack(anchor="e", padx=32, pady=(8, 16))
            
            divider()
            
            # Nâng cao
            subsection("Nâng cao")
            row_toggle("Sử dụng ngôn ngữ tự nhiên nâng cao",
                       "Cho phép sử dụng các mô hình ngôn ngữ tiên tiến hơn.",
                       "advanced_language", False)

        def tab_ung_dung():
            clear_content()
            section_title("Các ứng dụng đã kích hoạt")
            CTkLabel(content_panel,
                     text="Quản lý các ứng dụng đã kích hoạt mà GromGPT được phép sử dụng.",
                     font=ctk.CTkFont("Segoe UI", 10),
                     text_color=UITheme.MUTED, anchor="w", wraplength=440
                     ).pack(fill="x", padx=32, pady=(0, 12))
            divider()

            apps_data = [
                ("🌐", "Tìm kiếm Web", "Tìm kiếm thông tin trực tiếp từ internet",
                 "web_search", True),
                ("📎", "Đính kèm file", "Upload và phân tích file văn bản, code, ảnh",
                 "file_attach", True),
                ("🎨", "Tạo ảnh",       "Tạo hình ảnh theo mô tả bằng Pollinations AI",
                 "image_gen",  True),
            ]
            for icon, name, desc, key, default in apps_data:
                row = CTkFrame(content_panel, fg_color=UITheme.SURFACE_ALT, corner_radius=10)
                row.pack(fill="x", padx=32, pady=4)
                CTkLabel(row, text=icon, font=ctk.CTkFont("Segoe UI", 22),
                         width=48).pack(side="left", padx=(12, 0), pady=10)
                inner = CTkFrame(row, fg_color="transparent")
                inner.pack(side="left", fill="x", expand=True, padx=10, pady=8)
                CTkLabel(inner, text=name, font=ctk.CTkFont("Segoe UI", 12, "bold"),
                         text_color=UITheme.TEXT, anchor="w").pack(anchor="w")
                CTkLabel(inner, text=desc, font=ctk.CTkFont("Segoe UI", 10),
                         text_color=UITheme.MUTED, anchor="w").pack(anchor="w")
                saved = self.settings_manager.get(key)
                val = bool(saved) if saved is not None else default
                var = ctk.BooleanVar(value=val)

                def _cb(k=key, v=var):
                    enabled = v.get()
                    self.settings_manager.set(k, enabled)
                    # Áp dụng ngay vào UI
                    if k == "web_search":
                        # Ẩn/hiện nút Web Search trong input area
                        try:
                            ws_btn = getattr(self, "_web_search_btn", None)
                            if ws_btn and ws_btn.winfo_exists():
                                ws_btn.pack() if enabled else ws_btn.pack_forget()
                        except Exception:
                            pass
                    elif k == "file_attach":
                        # Ẩn/hiện nút đính kèm file
                        try:
                            att_btn = getattr(self, "_attach_btn", None)
                            if att_btn and att_btn.winfo_exists():
                                att_btn.pack() if enabled else att_btn.pack_forget()
                        except Exception:
                            pass
                    self._show_toast(
                        f"{'✅ Bật' if enabled else '⛔ Tắt'} {k.replace('_', ' ').title()}",
                        f"{'Đã bật' if enabled else 'Đã tắt'} tính năng {name}.", 2000)

                CTkSwitch(row, text="", variable=var, onvalue=True, offvalue=False,
                          width=46, height=24, progress_color=UITheme.ACCENT,
                          command=_cb).pack(side="right", padx=14)

            # ── Pollinations API Key ──────────────────────────────────────────
            divider()
            subsection("🔑 Pollinations.ai API Key")
            CTkLabel(
                content_panel,
                text="Nhập API Key từ enter.pollinations.ai để ưu tiên tạo ảnh, tránh lỗi 530.\nĐể trống nếu muốn dùng chế độ miễn phí (không key, có thể chậm).",
                font=ctk.CTkFont("Segoe UI", 10),
                text_color=UITheme.MUTED,
                anchor="w",
                wraplength=440,
                justify="left",
            ).pack(fill="x", padx=32, pady=(0, 8))

            key_row = CTkFrame(content_panel, fg_color="transparent")
            key_row.pack(fill="x", padx=32, pady=(0, 4))

            saved_key = self.settings_manager.get("pollinations_api_key") or ""
            key_entry = CTkEntry(
                key_row,
                placeholder_text="Dán API Key tại đây (Secret Key)...",
                font=ctk.CTkFont("Segoe UI", 11),
                height=36,
                fg_color=UITheme.SURFACE_ALT,
                border_color=UITheme.BORDER,
                border_width=1,
                text_color=UITheme.TEXT,
                corner_radius=8,
                show="•",   # ẩn key như password
            )
            key_entry.pack(side="left", fill="x", expand=True, padx=(0, 8))
            if saved_key:
                key_entry.insert(0, saved_key)

            # Nút hiện/ẩn key
            show_var = [False]
            def _toggle_show():
                show_var[0] = not show_var[0]
                key_entry.configure(show="" if show_var[0] else "•")
                toggle_btn.configure(text="🙈" if show_var[0] else "👁")
            toggle_btn = CTkButton(
                key_row, text="👁",
                width=36, height=36,
                font=ctk.CTkFont("Segoe UI", 14),
                fg_color=UITheme.SURFACE_ALT,
                hover_color=UITheme.SURFACE_SOFT,
                text_color=UITheme.MUTED,
                corner_radius=8,
                command=_toggle_show,
            )
            toggle_btn.pack(side="left", padx=(0, 8))

            def _save_key():
                k = key_entry.get().strip()
                self.settings_manager.set("pollinations_api_key", k)
                if k:
                    save_btn.configure(text="✅ Đã lưu!", fg_color=UITheme.SUCCESS)
                    content_panel.after(1500, lambda: save_btn.configure(
                        text="💾 Lưu key", fg_color=UITheme.ACCENT))
                else:
                    save_btn.configure(text="🗑 Đã xóa", fg_color=UITheme.WARNING)
                    content_panel.after(1500, lambda: save_btn.configure(
                        text="💾 Lưu key", fg_color=UITheme.ACCENT))

            save_btn = CTkButton(
                key_row,
                text="💾 Lưu key",
                width=90, height=36,
                font=ctk.CTkFont("Segoe UI", 11, "bold"),
                fg_color=UITheme.ACCENT,
                hover_color=UITheme.ACCENT_HOVER,
                text_color="white",
                corner_radius=8,
                command=_save_key,
            )
            save_btn.pack(side="left")

            # Trạng thái hiện tại
            status_lbl = CTkLabel(
                content_panel,
                text=f"{'✅ Đã có API Key' if saved_key else '⚠️ Chưa có API Key — đang dùng chế độ miễn phí'}",
                font=ctk.CTkFont("Segoe UI", 10),
                text_color=UITheme.SUCCESS if saved_key else UITheme.WARNING,
                anchor="w",
            )
            status_lbl.pack(fill="x", padx=32, pady=(4, 0))

            # Link đến trang tạo key
            def _open_pollinations():
                webbrowser.open("https://enter.pollinations.ai")
            CTkButton(
                content_panel,
                text="🌐 Lấy API Key tại enter.pollinations.ai →",
                font=ctk.CTkFont("Segoe UI", 10),
                height=28,
                fg_color="transparent",
                hover_color=UITheme.SURFACE_ALT,
                text_color=UITheme.ACCENT,
                anchor="w",
                corner_radius=6,
                command=_open_pollinations,
            ).pack(anchor="w", padx=28, pady=(4, 0))

        def tab_kiem_soat_du_lieu():
            clear_content()
            section_title("Kiểm soát dữ liệu")
            divider()
            row_toggle("Cải thiện mô hình cho mọi người",
                       None, "improve_model", True)
            divider()

            # Xóa tất cả đoạn chat
            def _delete_all():
                if messagebox.askyesno("Xóa tất cả",
                                       "Xóa toàn bộ lịch sử đoạn chat?\nHành động này không thể hoàn tác."):
                    for s in list(self.memory.chat_sessions):
                        self.memory.delete_session(s.id)
                    for w in self.chat_area.winfo_children():
                        w.destroy()
                    self.chat_area.pack_forget()
                    self.input_container.pack_forget()
                    self.show_welcome_screen()
                    self.load_sidebar_history()
                    messagebox.showinfo("Hoàn tất", "Đã xóa toàn bộ lịch sử đoạn chat.")

            # Lưu trữ tất cả
            def _archive_all():
                import shutil, time as _t
                uname = self.auth_manager.get_username()
                dst = f"backup_{uname}_{int(_t.time())}"
                src_side = DataPaths.history_side_dir(uname)
                src_chat = DataPaths.history_chat_dir(uname)
                try:
                    if os.path.exists(src_side):
                        shutil.copytree(src_side, os.path.join(dst, "history-side"))
                    if os.path.exists(src_chat):
                        shutil.copytree(src_chat, os.path.join(dst, "history-chat"))
                    messagebox.showinfo("Lưu trữ thành công", f"Đã lưu vào thư mục:\n{dst}")
                except Exception as e:
                    messagebox.showerror("Lỗi", str(e))

            row_button("Đoạn chat đã lưu trữ", None, "Quản lý", UITheme.SURFACE_ALT,
                       lambda: messagebox.showinfo("Lưu trữ", "Chưa có đoạn chat nào được lưu trữ."))
            divider()
            row_button("Lưu trữ tất cả đoạn chat",
                       "Sao lưu toàn bộ lịch sử vào thư mục backup.",
                       "Lưu trữ tất cả", UITheme.SURFACE_ALT, _archive_all)
            divider()
            row_button("Xóa tất cả đoạn chat",
                       "Xóa vĩnh viễn toàn bộ lịch sử trò chuyện.",
                       "Xóa tất cả", UITheme.DANGER, _delete_all, danger=True)

        def tab_bao_mat():
            clear_content()
            section_title("Bảo mật")
            divider()
            row_button("Mật khẩu", None, "Thêm  ›", UITheme.SURFACE_ALT,
                       lambda: messagebox.showinfo("Mật khẩu",
                           "Để đổi mật khẩu, vui lòng vào trang quản lý tài khoản."))
            divider()
            row_button("Khóa mã hóa",
                       "Khóa mã hóa an toàn và bảo vệ tài khoản bằng hình xác thực đa yếu tố.",
                       "Thêm  ›", UITheme.SURFACE_ALT,
                       lambda: messagebox.showinfo("Khóa mã hóa",
                           f"File dữ liệu được mã hóa XOR+HMAC-SHA256.\nVị trí: {DataPaths.ROOT}/"))
            subsection("Xác thực đa yếu tố (MFA)")
            row_toggle("Ứng dụng xác thực",
                       "Sử dụng mã dùng một lần từ ứng dụng xác thực.",
                       "mfa_app", False)
            row_toggle("Thông báo đẩy",
                       "Phê duyệt các lần đăng nhập với tin nhắn đẩy gửi đến thiết bị bạn tin dùng.",
                       "mfa_push", False)
            divider()

            # Đăng xuất
            def _logout_device():
                win.destroy()
                self.logout()

            row_button("Đăng xuất khỏi thiết bị này",
                       None, "Đăng xuất", UITheme.SURFACE_ALT, _logout_device)
            row_button("Đăng xuất khỏi tất cả các thiết bị",
                       None, "Đăng xuất tất cả", UITheme.DANGER,
                       lambda: (win.destroy(), self.logout()), danger=True)

        def tab_quyen_kiem_soat():
            clear_content()
            section_title("Quyền kiểm soát của cha mẹ")
            CTkLabel(content_panel,
                     text="Cha mẹ và trẻ có thể liên kết tài khoản, qua đó cung cấp cho cha mẹ các công cụ "
                          "để điều chỉnh một số tính năng, đặt giới hạn và thêm các biện pháp bảo vệ "
                          "phù hợp với gia đình họ.",
                     font=ctk.CTkFont("Segoe UI", 11),
                     text_color=UITheme.MUTED, anchor="w",
                     wraplength=440, justify="left"
                     ).pack(fill="x", padx=32, pady=(4, 20))
            CTkButton(content_panel,
                      text="＋  Thêm thành viên gia đình",
                      width=230, height=40,
                      font=ctk.CTkFont("Segoe UI", 12),
                      fg_color=UITheme.SURFACE_ALT,
                      hover_color=UITheme.SURFACE_SOFT,
                      border_width=1, border_color=UITheme.BORDER,
                      text_color=UITheme.TEXT,
                      corner_radius=10,
                      command=lambda: messagebox.showinfo("Tính năng",
                          "Tính năng liên kết gia đình chưa khả dụng trong phiên bản này.")
                      ).pack(anchor="w", padx=32)

        def tab_tai_khoan():
            clear_content()
            section_title("Tài khoản")
            divider()
            uinfo    = self.auth_manager.get_user_info() or {}
            username = getattr(self, 'auth_manager', None) and self.auth_manager.get_username() or ''
            email    = uinfo.get("email", "Chưa cập nhật")
            plan     = uinfo.get("plan", "free").lower()
            is_pro   = plan == "pro" or uinfo.get("is_pro", False)

            row_label("Tên", username)
            divider()
            row_label("Email", email + "  ›")
            divider()

            if not is_pro:
                # Hiện gói nâng cấp
                upgrade_box = CTkFrame(content_panel,
                                       fg_color=UITheme.SURFACE_ALT,
                                       corner_radius=12,
                                       border_width=1,
                                       border_color="#07101e")
                upgrade_box.pack(fill="x", padx=32, pady=12)

                top_row = CTkFrame(upgrade_box, fg_color="transparent")
                top_row.pack(fill="x", padx=16, pady=(14, 6))
                CTkLabel(top_row,
                         text=_t("UPGRADE_BTN"),
                         font=ctk.CTkFont("Segoe UI", 13, "bold"),
                         text_color=UITheme.TEXT).pack(side="left")
                CTkButton(top_row, text="🛒 Nâng cấp", width=100, height=30,
                          font=ctk.CTkFont("Segoe UI", 11, "bold"),
                          fg_color=UITheme.ACCENT,
                          hover_color=UITheme.ACCENT_HOVER,
                          corner_radius=8,
                          command=lambda: webbrowser.open(SHOP_URL)
                          ).pack(side="right")

                perks = [
                    ("✦", "Tìm kiếm web không giới hạn"),
                    ("🧠", "Nhớ toàn bộ lịch sử trò chuyện"),
                    ("🎨", "Giao diện Pro độc quyền"),
                    ("⚡", "Phản hồi ưu tiên, không giới hạn token"),
                    ("📁", "Upload nhiều file hơn"),
                ]
                for icon, text in perks:
                    r = CTkFrame(upgrade_box, fg_color="transparent")
                    r.pack(fill="x", padx=16, pady=2)
                    CTkLabel(r, text=f"{icon}  {text}",
                             font=ctk.CTkFont("Segoe UI", 11),
                             text_color=UITheme.MUTED, anchor="w").pack(anchor="w")
                CTkLabel(upgrade_box, text="", height=10).pack()
            else:
                row_label("Gói hiện tại", "✨ Pro")

            divider()
            def _logout():
                win.destroy()
                self.logout()
            row_button("Đăng xuất", None, "Đăng xuất", UITheme.SURFACE_ALT, _logout)

        # ══════════════════════════════════════════════════════════════
        # SIDEBAR MENU
        # ══════════════════════════════════════════════════════════════
        menu_items = [
            ("⚙  Chung",                   tab_chung),
            ("🔔  Thông báo",               tab_thong_bao),
            ("👤  Cá nhân hóa",             tab_ca_nhan_hoa),
            ("⚡  Ứng dụng",                tab_ung_dung),
            ("🔒  Kiểm soát dữ liệu",       tab_kiem_soat_du_lieu),
            ("🛡  Bảo mật",                 tab_bao_mat),
            ("👨‍👩‍👧  Quyền kiểm soát của c...", tab_quyen_kiem_soat),
            ("👤  Tài khoản",               tab_tai_khoan),
        ]

        btn_refs = {}

        def _activate(tab_fn, label):
            if active_btn[0] and active_btn[0].winfo_exists():
                active_btn[0].configure(fg_color="transparent")
            b = btn_refs[label]
            # Light mode: dùng màu nhấn xanh nhẹ; dark mode: SURFACE_SOFT
            active_color = "#dbe8ff" if UITheme.is_light() else UITheme.SURFACE_SOFT
            b.configure(fg_color=active_color)
            active_btn[0] = b
            tab_fn()

        # Padding atas sidebar
        CTkLabel(sidebar, text="", height=20).pack()

        for label, fn in menu_items:
            b = CTkButton(
                sidebar, text=label,
                anchor="w",
                height=38,
                font=ctk.CTkFont("Segoe UI", 11),
                fg_color="transparent",
                hover_color=UITheme.SURFACE_ALT,
                text_color=UITheme.TEXT,
                corner_radius=8,
                command=lambda f=fn, l=label: _activate(f, l),
            )
            b.pack(fill="x", padx=8, pady=1)
            btn_refs[label] = b

        # Hiện tab đầu tiên hoặc tab được chỉ định
        initial_tab = getattr(self, '_initial_tab', "⚙  Chung")
        
        # Tìm tab function tương ứng
        initial_fn = tab_chung
        for label, fn in menu_items:
            if label == initial_tab:
                initial_fn = fn
                break
        
        _activate(initial_fn, initial_tab)
        
        # Reset initial_tab
        if hasattr(self, '_initial_tab'):
            delattr(self, '_initial_tab')



    def _add_setting_row(self, parent, label_text, options, default_value):
        """Helper function to add a setting row with dropdown"""
        row = CTkFrame(parent, fg_color="transparent")
        row.pack(fill="x", pady=(16, 0))
        
        CTkLabel(
            row, text=label_text,
            font=ctk.CTkFont("Segoe UI", 12),
            text_color=UITheme.TEXT,
            anchor="w"
        ).pack(side="left", fill="x", expand=True)

        menu = CTkOptionMenu(
            row,
            values=options,
            width=140,
            height=32,
            fg_color=UITheme.SURFACE_ALT,
            button_color=UITheme.ACCENT,
            font=ctk.CTkFont("Segoe UI", 11),
        )
        menu.set(default_value)
        menu.pack(side="right")
    
    def _add_setting_row_func(self, parent, label_text, options, default_value, variable=None, callback=None):
        """Helper function to add a setting row with dropdown and callback"""
        row = CTkFrame(parent, fg_color="transparent")
        row.pack(fill="x", pady=(16, 0))
        
        CTkLabel(
            row, text=label_text,
            font=ctk.CTkFont("Segoe UI", 12),
            text_color=UITheme.TEXT,
            anchor="w"
        ).pack(side="left", fill="x", expand=True)

        menu = CTkOptionMenu(
            row,
            values=options,
            width=140,
            height=32,
            fg_color=UITheme.SURFACE_ALT,
            button_color=UITheme.ACCENT,
            font=ctk.CTkFont("Segoe UI", 11),
            variable=variable,
            command=callback if callback else lambda x: None,
        )
        menu.set(default_value)
        menu.pack(side="right")
    
    def logout(self):
        """Logout user - clear auth, destroy all UI, show login frame in main window"""
        if messagebox.askyesno("Đăng xuất", "Bạn có chắc chắn muốn đăng xuất?"):
            # Dừng realtime ban check loop
            self._ban_check_running = False
            self._auto_sync_running = False

            # Reset tất cả guard để login lại sạch
            self._finalize_initialization_called = False
            self._app_finalize_called = False
            self._sync_done = False
            self._autologin_sync_done = False

            # Reset auth file về 0 (xóa file)
            self.auth_manager.clear_auth()
            
            # Xóa toàn bộ UI cũ trong cửa sổ chính
            for widget in self.winfo_children():
                try:
                    widget.destroy()
                except Exception:
                    pass
            
            # Reset các biến trạng thái
            self.welcome_frame = None
            self.current_progress_frame = None
            self.streaming_frame = None
            self.streaming_message = None
            self.last_bot_message_frame = None
            self.file_area = None
            self.file_attachments = []
            self.pending_attachments = []
            self.sidebar_visible = True
            
            # Ẩn cửa sổ chính, hiện login độc lập
            self.withdraw()
            self.after(50, self.show_login)


# ==================== MAIN ENTRY POINT ====================
def _boost_process_priority():
    """
    Tăng priority của process lên ABOVE_NORMAL để Windows ưu tiên CPU cho UI.
    Không ép phần cứng — chỉ nói với scheduler ưu tiên process này hơn.
    """
    try:
        import psutil, os
        p = psutil.Process(os.getpid())
        # ABOVE_NORMAL_PRIORITY_CLASS — đủ để UI mượt, không quá cao gây lag hệ thống
        p.nice(psutil.ABOVE_NORMAL_PRIORITY_CLASS)
    except ImportError:
        # Fallback nếu không có psutil — dùng ctypes trực tiếp trên Windows
        try:
            import ctypes, os
            handle = ctypes.windll.kernel32.OpenProcess(0x1F0FFF, False, os.getpid())
            # 0x8000 = ABOVE_NORMAL_PRIORITY_CLASS
            ctypes.windll.kernel32.SetPriorityClass(handle, 0x8000)
            ctypes.windll.kernel32.CloseHandle(handle)
        except Exception as e:
            pass
    except Exception as e:
        pass


def main():
    """Main entry point"""
    try:
        # FIX: cần cho PyInstaller multiprocessing trên Windows
        import multiprocessing
        multiprocessing.freeze_support()

        # Tăng priority để UI phản hồi nhanh hơn
        _boost_process_priority()

        # Check if GUI can be launched
        if not can_launch_gui():
            return

        # Create and run app
        app = GromgptApp()
        app.mainloop()
    except Exception as _fatal:
        # Trong EXE --windowed lỗi im lặng → ghi ra file log cạnh .exe
        import traceback
        try:
            # FIX: ghi crash log vào LOCALAPPDATA (có quyền ghi, không bị chặn)
            _local = os.environ.get("LOCALAPPDATA") or os.environ.get("APPDATA") or ""
            if _local:
                _log_dir = os.path.join(_local, "Gromapp")
            elif getattr(sys, 'frozen', False):
                _log_dir = os.path.dirname(sys.executable)
            else:
                _log_dir = os.path.dirname(os.path.abspath(sys.argv[0]))
            os.makedirs(_log_dir, exist_ok=True)
            _log_path = os.path.join(_log_dir, "crash_log.txt")
            with open(_log_path, "w", encoding="utf-8") as _f:
                _f.write(traceback.format_exc())
        except Exception:
            pass
        raise


if __name__ == "__main__":
    main()
