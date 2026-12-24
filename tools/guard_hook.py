#!/usr/bin/env python3
"""12/24 新設のフック：Edit/Write で .github/ と state/token.enc を変えようとしたら止める（どの定期タスクでも禁止されている場所）。"""
import json, sys
try:
    d = json.load(sys.stdin)
except Exception:
    sys.exit(0)
p = (d.get('tool_input') or {}).get('file_path', '') or ''
if '/.github/' in p or p.endswith('state/token.enc'):
    print('止めました：.github/ と state/token.enc は変更しない決まりです（CLAUDE.md・各定期タスク）。', file=sys.stderr)
    sys.exit(2)
sys.exit(0)
