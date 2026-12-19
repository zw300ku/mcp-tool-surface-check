# MCP 工具面收窄检查

连 MCP 服务器之前，先数清工具面：多少只读、多少能写、多少能删。超过 50 个别全量连，先按角色收窄；只要查就走只读端点；能删的默认全关。

依据 2026-12-19 打开的六家官方文档：Linear（只读三条路）、Teamwork.com（248 工具 profile 分流）、Basecamp（批准选 Read-only/Full）、Wrike（新工具默认关）、Smartsheet（删除标不可恢复）、Todoist（写前先核账号）。原链接见 SKILL.md。

跑自查：`python3 scripts/check_tool_surface.py <工具名清单>`，只做本地分类，不连账号。
