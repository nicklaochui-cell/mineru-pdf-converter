# PDF → Markdown 转换工具

基于 [MinerU API](https://mineru.net) 的 PDF 转 Markdown 工具，支持单文件和批量转换，提供命令行和 macOS 图形界面两种使用方式。

## 功能特点

- **单文件转换** — 将指定 PDF 转为 Markdown，输出到工作区独立文件夹
- **批量转换** — 将文件夹内所有 PDF 批量转换，.md 文件生成在原目录
- **双击启动** — macOS 下双击 `.command` 文件即可通过图形界面选择文件
- **交互模式** — 终端直接运行，拖入文件即可转换

## 前置准备

### 1. 安装依赖

```bash
pip install mineru
```

### 2. 配置 API Token

从 [MinerU 官网](https://mineru.net) 获取 API Token，然后选择以下方式之一配置：

**方式一（推荐）：创建 .env 文件**

```bash
cp .env.example .env
# 编辑 .env，将 Token 填入 MINERU_TOKEN= 后面
```

**方式二：设置环境变量**

```bash
export MINERU_TOKEN='你的token'
```

> `.env` 文件已在 `.gitignore` 中排除，不会被提交到 Git，确保 Token 安全。

## 使用方式

### 方式一：双击启动（推荐 macOS 用户）

直接双击 `启动转换.command`，在弹出的对话框中选择转换模式：
- 选择单个 PDF 文件进行转换
- 选择文件夹，批量转换其中所有 PDF

### 方式二：命令行

```bash
# 转换单个 PDF（输出到工作区下的 <文件名>_mineru 文件夹）
python3 pdf2md.py "文件路径.pdf"

# 批量转换文件夹中所有 PDF（.md 生成在原目录）
python3 pdf2md.py "文件夹路径"

# 交互模式（直接运行，按提示拖入文件）
python3 pdf2md.py
```

## 项目结构

```
.
├── pdf2md.py              # 核心转换脚本（Python）
├── 启动转换.command        # macOS 双击启动器（含图形对话框）
├── .env.example           # 环境变量示例文件
├── .gitignore             # Git 忽略规则
└── README.md
```

## 依赖

- Python 3.7+
- [mineru](https://pypi.org/project/mineru/) — MinerU API Python SDK
- macOS 图形模式依赖 AppleScript（系统自带）

## 注意事项

- API Token 有有效期限制，过期后需更新 `.env` 文件中的 `MINERU_TOKEN`
- 文件过大时转换耗时较长，脚本默认超时时间为 600 秒

## 许可证

个人使用项目。
