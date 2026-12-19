# MCP 工具面收窄检查

连一个 MCP 服务器之前，先数清它给多少工具、多少能写、多少能删。工具越多，越不能全量连。

## 什么时候用
- 官方 MCP 一连就是几十上百个工具，不知道 Agent 到底能动什么时
- 任务只要查东西，却准备给全量授权时
- 新工具上线、工具表变了，要复查时

## 怎么做
1. 先数：把工具名清单过一遍自查脚本，分出只读 / 能写 / 能删 / 认不出四类。认不出的按写操作对待，逐个查官方文档。
2. 超过 50 个别全量连：先用 profile / 角色端点或 toolset 收窄到当前任务那一组（Teamwork.com 248 个工具，官方就给了 /analyst、/ops 等 profile 端点分流）。
3. 只要查就走只读：只读端点、read scope、或批准屏选 Read-only，三层哪层最硬用哪层（Linear 三条路都有；Basecamp 批准时 Read-only / Full 二选一，默认先只读）。
4. 能删的默认全关：删除类逐个启用、逐次确认。有些删除永久不可恢复，官方逐条标了 destructive，别当普通写操作。
5. 范围缩小要写清不含什么：比如只给部分 team，不等于 workspace 数据也隔离了，官方没说的别自己脑补。
6. 新工具默认关：服务器更新加了工具，先看清 diff 再启用；连上后工具表变了，刷新重连再核对一遍。

## 自查脚本
把工具名存成文件（一行一个，或 JSON 数组），跑：
`python3 scripts/check_tool_surface.py <清单文件>`
只做本地分类，不连账号、不调用工具。报出四类计数、能删和认不出的名单、收窄建议。

## 依据（2026-12-19 打开官方文档/官方页核实，留原链接）
- Linear MCP：只读三条路（同意屏 / 只读端点 / read scope），team scoping 不含 workspace 数据 https://linear.app/docs/mcp
- Teamwork.com MCP：248 工具（118 读 / 130 写），profile 端点按角色分流 https://teamwork.github.io/mcp/
- Basecamp MCP：批准时选 Read-only / Full，多账号批准时选一个 https://basecamp.com/ai
- Wrike MCP v2：新工具默认关，管理员看 diff 再启用 https://developers.wrike.com/docs/wrike-mcp-server-overview
- Smartsheet MCP：每工具标 scope，删除逐条标不可恢复 https://developers.smartsheet.com/ai-mcp/smartsheet/mcp-server-tools
- Todoist MCP：写之前先 user-info 核账号 https://github.com/todoist/todoist-mcp

## 边界
这是连接前的检查清单加本地分类脚本，不替你连任何账号。分类按工具名动词判断，名字起得怪的会落进「认不出」，那正是要人工核实的那批。真要连，用自己的账号和官方文档当期核实。
