#!/usr/bin/env python3
"""
PDF → Markdown 转换脚本（基于 MinerU API）

用法：
  python3 pdf2md.py "文件路径.pdf"        # 转换单个 PDF，输出到工作区的独立文件夹
  python3 pdf2md.py "文件夹路径"          # 转换文件夹内所有 PDF，在原文件夹内生成 .md
  python3 pdf2md.py                      # 交互模式：提示输入路径
"""

import os
import sys
from pathlib import Path
from mineru import MinerU

# ========== 配置 ==========
# MinerU API Token — 优先从环境变量读取，其次从 .env 文件读取
MINERU_TOKEN = os.environ.get("MINERU_TOKEN", "")

if not MINERU_TOKEN:
    # 尝试从脚本同目录的 .env 文件读取
    env_file = Path(__file__).parent / ".env"
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line.startswith("MINERU_TOKEN="):
                MINERU_TOKEN = line.split("=", 1)[1].strip().strip('"').strip("'")
                break

if not MINERU_TOKEN:
    print("❌ 未设置 MINERU_TOKEN，请设置环境变量或创建 .env 文件")
    print("   方式一: export MINERU_TOKEN='你的token'")
    print("   方式二: 在项目目录创建 .env 文件，写入 MINERU_TOKEN=你的token")
    sys.exit(1)

# 工作区目录（脚本所在目录）
WORKSPACE = os.path.dirname(os.path.abspath(__file__))


def convert_single_pdf(client, pdf_path, output_dir):
    """转换单个 PDF 文件"""
    if not os.path.exists(pdf_path):
        print(f"❌ 文件不存在: {pdf_path}")
        return None

    basename = os.path.splitext(os.path.basename(pdf_path))[0]
    md_path = os.path.join(output_dir, f"{basename}.md")

    size_mb = os.path.getsize(pdf_path) / 1024 / 1024
    print(f"📄 转换中: {os.path.basename(pdf_path)} ({size_mb:.1f} MB) ...")

    try:
        result = client.extract(pdf_path, timeout=600)
        md = result.markdown
        if md:
            with open(md_path, "w", encoding="utf-8") as f:
                f.write(md)
            print(f"✅ 已保存: {md_path} ({len(md):,} 字符)")
            return md_path
        else:
            print(f"⚠️  转换结果为空")
            return None
    except Exception as e:
        print(f"❌ 转换失败: {e}")
        return None


def process_single_file(client, pdf_path):
    """
    处理单个 PDF 文件：
    在工作区下创建以文件名命名的独立文件夹，将 .md 存入其中
    """
    basename = os.path.splitext(os.path.basename(pdf_path))[0]
    output_dir = os.path.join(WORKSPACE, f"{basename}_mineru")
    os.makedirs(output_dir, exist_ok=True)
    print(f"📁 输出目录: {output_dir}")
    return convert_single_pdf(client, pdf_path, output_dir)


def process_directory(client, dir_path):
    """
    处理文件夹：
    在原文件夹内为每个 PDF 生成同名的 .md 文件
    """
    if not os.path.isdir(dir_path):
        print(f"❌ 目录不存在: {dir_path}")
        return []

    pdfs = sorted([
        f for f in os.listdir(dir_path)
        if f.lower().endswith(".pdf")
    ])

    if not pdfs:
        print(f"⚠️  目录中未找到 PDF 文件: {dir_path}")
        return []

    print(f"📁 在目录中找到 {len(pdfs)} 个 PDF 文件")
    print(f"📁 输出目录: {dir_path}（与 PDF 同目录）\n")

    results = []
    for i, pdf in enumerate(pdfs, 1):
        print(f"[{i}/{len(pdfs)}] ", end="")
        result = convert_single_pdf(client, os.path.join(dir_path, pdf), dir_path)
        results.append(result)

    return results


def main():
    # 解析命令行参数（简单处理，避免 argparse 在交互模式下干扰）
    path = None

    if len(sys.argv) > 1:
        path = sys.argv[1]
    else:
        # 交互模式：提示用户输入路径
        print("=" * 50)
        print("  PDF → Markdown 转换工具（MinerU）")
        print("=" * 50)
        print()
        print("请将 PDF 文件或文件夹拖入此窗口，然后按回车：")
        try:
            path = input("> ").strip().strip("'").strip('"')
        except (EOFError, KeyboardInterrupt):
            print("\n已取消")
            sys.exit(0)

    if not path:
        print("❌ 未提供路径，退出")
        sys.exit(1)

    # 去除首尾引号和空格（支持拖入带空格的路径）
    path = path.strip().strip("'").strip('"')

    if not os.path.exists(path):
        print(f"❌ 路径无效: {path}")
        sys.exit(1)

    # 创建 MinerU 客户端
    client = MinerU(token=MINERU_TOKEN)

    print()
    if os.path.isfile(path):
        result = process_single_file(client, path)
        if result:
            print(f"\n🎉 转换完成！")
        else:
            print(f"\n❌ 转换失败")
            sys.exit(1)
    elif os.path.isdir(path):
        results = process_directory(client, path)
        valid = [r for r in results if r is not None]
        print(f"\n🎉 转换完成！成功 {len(valid)} 个，失败 {len(results) - len(valid)} 个")
        if len(results) - len(valid) > 0:
            sys.exit(1)
    else:
        print(f"❌ 路径无效（不是文件也不是目录）: {path}")
        sys.exit(1)


if __name__ == "__main__":
    main()
