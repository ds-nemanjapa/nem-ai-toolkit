#!/usr/bin/env python3
"""PreToolUse(Write|Edit) hook: ask the user before Claude writes an auto-memory file."""
import json
import re
import sys

path = json.load(sys.stdin).get("tool_input", {}).get("file_path", "")
if re.search(r"/projects/[^/]+/memory/(?!MEMORY\.md$)", path):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "ask",
        "permissionDecisionReason": "Memory write. Approve only lasting facts, not session state or temporary advice.",
    }}))
