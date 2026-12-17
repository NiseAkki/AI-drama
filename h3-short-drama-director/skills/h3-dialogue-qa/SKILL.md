---
name: h3-dialogue-qa
description: "MiniMax H3 10-second dialogue-scene prompt toolkit: the verbatim prompt standard plus a deterministic self-check script. Hard rule: one unit must never exceed 10 seconds. Use when writing, reviewing or fixing H3 prompt units - validates the duration cap, effective dialogue length, shot count and numbering, name format, Subject/Picture/S consistency, off-screen voice rules, ambient one-off voice, last-frame state and the fixed forbidden-items tail."
description_en: "MiniMax H3 10s dialogue-scene prompt toolkit: verbatim standard plus a deterministic checker for the 10-second hard duration cap, word budget, shot density, naming, Subject/Picture/S consistency, off-screen voice rules and the fixed tail."
version: 1.1.0
author: Nise
level: personal
---

# H3 文戏提示词工具箱

本 skill 用于产出与复核 MiniMax H3 的 10 秒文戏提示词。**硬规则：单个片段（单元）时长不得超过 10 秒，不设 12 秒与 15 秒档。** 标准原文见 `references/minimax-h3-dialogue-prompt-standard.md`（逐字版本，含单人/双人/替换块模板与交付前检查清单）。本文件是可直接执行的浓缩操作版。

## 一、脚本自检（交付前必跑）

确定性脚本，不依赖模型判断，先跑再交付：

```bash
python3 scripts/check_prompt.py <prompt.md|txt> --duration 10
# 或从标准输入读取；--duration 可省略（能自动从 "## P01｜10秒｜段名" 标签识别）
# 单人/双人人数自动识别；也可用 --chars 2 强制指定
```

脚本输出：时长硬上限、字数预算、Shot 编号、人名格式、Subject/Picture/S 一致性、画外音格式、环境人声、末帧与固定尾部逐字比对。**存在 ERROR 时先改稿，再交付。时长标成 12 秒或 15 秒一律判 ERROR——超载只能切分，不接受"念快一点"。**

完整 skill 目录（相对路径以此为准）：
`~/.workbuddy/plugins/marketplaces/my-experts/plugins/h3-short-drama-director/skills/h3-dialogue-qa/`

## 二、预算与密度速查

| 单片段时长 | 建议台词 | 建议 Shot | 说明 |
|---|---:|---:|---|
| 10 秒（硬上限） | 20–28 字 | 2–3 个 | 唯一标准档位；装不下就切分，不降速塞词 |

- 有效台词只统计实际说出口的汉字、字母和数字，不统计人物标签、标点、动作和 Shot 说明。
- 10 秒档以约 24 字为常态容量，20–28 字为建议区间；28 字是建议上限，34 字是 10 秒的物理上限（判 ERROR）。
- 超过 28 字说明这段装不下，必须在关系转折或自然分句处切成新的 10 秒单元，不靠加快语速通过。
- 有迟疑、口吃、哽咽、爆发、长停顿、拥抱亲吻或复杂动作时，再减约 20%，落到 20–22 字。
- 少于 20 字时先做相邻合并检查：能并入相邻段、且合并后仍不超过 28 字就合并；只有强动作、长停顿或悬念揭示才允许独立成段。
- 10 秒只装一条「启动 → 回应 → 结果」动作链，通常一个中等动作，或两个互相衔接的小动作。

## 三、格式铁律

1. **单片段时长硬上限 10 秒**：任何单元都不得标注或生成 12 秒、15 秒；超载只能切分。
2. 人名 `Xiao Chen`：英文、每音节首字母大写、音节间一个半角空格。
3. 画内台词两行：`<Subject 1> (S1) says:` ＋ 换行 ＋ `<d>[Chinese]台词</d>`。
4. 画外音三行：`画外音` ＋ `<Subject N> (SN) says:` ＋ `<d>[Chinese]台词</d>`；`画外音` 不加冒号、人物名、"继续"或可见性解释；仅两人及以上已绑定人物在场时可用。
5. 单人场景只保留 S1，禁止画外音；OS/内心声改为画内低声自语。
6. 主要说话人最多两名；临时功能角色只允许一句 ≤20 字、错开发声、不延续的环境人声。
7. `<Subject N>是[场景名称]场景。` 中 N = 人数 + 1；角色块用 `<Subject1>`（无空格），台词与场景用 `<Subject 1>`（有空格）。
8. 每个 `[Shot N]` 独占一行、连续编号，内容从下一行开始。
9. 人物站位位于角色与声线块之后、`[Shot 1]` 之前，以"人物站位："开头，结尾"画面无可读文字。"。
10. 同图两人都绑 `<Picture 1>`，靠左右位置、发型、服装区分；独立参考图分别绑 `<Picture 1>` / `<Picture 2>`；同一张双人图不得虚构 `<Picture 2>`。
11. 【禁止项】【强制声明】逐字保留，全文不得出现背景音乐。

