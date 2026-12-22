#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AI 歌词机械自检器（纯 Python 标准库，便携双击可用）。

用法:
    python lyric_check.py 歌词.txt [另一个.txt ...]
    python lyric_check.py --demo

只做机械检查与提醒，不能替代人工跟唱与审校。
"""

import os
import re
import sys
from collections import defaultdict

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

SECTION_RE = re.compile(r"^\s*\[([^\]]+)\]\s*$")
PUNCT_RE = re.compile(r"[。！？，、；：!?,;:]$")
BRACKET_RE = re.compile(r"[（(]([^）)]*)[）)]")
PINYIN_HINT = re.compile(r"[a-zA-Z]{2,}|[āáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü]", re.I)
EMOTION_WORDS = [
    "笑", "轻声", "叹息", "哽咽", "自嘲", "温柔", "压抑", "嘶吼",
    "哭腔", "情绪", "语气", "表演", "带一点", "收平", "上行", "下行",
    "自言自语", "淡淡", "苦笑", "微笑", "咬字", "气声",
]
CHENCI = ["无论如何", "其实我都懂", "后来我才知道", "终于明白", "撕心裂肺", "地老天荒", "海枯石烂"]
CLICHE_OPEN = ("嗯——", "嗯--", "嗯…", "嗯...")


def han_len(text):
    return len(re.findall(r"[\u4e00-\u9fff]", text))


def last_han(text):
    chars = re.findall(r"[\u4e00-\u9fff]", text)
    return chars[-1] if chars else ""


def check_text(text, name="stdin"):
    issues = []
    sections = defaultdict(list)
    current = "全文"

    for lineno, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line:
            continue
        m = SECTION_RE.match(line)
        if m:
            current = m.group(1)
            continue
        if line.startswith("#") or line.startswith("**") or line.startswith(">") or line.startswith("- "):
            continue  # 跳过标题、备注、提示词块

        sections[current].append((lineno, line))

        if PUNCT_RE.search(line):
            issues.append(("FAIL", lineno, "句尾标点", line))
        for b in BRACKET_RE.findall(line):
            if PINYIN_HINT.search(b) and not re.search(r"[Ss]uno|[Uu]dio|[Bb]PM|R&B|Verse|Chorus|Intro|Outro", b):
                issues.append(("FAIL", lineno, "疑似括号拼音残留", line))
            elif any(w in b for w in EMOTION_WORDS):
                issues.append(("WARN", lineno, "正文含情绪/演绎括号（应移到创作备注）", line))
            elif not re.search(r"必唱|画外音|旁白|音效|和声|群喊|对白|TTS|角色|男|女|太监|皇上", b):
                issues.append(("WARN", lineno, "功能性括号须写清主语与必唱标注", line))
        if han_len(line) > 14:
            issues.append(("WARN", lineno, "单句偏长（>14 汉字，AI 等分拍易挤拍）", line))
        for w in CHENCI:
            if w in line:
                issues.append(("WARN", lineno, "疑似陈词套话：" + w, line))

    first = next(iter(sections.values()), [])
    if first and any(first[0][1].startswith(p) for p in CLICHE_OPEN):
        issues.append(("WARN", first[0][0], "开场与同批常见模板撞车（如反复'嗯——'）", first[0][1]))

    # 同段字数波动与句尾韵字
    for sec, lines in sections.items():
        if len(lines) < 2:
            continue
        lens = [han_len(l) for _, l in lines]
        if max(lens) - min(lens) > 6:
            issues.append(("WARN", lines[0][0], f"[{sec}] 段内句长波动过大（{min(lens)}–{max(lens)} 字）", ""))
        tails = [last_han(l) for _, l in lines]
        counts = defaultdict(int)
        for t in tails:
            if t:
                counts[t] += 1
        repeated = [f"{k}×{v}" for k, v in counts.items() if v > 1]
        print(f"  [{sec}] {len(lines)} 句 | 字数 {min(lens)}-{max(lens)} | 句尾字: {' '.join(tails)}"
              + (f" | 重复收尾: {', '.join(repeated)}" if repeated else ""))

    print(f"\n=== {name} 检查结果 ===")
    if not issues:
        print("未发现机械问题（仍需人工跟唱与逐项审校）。")
    else:
        n_fail = sum(1 for lv, *_ in issues if lv == "FAIL")
        n_warn = sum(1 for lv, *_ in issues if lv == "WARN")
        print(f"FAIL {n_fail} 项 / WARN {n_warn} 项")
        for lv, lineno, kind, line in issues:
            print(f"  [{lv}] 第{lineno}行 {kind}: {line[:80]}")

    print("\n=== 交付前人工复核（不可省略）===")
    for i, item in enumerate([
        "朗读是否像人话、跟唱是否拗口、换气是否够",
        "关键词是否落在旋律重音上；副歌是否有能被记住的一句",
        "主韵/换韵/豁免位是否有账目；是否因韵害意、强行押韵",
        "视角、性别、角色标签、音效主语是否全曲统一且逻辑闭合",
        "标题三候选与正文是否有锚点；brief/参数指南/海报是否一致",
        "主创说/站内笔记/粉丝说引用歌词是否逐字对齐",
        "参考歌曲是否只取通用特征、无抄袭与自家批内撞车",
        "参数指南：曲风大类3+风格标签3+避坑排除+人声+双语Prompt+四筛/五筛",
        "海报提示词：纯场景无人物、--ar 3:4",
        "末尾固定口号：好舞不挑曲，万物皆可琵琶律",
    ], 1):
        print(f"  {i}. {item}")
    return issues


def main():
    args = sys.argv[1:]
    if not args or "--demo" in args:
        demo = """[Intro]
嗯——月光慢慢追

[Verse 1]
玻璃窗映出我 没说完的灰。
便利店的灯 还亮着余味（自嘲地笑）
"""
        print("（演示模式：未传歌词文件，用内置示例）\n")
        check_text(demo, "demo")
        return 0

    for path in args:
        if not os.path.isfile(path):
            print(f"找不到文件：{path}")
            continue
        with open(path, "r", encoding="utf-8-sig", errors="replace") as f:
            check_text(f.read(), path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
