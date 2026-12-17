#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
H3 文戏提示词自检脚本 (确定性，不依赖模型判断)

用法:
    python3 check_prompt.py unit.md [--duration 15] [--chars 2] [--json]
    cat unit.txt | python3 check_prompt.py - --duration 12

检查项:
    1. 角色块 Subject 连续编号、人名符合 Xiao Chen 格式、Picture 绑定合法
    2. 场景 Subject 编号 = 人数 + 1
    3. 人物站位段位置（角色块之后、[Shot 1] 之前）与结尾"画面无可读文字。"
    4. 每个 [Shot N] 独占一行、连续编号
    5. says: 独立一行、subject 与 S 编号一致、紧接 <d>[Chinese]...</d>
    6. 单片段时长硬上限 10 秒、有效台词字数与时长预算
    7. 单人场景禁止画外音；画外音三行格式
    8. 临时环境人声单句、≤20 字、不占用 S1/S2
    9. 末帧状态、背景音乐、字幕文字
   10. 固定尾部逐字一致
"""

import argparse
import json
import re
import sys
import unicodedata

TAIL_MULTI = (
    "【禁止项】\n\n文字/UI/水印/Logo/角标/可读文字/真实UI\n\n【强制声明】\n\n"
    "无背景音乐,仅保留环境音与人声和音效;画面禁字幕/文字/水印/Logo;"
    "禁止可读文字(指画面字幕文字,不含人声台词)"
)
TAIL_SINGLE = TAIL_MULTI.replace(
    "可读文字/真实UI\n", "可读文字/真实UI/non_diegetic_music: N/A\n", 1
)

MAX_DURATION = 10
BUDGET = {MAX_DURATION: (20, 28, 2, 3)}
HARD_LEN = 34
CJK = "\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff"
NAME_RE = re.compile(r"^[A-Z][A-Za-z'’.\-]*(?: [A-Z][A-Za-z'’.\-]*)*$")
ROLE_RE = re.compile(r"^<Subject(\d+)>(.*?)是<Picture (\d+)>(.*)$")
SCENE_RE = re.compile(r"^<Subject (\d+)>是(.+?)场景。\s*$")
SHOT_RE = re.compile(r"^\[Shot (\d+)\]\s*$")
SAYS_RE = re.compile(r"^<Subject (\d+)> \(S(\d+)\) says:\s*$")
CHINESE_RE = re.compile(r"^<d>\[Chinese\](.*)</d>\s*$")
AMBIENT_RE = re.compile(r"环境中一名(.+?)低声说：“(.+?)。”")
DUR_LABEL_RE = re.compile(r"｜\s*(\d+)\s*秒")

import os
import sys as _sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def effective_chars(text):
    """有效台词字数：汉字 + 字母 + 数字（不含标点、标签、空格）。"""
    t = text.replace("[Chinese]", "")
    t = unicodedata.normalize("NFKC", t)
    return len(re.findall(r"[A-Za-z0-9" + CJK + r"]", t))


class Report:
    def __init__(self):
        self.items = []

    def add(self, level, code, msg):
        self.items.append({"level": level, "code": code, "msg": msg})

    def err(self, code, msg):
        self.add("error", code, msg)

    def warn(self, code, msg):
        self.add("warn", code, msg)

    def ok(self, code, msg):
        self.add("ok", code, msg)

    @property
    def errors(self):
        return [i for i in self.items if i["level"] == "error"]

    @property
    def warns(self):
        return [i for i in self.items if i["level"] == "warn"]


def analyze(text, duration=None, people=None):
    rep = Report()
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    body = text.strip()

    # ---------- 固定尾部 ----------
    tail = None
    if body.endswith(TAIL_MULTI):
        tail = "multi"
    elif body.endswith(TAIL_SINGLE):
        tail = "single"
    if tail is None:
        rep.err("TAIL", "固定尾部缺失或与标准不一致，必须逐字复制【禁止项】/【强制声明】。")
    else:
        rep.ok("TAIL", "固定尾部逐字一致（%s 版）。" % ("单人" if tail == "single" else "多人"))

    body_end = len(lines)
    for i in range(len(lines) - 1, -1, -1):
        if lines[i].strip() == "【强制声明】":
            body_end = i - 1
            break
    core = lines[:body_end]

    # ---------- 角色块 ----------
    roles = []
    role_line_idx = []
    for i, ln in enumerate(core):
        m = ROLE_RE.match(ln)
        if m:
            roles.append((int(m.group(1)), m.group(2).strip(), int(m.group(3))))
            role_line_idx.append(i)
    if not roles:
        rep.err("ROLE", "没有解析到角色块（应形如 <Subject1>Xiao Chen是<Picture 1>...）。")
    for n, name, pic in roles:
        if not NAME_RE.match(name):
            rep.err("NAME", "人名「%s」不符合 Xiao Chen 格式（英文、每音节首字母大写、半角空格）。" % name)
    order = [r[0] for r in roles]
    if order != list(range(1, len(roles) + 1)):
        rep.err("ROLE", "角色块 Subject 编号必须从 1 连续编号，当前为 %s。" % order)
    if len(roles) > 2:
        rep.err("ROLE", "主要说话人最多两名，当前 %d 个角色块。" % len(roles))
    if people is None:
        people = len(roles)
    elif people != len(roles):
        rep.warn("ROLE", "指定的在场人数 %d 与角色块数量 %d 不一致。" % (people, len(roles)))

    pics = sorted(set(r[2] for r in roles))
    if people >= 2 and pics == [1]:
        rep.ok("PIC", "双人同图：两名角色都绑定 <Picture 1>。")
        if re.search(r"<Picture 2>", body):
            rep.err("PIC", "双人同图模式下出现了 <Picture 2>，同一张双人图不得虚构 Picture2。")
    elif people >= 2 and pics == [1, 2]:
        rep.ok("PIC", "双人独立参考图：分别绑定 <Picture 1> / <Picture 2>。")
    elif people == 1 and pics == [1]:
        rep.ok("PIC", "单人场景绑定 <Picture 1>。")
    elif pics:
        rep.warn("PIC", "Picture 绑定为 %s，请确认符合标准第五、六节。" % pics)

    # ---------- 场景 Subject ----------
    scene_idx = None
    for i, ln in enumerate(core):
        m = SCENE_RE.match(ln)
        if m:
            scene_idx = i
            no = int(m.group(1))
            if no != people + 1:
                rep.err("SCENE", "场景 Subject 应为 <Subject %d>（人数 %d + 1），当前为 <Subject %d>。"
                        % (people + 1, people, no))
            else:
                rep.ok("SCENE", "场景 Subject 编号正确（<Subject %d>）。" % no)
            break
    if scene_idx is None:
        rep.err("SCENE", "缺少场景行（应形如 <Subject 3>是[场景名称]场景。）。")

    # ---------- 人物站位段 ----------
    block_idx = None
    for i, ln in enumerate(core):
        if ln.startswith("人物站位："):
            block_idx = i
            break
    first_shot = next((i for i, ln in enumerate(core) if SHOT_RE.match(ln)), None)
    if block_idx is None:
        rep.err("BLOCK", "缺少以「人物站位：」开头的站位段。")
    else:
        if role_line_idx and block_idx < min(role_line_idx):
            rep.err("BLOCK", "人物站位段必须位于角色与声线块之后。")
        if first_shot is not None and block_idx >= first_shot:
            rep.err("BLOCK", "人物站位段必须位于 [Shot 1] 之前。")
        if "画面无可读文字" not in "\n".join(core[block_idx:block_idx + 4]):
            rep.warn("BLOCK", "站位段结尾建议写明「画面无可读文字。」")

    # ---------- Shot 编号 ----------
    shots = []
    for i, ln in enumerate(core):
        m = SHOT_RE.match(ln)
        if m:
            shots.append((i, int(m.group(1))))
        elif "[Shot" in ln and not SHOT_RE.match(ln):
            rep.err("SHOT", "第 %d 行出现非独立成行的 Shot 标记：%s" % (i + 1, ln.strip()[:40]))
    nums = [s[1] for s in shots]
    if nums != list(range(1, len(nums) + 1)):
        rep.err("SHOT", "[Shot N] 必须独占一行并从 1 连续编号，当前为 %s。" % nums)
    else:
        d = duration or 0
        if d in BUDGET:
            smin, smax = BUDGET[d][2], BUDGET[d][3]
            if not (smin <= len(nums) <= smax):
                rep.warn("SHOT", "%d 秒建议 %d–%d 个 Shot，当前 %d 个。" % (d, smin, smax, len(nums)))
            else:
                rep.ok("SHOT", "Shot 数量与 %d 秒匹配（%d 个）。" % (d, len(nums)))
        else:
            rep.ok("SHOT", "[Shot N] 独占一行、连续编号（%d 个）。" % len(nums))

    # ---------- 台词 ----------
    total = 0
    dlg_count = 0
    for i, ln in enumerate(core):
        if "says" in ln and not SAYS_RE.match(ln):
            rep.err("SAYS", "第 %d 行 says 格式错误，必须严格为 <Subject N> (SN) says: —— %s"
                    % (i + 1, ln.strip()[:40]))
            continue
        m = SAYS_RE.match(ln)
        if not m:
            continue
        dlg_count += 1
        sub, sno = int(m.group(1)), int(m.group(2))
        nxt = core[i + 1] if i + 1 < len(core) else ""
        cm = CHINESE_RE.match(nxt)
        if not cm:
            rep.err("D", "第 %d 行 says: 之后必须紧接换行 + <d>[Chinese]台词</d>。" % (i + 1))
            continue
        if sub != sno:
            rep.err("SAYS", "第 %d 行 Subject 与 S 编号不一致：Subject %d / S%d。" % (i + 1, sub, sno))
        if sub > len(roles):
            rep.err("SAYS", "第 %d 行说话人 S%d 不存在对应角色块。" % (i + 1, sub))
        text_line = cm.group(1)
        n = effective_chars(text_line)
        total += n
        prev = core[i - 1].strip() if i > 0 else ""
        if prev == "画外音":
            if people < 2:
                rep.err("OS", "第 %d 行：单人场景禁止画外音，请改为画内低声自语。" % (i - 1))
            else:
                rep.ok("OS", "画外音来自已绑定角色 S%d，格式为固定三行。第 %d 行" % (sno, i - 1))
        if not text_line.strip():
            rep.err("DLG", "第 %d 行台词为空。" % (i + 2))

    if dlg_count == 0:
        rep.err("DLG", "没有任何台词块。")

    # ---------- 时长与字数 ----------
    if duration is None:
        for i, ln in enumerate(core):
            m = DUR_LABEL_RE.search(ln)
            if m:
                duration = int(m.group(1))
                break
    if duration is None:
        rep.warn("DUR", "未能确定单元时长，请用 --duration 指定 10。")
    elif duration > MAX_DURATION:
        rep.err("DUR", "单个片段时长不得超过 %d 秒，当前 %d 秒：必须重新切分，不得靠加快语速通过。"
                % (MAX_DURATION, duration))
    else:
        if duration < MAX_DURATION:
            rep.warn("DUR", "单元时长 %d 秒为非标准时长，台词与 Shot 预算仍按 %d 秒档校验。"
                     % (duration, MAX_DURATION))
        lo, hi = BUDGET[MAX_DURATION][0], BUDGET[MAX_DURATION][1]
        rep.ok("DUR", "单元时长 %d 秒（硬上限 %d 秒），有效台词 %d 字。" % (duration, MAX_DURATION, total))
        if total > HARD_LEN:
            rep.err("LEN", "有效台词 %d 字，超过 10 秒物理上限 %d 字，必须切分。" % (total, HARD_LEN))
        elif total > hi:
            rep.warn("LEN", "有效台词 %d 字，超出建议区间 %d–%d 字，应在关系转折处切分。"
                     % (total, lo, hi))
        elif total < lo:
            rep.warn("LEN", "有效台词 %d 字，低于建议下限 %d 字。" % (total, lo))
        else:
            rep.ok("LEN", "有效台词 %d 字落在建议区间 %d–%d 字内。" % (total, lo, hi))
        if total < 20:
            rep.warn("LEN", "有效台词少于 20 字，请先做相邻合并检查；仅强动作/长停顿/悬念揭示可独立成段。")

    # ---------- 环境人声 ----------
    amb = AMBIENT_RE.findall(body)
    if len(amb) > 1:
        rep.err("AMB", "同一单元出现 %d 处临时环境人声，只允许一次且不得延续。" % len(amb))
    for who, say in amb:
        n = effective_chars(say)
        if n > 20:
            rep.err("AMB", "临时环境人声 %d 字（“%s”），超过 20 字上限，应改为正式绑定角色。" % (n, say))
        else:
            rep.ok("AMB", "临时环境人声 %d 字，符合单句 ≤20 字要求。" % n)

    # ---------- 末帧 ----------
    if shots:
        last_start = shots[-1][0]
        last_block = "\n".join(core[last_start:])
        if "末帧" not in last_block:
            rep.warn("LAST", "最后一个 Shot 建议写明末帧状态（人物位置、姿态、视线、接触关系、道具）。")

    # ---------- 违禁词 ----------
    tail_start = next((i for i, ln in enumerate(core) if ln.strip() == "【禁止项】"), len(core))
    for i, ln in enumerate(core[:tail_start]):
        if re.search(r"背景音乐|BGM|bgm", ln):
            rep.err("MUSIC", "第 %d 行出现背景音乐描述，全文不得出现背景音乐。" % (i + 1))
        if re.search(r"字幕|水印|Logo|logo|角标", ln):
            rep.warn("TEXT", "第 %d 行提到字幕/水印/Logo，注意不要让它进入生成画面。" % (i + 1))

    return rep, {"duration": duration, "people": people, "shots": len(nums),
                 "dialogues": dlg_count, "effective_chars": total, "tail": tail}


def render(rep, meta):
    icon = {"error": "✗ ERROR", "warn": "△ WARN ", "ok": "✓ OK   "}
    out = []
    out.append("=" * 62)
    out.append("H3 文戏提示词自检")
    out.append("=" * 62)
    for it in rep.items:
        out.append("%s [%s] %s" % (icon[it["level"]], it["code"], it["msg"]))
    out.append("-" * 62)
    out.append("单元: %s秒 | 人物: %s | Shot: %s | 台词块: %s | 有效台词: %s 字"
               % (meta["duration"], meta["people"], meta["shots"], meta["dialogues"],
                  meta["effective_chars"]))
    out.append("结果: %d 个错误, %d 个提醒" % (len(rep.errors), len(rep.warns)))
    out.append("=" * 62)
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description="MiniMax H3 文戏提示词自检")
    ap.add_argument("path", help="提示词文件路径，或 - 表示从标准输入读取")
    ap.add_argument("--duration", type=int, help="单元时长（标准 10，硬上限 10）；省略时自动读取 ## P01｜10秒｜ 标签")
    ap.add_argument("--chars", type=int, dest="people", help="在场人数（默认按角色块自动识别）")
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    args = ap.parse_args()

    if args.path == "-":
        text = sys.stdin.read()
    else:
        with open(args.path, "r", encoding="utf-8-sig") as f:
            text = f.read()

    rep, meta = analyze(text, duration=args.duration, people=args.people)
    if args.json:
        print(json.dumps({"meta": meta, "items": rep.items,
                          "errors": len(rep.errors), "warns": len(rep.warns)},
                         ensure_ascii=False, indent=2))
    else:
        print(render(rep, meta))
    return 1 if rep.errors else 0


if __name__ == "__main__":
    sys.exit(main())
