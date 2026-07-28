"""like_plugin Tool：点赞工具。

该 Tool 面向 LLM Tool Calling：
- 输入：要点赞的QQ号
- 行为：调用NapCat HTTP API对该QQ号进行点赞
"""

from __future__ import annotations

from typing import Annotated, Any, cast

import httpx

from src.core.components import BaseTool
from src.kernel.logger import get_logger

from .config import LikePluginConfig

logger = get_logger("like_plugin.tool")


class LikeTool(BaseTool):
    """点赞工具。"""

    tool_name: str = "like"
    tool_description: str = "给用户（qq）的资料卡点赞，当用户明确说「赞我」或「/赞我」时直接调用，或者是判断对话情景需要点赞时使用这个工具，需要提供点赞对象的QQ号。"

    async def execute(
        self,
        user_id: Annotated[str, "要点赞的QQ号"],
    ) -> tuple[bool, str | dict]:
        """执行点赞操作。

        Args:
            user_id: 目标用户的QQ号

        Returns:
            tuple[bool, str | dict]: (是否成功, 结果信息)
        """
        resolved_uid = user_id.strip()
        if not resolved_uid:
            return False, "QQ号不能为空"

        config = cast(Any, self.plugin).config
        if not isinstance(config, LikePluginConfig) or not config.plugin.enabled:
            return False, "点赞插件未启用"

        napcat_config = config.napcat
        base_url = f"http://{napcat_config.host}:{napcat_config.port}"

        headers = {"Content-Type": "application/json"}
        if napcat_config.token:
            headers["Authorization"] = f"Bearer {napcat_config.token}"

        max_per_call = 10
        max_total = 50
        total_count = 0
        last_error = "未知错误"

        async with httpx.AsyncClient(timeout=10.0) as client:
            try:
                while total_count < max_total:
                    remaining = max_total - total_count
                    times_to_send = min(max_per_call, remaining)

                    payload = {"user_id": resolved_uid, "times": times_to_send}
                    response = await client.post(
                        f"{base_url}/send_like",
                        json=payload,
                        headers=headers,
                    )
                    response.raise_for_status()
                    result = response.json()

                    if result.get("status") == "ok":
                        total_count += times_to_send
                        logger.info(f"点赞成功: user_id={resolved_uid}, times={times_to_send}, total={total_count}")
                    else:
                        last_error = result.get("message", "未知错误")
                        logger.error(f"点赞失败: {result}")
                        break

                if total_count > 0:
                    return True, f"已成功给QQ号 {resolved_uid} 点了 {total_count} 个赞"
                return False, f"点赞失败: {last_error}"

            except httpx.HTTPStatusError as e:
                logger.error(f"NapCat API HTTP错误: {e.response.status_code} - {e.response.text}")
                if total_count > 0:
                    return True, f"部分成功，已给QQ号 {resolved_uid} 点了 {total_count} 个赞"
                return False, f"调用NapCat API失败: HTTP {e.response.status_code}"
            except httpx.RequestError as e:
                logger.error(f"NapCat API请求失败: {e}")
                if total_count > 0:
                    return True, f"部分成功，已给QQ号 {resolved_uid} 点了 {total_count} 个赞"
                return False, f"无法连接到NapCat服务: {e}"
            except Exception as e:
                logger.error(f"点赞操作异常: {e}")
                if total_count > 0:
                    return True, f"部分成功，已给QQ号 {resolved_uid} 点了 {total_count} 个赞"
                return False, f"点赞操作失败: {e}"