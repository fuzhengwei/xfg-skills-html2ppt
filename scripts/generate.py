#!/usr/bin/env python3
"""
HTML PPT 写入脚本
- 从 stdin 读取 HTML 内容
- 以 UTF-8 编码、LF（\n）换行符写入目标文件
- 用法: python3 scripts/generate.py <输出文件.html> < 输入内容.html
"""

import sys
import argparse


def main():
    parser = argparse.ArgumentParser(description="HTML PPT 写入工具（UTF-8 + LF）")
    parser.add_argument("output", help="输出 HTML 文件路径")
    args = parser.parse_args()

    content = sys.stdin.read()
    if not content.strip():
        print("❌ 未从 stdin 读取到任何内容", file=sys.stderr)
        print("   用法: python3 scripts/generate.py <输出文件.html> < 输入内容.html", file=sys.stderr)
        sys.exit(1)

    # 统一换行符为 LF
    content = content.replace("\r\n", "\n").replace("\r", "\n")
    if not content.endswith("\n"):
        content += "\n"

    try:
        with open(args.output, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
    except OSError as e:
        print(f"❌ 写入失败: {e}", file=sys.stderr)
        sys.exit(1)

    lines = content.count("\n")
    print(f"✅ 已写入 {args.output}（UTF-8 编码，LF 换行，共 {lines} 行）")


if __name__ == "__main__":
    main()
