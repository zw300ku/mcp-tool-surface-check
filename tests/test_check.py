import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from check_tool_surface import check, classify

assert classify("list_projects") == "read"
assert classify("teamwork_tasks_create") == "write"
assert classify("delete_workflow") == "destructive"
assert classify("frobnicate_thing") == "unknown"

r = check(["list_projects", "get_task", "create_task", "delete_task", "mystery_op"])
assert r["total"] == 5
assert r["counts"] == {"read": 2, "write": 1, "destructive": 1, "unknown": 1}
assert any("默认全关" in a for a in r["advice"])

big = check([f"get_item_{i}" for i in range(60)])
assert any("别全量连" in a for a in big["advice"])

print("all tests passed")
