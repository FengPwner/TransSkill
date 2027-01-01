#!/usr/bin/env python3
"""校验源文本与译文中的占位符数量是否一致。"""
import re
import sys
import json

PLACEHOLDER_RE = re.compile(
    r"(\{[A-Za-z_][A-Za-z0-9_]*\}"
    r"|\{\d+\}"
    r"|%[sd]"
    r"|%\d+\$[sd]"
    r"|\{\{[A-Za-z_][A-Za-z0-9_]*\}\})"
)


def extract_placeholders(text):
    return PLACEHOLDER_RE.findall(text)


def validate_pair(source, target):
    errors = []
    src_ph = extract_placeholders(source)
    tgt_ph = extract_placeholders(target)
    if len(src_ph) != len(tgt_ph):
        errors.append(f"数量不一致: 源={len(src_ph)} ({src_ph}), 译={len(tgt_ph)} ({tgt_ph})")
        return errors
    if sorted(src_ph) != sorted(tgt_ph):
        errors.append(f"集合不一致: 源={sorted(src_ph)}, 译={sorted(tgt_ph)}")
    return errors


def main():
    if len(sys.argv) < 2:
        print("用法: validate_placeholders.py <jsonl文件>")
        print('每行格式: {"source": "...", "target": "..."}')
        sys.exit(1)
    path = sys.argv[1]
    total = failed = 0
    with open(path, "r", encoding="utf-8") as f:
        for lineno, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            total += 1
            try:
                record = json.loads(line)
            except json.JSONDecodeError as e:
                print(f"第 {lineno} 行 JSON 解析失败: {e}")
                failed += 1
                continue
            errors = validate_pair(record.get("source", ""), record.get("target", ""))
            if errors:
                failed += 1
                print(f"第 {lineno} 行 FAIL:")
                for err in errors:
                    print(f"  - {err}")
    print(f"\n总计: {total} 条, 失败: {failed} 条")
    sys.exit(1 if failed > 0 else 0)


if __name__ == "__main__":
    main()