#!/bin/bash
# ============================================
#  PDF → Markdown 转换工具 - 双击启动器
#  双击此文件即可启动，无需命令行操作
# ============================================

# 切换到脚本所在目录
cd "$(dirname "$0")"

clear
echo "╔══════════════════════════════════════════╗"
echo "║   PDF → Markdown 转换工具（MinerU）      ║"
echo "╚══════════════════════════════════════════╝"
echo ""

# ---------- 弹出选择对话框 ----------

# 先让用户选择模式：单文件 or 文件夹
mode=$(osascript -e '
tell application "System Events"
    activate
    set userChoice to choose from list {"📄  选择单个 PDF 文件", "📁  选择文件夹（批量转换）"} with title "PDF 转 Markdown" with prompt "请选择转换模式：" default items {"📄  选择单个 PDF 文件"}
    return userChoice
end tell' 2>/dev/null)

# 用户点了取消
if [ -z "$mode" ]; then
    echo "已取消，退出。"
    exit 0
fi

# 根据选择弹出对应的选择器
if [[ "$mode" == *"单个 PDF"* ]]; then
    path=$(osascript -e '
    tell application "System Events"
        activate
        set theFile to choose file of type {"pdf"} with prompt "请选择要转换的 PDF 文件："
        return POSIX path of theFile
    end tell' 2>/dev/null)

elif [[ "$mode" == *"文件夹"* ]]; then
    path=$(osascript -e '
    tell application "System Events"
        activate
        set theFolder to choose folder with prompt "请选择包含 PDF 文件的文件夹："
        return POSIX path of theFolder
    end tell' 2>/dev/null)
fi

# 用户没有选择文件
if [ -z "$path" ]; then
    echo "未选择文件，退出。"
    exit 0
fi

echo "已选择: $path"
echo ""

# ---------- 执行转换 ----------
python3 pdf2md.py "$path"

# ---------- 转换完成后保持窗口打开 ----------
echo ""
echo "══════════════════════════════════════════"
echo "  转换结束，按任意键关闭此窗口..."
read -n 1 -s