## 四、固定尾部

双人及多人（标准第十节）：

```text
【禁止项】

文字/UI/水印/Logo/角标/可读文字/真实UI

【强制声明】

无背景音乐,仅保留环境音与人声和音效;画面禁字幕/文字/水印/Logo;禁止可读文字(指画面字幕文字,不含人声台词)
```

单人场景（标准第四节）：

```text
【禁止项】

文字/UI/水印/Logo/角标/可读文字/真实UI/non_diegetic_music: N/A

【强制声明】

无背景音乐,仅保留环境音与人声和音效;画面禁字幕/文字/水印/Logo;禁止可读文字(指画面字幕文字,不含人声台词)
```

## 五、常用替换块

已绑定角色画外音（仅两人及以上场景）：

```text
[Shot N]
[倾听者、道具或环境镜头]。[画面中正在延续的动作或物理结果]。
画外音
<Subject 2> (S2) says:
<d>[Chinese][S2画外台词]</d>
```

一次性功能角色环境人声：

```text
[Shot N]
[主要角色、门口、走廊或环境镜头]。[主要动作继续运行]。环境中一名[临时角色身份]低声说：“[不超过20字的必要信息]。”
```

可爱轻喜剧 Shot 结构（用图片里已有的道具，10 秒只用 3 个 Shot）：

```text
[Shot 1]
[人物认真观察道具并作出一个小判断]：
<Subject 1> (S1) says:
<d>[Chinese][带一点自信或期待的台词]</d>

[Shot 2]
[人物轻轻尝试、触碰、打开、转动或移动道具]。[道具出现小意外或判断被证伪]。

[Shot 3]
[人物重新处理道具，用一句嘴硬或一本正经的台词收尾]：
<Subject 1> (S1) says:
<d>[Chinese][俏皮落点台词]</d>
```

拥抱与亲吻（仅用户明确要求、双方成年且关系允许时替换最后一个 Shot）：

```text
[Shot 3]
[主动方]先把手中的[包/杯子/手机/其他道具]放到[明确位置]或挂到[手臂位置]，随后通过[一步或连续可见移动]缩短两人之间的距离。[主动方]双臂环住[另一方的腰/后背]完成拥抱；[另一方]先出现由突然靠近触发的短暂反应，随后一只手环住[主动方]后背，另一只手扶住[肩侧/手臂]完成回抱。

两人从拥抱中抬眼，在近距离确认彼此反应；[一方]低头、[另一方]抬头或踮脚，双方共同靠近并短暂亲吻。亲吻结束后只分开很小的距离，保持[手臂和身体接触状态]。末帧写清[双方最终位置、额头或视线、手部落点以及道具最终位置]。
```

## 六、交付前检查清单

- [ ] 单元时长为 10 秒，绝不超过 10 秒。
- [ ] 有效台词 20–28 字；超过 28 字已切分，少于 20 字已完成相邻合并检查。
- [ ] Shot 2–3 个；只有一次关系变化和一条主动作链。
- [ ] Subject、Picture、S 编号一致；场景 Subject = 人数 + 1。
- [ ] 同一张双人图没有虚构 `<Picture 2>`。
- [ ] 人名全部符合 `Xiao Chen` 格式。
- [ ] 单人图只有 S1 且全文没有画外音；主要说话人不超过 S1/S2；环境人声符合单句、错开、不延续。
- [ ] 人物站位位于角色与声线块之后、`[Shot 1]` 之前。
- [ ] 每个 `[Shot N]` 独占一行并连续编号。
- [ ] 每条 `says:` 后立即换行接 `<d>[Chinese]……</d>`。
- [ ] 画外音只在两人及以上场景使用，只来自已绑定角色，使用固定三行格式。
- [ ] 人物移动、道具转移、拥抱和亲吻没有无过程跳变。
- [ ] 最后一个 Shot 写明人物、接触关系和道具末帧状态。
- [ ] 图片中的水印和可读文字没有进入生成画面。
- [ ] 固定尾部逐字一致，全文没有背景音乐描述。

## 七、版本记录

- 1.1.0：硬规则收紧为**单片段 ≤10 秒**，删除 12 秒 / 15 秒档；预算改为 20–28 字、Shot 2–3 个；自检脚本对 >10 秒直接报 ERROR。
- 1.0.0：初版，10–15 秒三档。

## 参考

- `references/minimax-h3-dialogue-prompt-standard.md` — 标准原文（逐字，13 条填写规则 + 单人/双人模板 + 替换块 + 交付前检查）
- `scripts/check_prompt.py` — 确定性自检脚本
