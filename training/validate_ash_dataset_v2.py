#!/usr/bin/env python3
"""Structural validator for Ash Enhancement conversation JSONL."""
import json, sys
from pathlib import Path

path = Path(sys.argv[1] if len(sys.argv) > 1 else "Ash_Enhancement_v2.jsonl")
errors, seen = [], set()
count, turns = 0, 0

with path.open(encoding="utf-8") as f:
    for line_no, line in enumerate(f, 1):
        if not line.strip():
            continue
        try:
            item = json.loads(line)
        except json.JSONDecodeError as e:
            errors.append(f"Line {line_no}: invalid JSON: {e}")
            continue
        count += 1
        messages = item.get("messages")
        if not isinstance(messages, list) or len(messages) < 2:
            errors.append(f"Line {line_no}: 'messages' must contain at least 2 messages")
            continue
        if messages[0].get("role") != "user":
            errors.append(f"Line {line_no}: first message must be user")
        if messages[-1].get("role") != "assistant":
            errors.append(f"Line {line_no}: last message must be assistant")
        for i, msg in enumerate(messages):
            role, content = msg.get("role"), msg.get("content")
            if role not in {"user", "assistant"}:
                errors.append(f"Line {line_no}, message {i+1}: invalid role {role!r}")
            if not isinstance(content, str) or not content.strip():
                errors.append(f"Line {line_no}, message {i+1}: empty/non-text content")
            if i and role == messages[i-1].get("role"):
                errors.append(f"Line {line_no}: adjacent roles must alternate")
        key = json.dumps(messages, ensure_ascii=False, sort_keys=True)
        if key in seen:
            errors.append(f"Line {line_no}: duplicate conversation")
        seen.add(key)
        turns += len(messages) // 2

print(f"Conversations: {count}")
print(f"Approximate user/assistant turns: {turns}")
print(f"Unique conversations: {len(seen)}")
if errors:
    print(f"ERRORS: {len(errors)}")
    for e in errors[:50]:
        print("-", e)
    sys.exit(1)
print("STRUCTURE: OK")
print("Note: this checks JSON/roles/duplicates, not factual or linguistic quality.")
