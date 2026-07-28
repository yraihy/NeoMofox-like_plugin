"""like_plugin — 点赞工具插件入口。"""

from __future__ import annotations

from src.core.components import BasePlugin, register_plugin
from src.kernel.logger import get_logger

from .commands.like_command import LikeCommand
from .config import LikePluginConfig
from .tool import LikeTool

logger = get_logger("like_plugin")


@register_plugin
class LikePlugin(BasePlugin):
    """点赞工具插件。"""

    plugin_name: str = "like_plugin"
    plugin_description: str = "通过NapCat API给QQ用户资料卡点赞的工具插件，支持指令 /赞我"
    plugin_version: str = "1.2.0"

    configs: list[type] = [LikePluginConfig]
    dependent_components: list[str] = []

    def __init__(self, config: LikePluginConfig | None = None) -> None:
        super().__init__(config)

    def get_components(self) -> list[type]:
        return [LikeTool, LikeCommand]
