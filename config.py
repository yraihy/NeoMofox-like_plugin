"""like_plugin 插件配置。"""

from __future__ import annotations

from typing import ClassVar

from src.core.components.base.config import BaseConfig, Field, SectionBase, config_section


class LikePluginConfig(BaseConfig):
    """点赞插件配置。"""

    config_name: ClassVar[str] = "config"
    config_description: ClassVar[str] = "点赞插件配置"

    @config_section("plugin")
    class PluginSection(SectionBase):
        """插件行为配置。"""

        enabled: bool = Field(default=True, description="是否启用插件")
        enable_command: bool = Field(default=False, description="是否启用指令 /赞我")

    @config_section("napcat")
    class NapCatSection(SectionBase):
        """NapCat HTTP服务配置。"""

        host: str = Field(default="127.0.0.1", description="NapCat中Http服务的地址")
        port: int = Field(default=9999, description="NapCat中Http服务的端口号")
        token: str = Field(default="", description="NapCat中Http服务的Token（可选）")

    plugin: PluginSection = Field(default_factory=PluginSection)
    napcat: NapCatSection = Field(default_factory=NapCatSection)
