# like_plugin

> 本插件由 AI 生成

通过 NapCat HTTP API 给 QQ 用户资料卡点赞的 Neo-MoFox 插件。支持 LLM Tool Calling 和指令 `/赞我` 两种调用方式。

## 快速开始

### 工具调用

LLM 自动获得 `like` 工具，在适当时机调用。

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| `user_id` | `str` | 是 | 要点赞的 QQ 号 |

### 指令调用

发送 `/赞我`，插件自动给发送者点赞。默认关闭，需在配置中开启：

```toml
[plugin]
enable_command = true
```

## 配置

```toml
[plugin]
enabled = true                  # 是否启用插件
enable_command = false          # 是否启用指令 /赞我

[napcat]
host = "127.0.0.1"             # NapCat HTTP 服务地址
port = 9999                     # NapCat HTTP 服务端口
token = ""                      # NapCat HTTP Token（可选）
```

## 行为说明

- 每次调用最多点赞 50 次
- 分 5 批，每批 10 个赞
- 中间某批失败时返回已成功的数量（部分成功）
- 指令 `/赞我` 自动获取发送者 QQ 号

## 项目结构

```
like_plugin/
├── manifest.json            # 插件清单
├── plugin.py                # 插件入口
├── config.py                # 配置模型
├── commands/
│   └── like_command.py      # /赞我 指令
├── tool.py                  # like 工具
```

## 依赖

- Neo-MoFox >= 1.0.0
- httpx
- NapCat HTTP 服务
