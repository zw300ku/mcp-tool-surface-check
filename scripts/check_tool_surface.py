#!/usr/bin/env python3
"""连接 MCP 服务器之前，先数清工具面：多少只读、多少能写、多少能删。

输入：工具名清单，一行一个，或 JSON 数组 / {"tools": [...]}，
数组元素可以是字符串，也可以是带 name 字段的对象。
只做本地分类，不连任何账号、不调用任何工具。
"""
import argparse
import json
import re
import sys

READ_VERBS = {"get", "list", "search", "read", "fetch", "view", "find", "show", "describe", "check", "count", "export"}
DESTRUCTIVE_VERBS = {"delete", "remove", "purge", "drop", "destroy", "erase", "wipe", "revoke"}
WRITE_VERBS = {
    "create", "update", "set", "send", "add", "edit", "modify", "move", "assign",
    "complete", "close", "open", "approve", "reject", "post", "reply", "upload",
    "invite", "archive", "cancel", "pay", "refund", "merge", "publish",
}


def first_verb(name):
    parts = [p for p in re.split(r"[^a-zA-Z]+", name.lower()) if p]
    # 跳过常见前缀段，如 teamwork_projects_create -> create 在后面
    for part in parts:
        if part in READ_VERBS or part in DESTRUCTIVE_VERBS or part in WRITE_VERBS:
            return part
    return parts[0] if parts else ""


def classify(name):
    verb = first_verb(name)
    if verb in DESTRUCTIVE_VERBS:
        return "destructive"
    if verb in READ_VERBS:
        return "read"
    if verb in WRITE_VERBS:
        return "write"
    return "unknown"  # 认不出的按写操作对待，先核实再连


def load_names(path):
    text = open(path, encoding="utf-8").read().strip()
    if text.startswith("[") or text.startswith("{"):
        data = json.loads(text)
        items = data.get("tools", []) if isinstance(data, dict) else data
        return [i["name"] if isinstance(i, dict) else str(i) for i in items]
    return [line.strip() for line in text.splitlines() if line.strip() and not line.startswith("#")]


def check(names):
    groups = {"read": [], "write": [], "destructive": [], "unknown": []}
    for name in names:
        groups[classify(name)].append(name)
    total = len(names)
    advice = []
    if total > 50:
        advice.append(f"工具共 {total} 个，别全量连：先用 profile/角色端点或 toolset 收窄到当前任务那一组。")
    if groups["destructive"]:
        advice.append("有删除类工具，默认全关；真要用，逐个启用并逐次确认，删了多半不可恢复。")
    if groups["unknown"]:
        advice.append("有认不出读写的工具，按写操作对待，连之前逐个查官方文档核实。")
    if groups["write"] and not groups["read"]:
        advice.append("清单里没有只读工具，先确认是不是拿错了端点或清单不全。")
    if groups["read"] and not groups["write"] and not groups["destructive"]:
        advice.append("全是只读，风险低；仍确认授权范围（哪个账号、哪个团队）没给多。")
    if groups["write"]:
        advice.append("任务只要查东西时，优先只读端点 / read scope / 批准屏选 Read-only，别用全量授权凑合。")
    advice.append("新工具上线默认关，管理员看清 diff 再启用；连上后工具表变了要刷新核对。")
    return {"total": total, "counts": {k: len(v) for k, v in groups.items()},
            "groups": groups, "advice": advice}


def main():
    parser = argparse.ArgumentParser(description="MCP 工具面收窄检查")
    parser.add_argument("file", help="工具名清单文件（一行一个，或 JSON）")
    parser.add_argument("--json", action="store_true", help="输出 JSON")
    args = parser.parse_args()
    result = check(load_names(args.file))
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return
    c = result["counts"]
    print(f"共 {result['total']} 个工具：只读 {c['read']}，能写 {c['write']}，能删 {c['destructive']}，认不出 {c['unknown']}")
    for label, key in [("能删（默认关）", "destructive"), ("认不出（先核实）", "unknown")]:
        if result["groups"][key]:
            print(f"{label}：" + "、".join(result["groups"][key]))
    print("\n建议：")
    for line in result["advice"]:
        print(f"- {line}")


if __name__ == "__main__":
    sys.exit(main())
