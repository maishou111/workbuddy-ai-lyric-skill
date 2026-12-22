# AI 歌词创作智能体 · WorkBuddy Skill

把长期实战迭代出来的「中文 AI 歌词创作 + 全案发布」要求固化成一个可跨电脑复用的技能包。不含任何具体歌词作品或私人数据，只沉淀方法论、输出模板、标签库和审校机制。

## 安装到任意电脑（WorkBuddy）

### 方式一：一键脚本（推荐）

- **Windows**：双击 `install.bat`
- **macOS / Linux**：`bash install.sh`

脚本会把本仓库安装/更新到 `~/.workbuddy/skills/ai-lyric-producer/`，重启 WorkBuddy 后即可用。

### 方式二：手动安装

```bash
# 任选一种：git clone 或下载 ZIP 解压
git clone https://github.com/maishou111/workbuddy-ai-lyric-skill.git ~/.workbuddy/skills/ai-lyric-producer
```

Windows 对应目录：`C:\Users\<你的用户名>\.workbuddy\skills\ai-lyric-producer`。
没有 git 时，直接在 GitHub 页面点 **Code → Download ZIP**，解压后把文件夹改名为 `ai-lyric-producer` 放入上述目录即可。

### 方式三：其他支持 SKILL.md 约定的 Agent

把整个文件夹放到该 Agent 的 skills 目录下即可（如 Claude Code 的 `~/.claude/skills/ai-lyric-producer/`）；核心入口是 `SKILL.md`，其余为按需读取的参考文档。

### 更新到最新版

重新运行 `install.bat` / `install.sh`，或在安装目录执行 `git pull`。

## 目录结构

```text
ai-lyric-producer/
├── SKILL.md                       # 入口：角色、六条军规、硬规则、七件套、工作流
├── references/
│   ├── creation-standards.md      # 创作准则：七维标准/八大底线/押韵八律/填词十规/自查清单
│   ├── deliverables.md            # 七件套逐模块模板、四筛/五筛、Prompt 结构
│   ├── tag-library.md             # 曲风大类与风格标签全量库（17 类）+ 避坑原则
│   └── audit-protocol.md          # 审校七段式、问题词典、零裁量闭环、批次检查
├── scripts/
│   └── lyric_check.py             # 歌词机械自检（纯标准库，无依赖）
├── install.bat                    # Windows 一键安装/更新
├── install.sh                     # macOS / Linux 一键安装/更新
└── README.md
```

## 怎么用

安装后直接与 AI 对话即可，例如：

- 「帮我写一首关于……的歌，副歌前置，女声」
- 「参考某首歌的曲风，但不要相似，写一首新的」
- 「根据这句灵感，出全套七件套」
- 「帮我审校这份歌词，列问题清单」
- 「只要《某某》的主创说、站内笔记、粉丝说」

只要触发写歌、改词、审校、宣发物料或 AI 生成参数，技能会自动按本包的准则与格式执行。

### 本地机械自检

```bash
python scripts/lyric_check.py 歌词.txt
```

检查句尾标点、括号拼音/情绪标注、超长句、句长波动、开场模板撞车、句尾韵字分布，并打印交付前人工复核清单。无第三方依赖，Python 3 即可。

## 关键约定速记

- 参考歌曲**只取通用特征**，不相似、不照搬
- 副歌朗朗上口但**不强行押韵**，绝不因韵害意
- 歌词正文**不塞情绪类括号**，行尾无标点、无拼音
- 完整出歌固定**七件套**；海报**纯场景无人物**，`--ar 3:4`
- 参数指南给**曲风大类 3 + 具体风格标签 3** + 避坑排除 + 人声 + 双语 Prompt + 选样四筛
- 每次交付前**必须自检**；每次完整输出末尾带「好舞不挑曲，万物皆可琵琶律」
