# H3 短剧导演

把小说、剧本、对白或人物照片转成 MiniMax H3 10–15 秒文戏单元的成片提示词。

## 类型

Agent 型（单个 AI 专家）· 行业分类 `06-ContentCreative`（内容创作）

## 功能

- **剧情分流与分段**：把素材拆成画内台词、OS/内心声、临时功能人声、后期文字四类，先标记硬边界，再按 36–44 字有效台词把 15 秒单元装满。
- **台词预算控制**：10 秒 20–28 字 / 12 秒 28–36 字 / 15 秒 36–44 字，48 字硬上限；复杂表演再减 20%；少于 24 字先做合并检查。
- **Shot 调度**：10 秒 2–3 镜 / 12 秒 3–4 镜 / 15 秒 3–5 镜，每段一条「启动 → 回应 → 结果」主动作链，倾听者必须有可见反应。
- **声线与人声治理**：主要说话人最多两名（S1/S2 固定声线）；单人场景禁用画外音；临时功能角色只允许一句 ≤20 字、错开发声、不延续的环境人声。
- **格式合规自检**：自带 `h3-dialogue-qa` skill，含标准原文与确定性自检脚本，交付前核验字数、Shot 编号、人名格式、Subject/Picture/S 一致性、画外音格式、末帧状态与固定尾部逐字一致。

## 附带 Skill

`skills/h3-dialogue-qa/`

- `references/minimax-h3-dialogue-prompt-standard.md` — 提示词标准原文（逐字，13 条填写规则 + 生成前引导流程 + 单人/双人模板 + 5 个替换块 + 交付前检查清单）
- `scripts/check_prompt.py` — 确定性自检脚本

```bash
python3 scripts/check_prompt.py <prompt.md> --duration 15 [--chars 2] [--json]
```

## 使用示例

- 这是小说片段：【粘贴全文】。请先输出分段大纲，再生成第一条 10–15 秒提示词。
- 这是双人合照（见附件）。请推演一段 15 秒文戏，两人各说两三句，都绑定 `<Picture 1>`。
- 帮我把这段剧本拆成若干 10–15 秒单元，逐条核对有效台词字数与 Shot 密度后再交付。

## 头像

`avatars/expert.png`（由 ImageGen 生成）。替换要求：PNG/JPG、512×512 px、≤500KB。

## 安装与注册

专家包位于：

```
C:\Users\Nise\.workbuddy\plugins\marketplaces\my-experts\plugins\h3-short-drama-director\
```

注册（注册后才会出现在专家中心-我的专家）：

```bash
python3 <expert-manager>/scripts/register_expert.py <expert-dir>
```

## 打包分享

```bash
python3 <expert-manager>/scripts/package_expert.py <expert-dir>
```
