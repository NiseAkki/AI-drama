# 分镜时间轴 / EDL 规范（h3-edl/v1）

> 新建 2026-12-17。用于解决「插入空镜/特写要切『全新段落』，而切换会打断主链『接续前段』、导致跨镜人物形象不一致」的结构性矛盾。
> 机器可读时间轴：`AI短剧项目/timeline.json`；驱动工具：`h3_timeline.py`；执行器：`h3_shot.py`；拼接节点：ComfyUI `6160 / AmiaomiaoH3_H3LongBuilderV3`。

## 一、术语与核心思想

**EDL（Edit Decision List，剪辑决策表）／分镜时间轴**：把「生成顺序」与「成片顺序」彻底分离的一张表。它同时是节奏设计表、生成调度表和剪辑指令表。

- **主链轨 `main`**：全部是带人物、带台词的主要内容镜。镜1 = `new_draft` 链首，其后一律 `continue_draft`，父卡**只从主链前一镜的 takeA clip_id 取**。
- **插入轨 `insert`**：空镜、静物、无对白动作特写。一律 `new_draft` 独立生成，**不进主链父卡链**。
- **成片顺序 `final_order`**：主链与插入轨按节奏交错后的 cue id 序列，也是拼接节点的 `clip_order`。

一句话：**主链不断链，插入镜旁路生成，剪辑阶段才合流。** 插入镜即使与基准卡有细微外观差异（空镜无人物、特写只有局部），也不会污染主链的跨镜一致性；这正是「切全新段落导致人物形象不一致」的根治办法。

## 二、时间轴数据结构（`timeline.json`）

| 字段 | 含义 |
|---|---|
| `schema` / `version` | `h3-edl/v1`；剧版本标识 |
| `tracks.main` / `tracks.insert` | 两轨的 `stage` 与 `parent_rule` |
| `pacing_rules` | 节奏硬规则（见 §三） |
| `cues[]` | 每个 cue：`id`、`shot_id`（契约目录）、`track`、`kind`、`duration`、`after`（插在哪个 cue 之后）、`dialogue`/`content`、`rhythm_role`、`stage`、`clip_id`（生成后回填）、`status` |
| `final_order` | 成片顺序 = 拼接顺序 |
| `generation_order` | `phase_1_main` → `phase_2_insert`，见 §四 |
| `stitch` | 6160 节点参数与交付路径 |

`status` 取值：`reuse`（已有合规成片且父链干净）、`regenerate`（父链被插入镜污染，需按新主链重跑）、`pending`（尚未生成）、`accepted`（新生成并通过审计）。

## 三、节奏设计规则（决定插在哪、插几个、插什么）

`pacing_rules` 的判定由 `h3_timeline.py plan` 自动计算并打印（**连续台词计数已感知 `intra_shot_breath`**，见 §五之二）：

1. **连续台词镜 ≤ 2**、**连续台词时长 ≤ 14s**：超限即在其间插入一个静默 cue。
2. **静默占比 ≥ 20%**：插入轨总时长 / 全片时长。
3. **插入镜时长 4–5s**（官方 API 下限 4s，4–15 整数秒）、**不与插入镜相邻**、**同类插入镜内容不重复**；全片 ≤60s。
4. **动作峰值之后**插「近距细节特写」（降速、把动能收进布料/草叶）；**情绪峰值之前**插「环境空镜」（留白，让轻声台词有落点）；**情绪峰值之后**插「余韵空镜」再收束。

### 时长与静默口径修订（2026-12-17，用户批准）

- **总时长**：用户口径「为了满足剧情演出质量，可以放宽整体时长的要求」——`pacing_rules.max_total_seconds` 由 60s 放宽到 **90s**，配置文件为准；单镜仍受官方 API 4–15 整数秒限制。放宽只针对总时长上限，**不得**用来增加插入镜数量、放宽台词密度或静默占比；多出的时长应给主链剧情演出（新增无对白动作镜／给转折独立一拍）。
- **静默口径**：`plan` 中 `silent` 改为「画面里没有台词的时间」＝插入轨 ＋ 主链 `kind != dialogue` 的无对白动作镜，`min_silence_ratio` 仍为 0.2。理由：长片若只算插入轨，会被逼着靠加空镜凑 20% 静默占比，与《插入镜适配性规范》v3「留白优先镜内呼吸、插入镜只落在 boundary」冲突；无对白动作镜本身即留白。
- 以上第 3 条「全片 ≤60s」与第 2 条「插入轨总时长 / 全片时长」为旧版历史口径，现行实现以本节修订与 `timeline.json.pacing_rules` 为准。

### 本剧节奏诊断（旧 8 镜 → 新 EDL）

| 问题 | 旧版 | EDL 处理 |
|---|---|---|
| 前段台词过密 | M1+M2+M3 连续 19s 台词无静默 | M2 后插 `I1` 4s 静物空镜，最长连续台词段降到 13s |
| 追跑峰值后无缓冲 | 直接接 4s 特写（已有） | 保留 `I2` 4s 膝高特写，类型改为 `new_draft` |
| 破防前无留白 | 已有 4s 空镜但用 `continue_draft` 生成 | 保留 `I3` 4s 空镜，改 `new_draft` |
| 破防→收束连着说 | M5 8s＋M6 6s＝14s 连续台词 | M5 后插 `I4` 4s 仰角树冠空镜作余韵 |

新 EDL：**10 个 cue / 56s**，台词镜 6 个（40s）、静默插入 4 个（16s，占 28.6%），连续台词镜最多 2 个，最长台词段 13s。

**插入镜内容分工**（均由 `SUBJ_EMPTY`/`SUBJ_SILENT` ＋ `MUSIC_EMPTY` ＋纯环境音清单落笔，过 `h3_prompt_lint.py` L1–L6）：
- `I1` 静物空镜：草尖＋小白野花被风压低、叶影滑过（第一处呼吸）
- `I2` 动作特写：膝高短围裙下摆＋吊带袜＋一只手拨野花，脸/胸/上身不入画
- `I3` 环境空镜：草浪、蒲公英、叶影与老树干
- `I4` 余韵空镜：仰角树冠与天光、叶隙光斑、飘过几粒蒲公英

## 四、生成流程（对应用户口径 b）

```
phase_1_main   M1 → M2 → M3 → M4 → M5 → M6
               new_draft, 其余 continue_draft（父卡＝主链前一 cue 的 takeA clip）
               每镜 take A → 立即 take B → 自动逐项 vs 冻结基准卡 → 不合规 fail/改词/重跑
phase_2_insert I1 → I2 → I3 → I4
               全部 new_draft，逐个独立生成；每镜同样一采后立即二采
```

- `h3_shot.py` 检测到 `timeline.json` 时：`continue_draft` 的父卡改由 **EDL 主链前驱**解析（不再用 `shot编号-1`），插入轨 cue 的默认档位改 `new_draft`；`--stage` 仍可覆盖。
- 主链已有合规成片但父卡经过插入镜的（`status=regenerate`），按闭环先 `fail` 递增版本、快照旧 prompt，再重跑。
- 生成完成后把每个 cue 的 `clip_id` 回填进 `timeline.json`（来自对应 `shots/shot_NN/state.json` 的 `takeA.clip_id`）。

## 五、剪辑流程（对应用户口径 c）

使用 ComfyUI 现有节点 **`6160 / AmiaomiaoH3_H3LongBuilderV3`（H3 长视频拼接 V3）**，它是无连线输出节点，直接写 `output/h3_long/<项目>/<output_name>`。关键参数：

| 参数 | 取法 |
|---|---|
| `clip_order` | `final_order` → 各 cue 的 `clip_id`，逗号分隔；节点按此顺序播放 |
| `exclude_clips` | clip bin 索引里**不在** final_order 的所有 clip_id，逗号分隔。⚠️ 必须写全：节点会把 clip_order 未列出的卡片按镜头序号**补在后面**，不排除就会混入旧剧/失败版卡片 |
| `variant_policy` | `仅二采`（全片统一 704×1280，避免一采/二采混分辨率触发重编码） |
| `join_mode` | `auto（参数一致无损直拷，否则重编码）` |
| `asset_kind` | `dual`（H3 双采 Saver 卡片） |
| `fps` / `playback_speed` | `24.0` / `1.0x` |
| `output_name` | 由 `timeline.json.stitch.output_name` 指定 |

`h3_timeline.py stitch` 构造只含 6160 的最小 API prompt 提交 `/prompt`，轮询 `/history`，成功后把成片回抄到 `stitch.deliver_to`，并落一份拼接报告（镜序、每段时长、实测总时长、拼接方式）。

> 兜底：若 ComfyUI 不在线或 6160 提交失败，可用 ffmpeg concat demuxer 按 `final_order` 直接拼接同规格 `takes/*_takeB_*.mp4`；但优先走 6160，因为它同时给出逐段参数审计与报告。

## 五之二、叙事适配性优先于节奏数值（2026-12-17 补充）

本规范 §三的 `pacing_rules` 只回答「插几个、插多长」，**不回答「该不该插」**。EDL v1 九项节奏校验全 PASS，成片仍有大量违和处（视点离场、动作链被切断、破防情绪无承接、空镜功能重复），根因是插入点由数值倒推、剧本阶段未声明可切点。

新增配套规范 **《插入镜适配性规范_剧本与空镜交互.md》v1** 与 `timeline.json.narrative_fit`：
- 剧本阶段为每个主链 cue 声明 `cut_class`（`boundary` / `soft` / `no_cut`）与 `pov_state`；插入 cue 声明 `insert_motif`、`inherits_motion_from`、`functional_role`、`visual_theme`。
- `h3_timeline.py plan` 增加「叙事适配校验」区块，FAIL 计入返回码。**设计顺序：适配性 → 节奏 → 生成 → 拼接**。
- 现行郊外嬉戏 EDL（4 个插入镜）作为反例样本保留，`plan` 适配结论为 `FAIL（0/4 适格）`，等用户决定重排／改写／仅立规范。

## 五之三、场景离场：插入镜不拍主链场景（2026-12-17 二轮补充，强制）

双轨本是为「防止连续输出导致人物形象不一致」：主链 `continue_draft` 继承末帧，插入轨 `new_draft` 旁路生成。但这也意味着**两轨画面天然不同源**。若插入镜复用主链场景（同一段 `SCENE`／`ANCHOR`、同一套道具与背景锚），H3 的文字重建必然在道具数量、椅子位置、光斑、构图、笔触密度上漂移；剪到一起后观众启动「连续性阅读」，把差异读成穿帮。花园下午茶 EDL v1 的 I1（开场桌面空镜）与 I2（低机位杯沿＋挞）都踩了这个坑，节奏与适配校验却全 PASS。

**规则（对齐《插入镜适配性规范_剧本与空镜交互.md》v2 §二之二）**

- 插入镜与主链的**内容重合度越少越好，最好拍新的东西**；只共享风格契约（AGI CG 厚涂／2700K／9:16／24fps／无 BGM／无对白／无文字），不共享可辨识场景锚点。
- `scene_domain` 三选一：`off_scene_landscape`（同一世界的别处景色）／`associated_object`（与场景相关但主链从未出现的物件）／`body_detail`（身体部位放大，背景溶成光斑）。
- 每个插入 cue 必写 `departs_from`、`link_to_scene`、`new_elements`；后者须出现在该镜 prompt 且不在任一主链 prompt 中（≥ `min_new_elements` 项）。
- `h3_timeline.py plan` 第三层校验 `departure_checks`：读 `narrative_fit.scene_departure.main_chain_anchor_terms`（本剧 13 条，从主链 `SCENE`／`ANCHOR` 抽取），插入镜 prompt 命中任一短语即 FAIL；`body_detail` 另须含背景离场句。打印「全片内容重合度」，目标 **0%**，FAIL 计入返回码。
- 硬禁：`new_draft` 插入镜引用主链 `SCENE`／`ANCHOR`／`ONE_PROP` 常量；写「the same pergola / the same table / the same cup」；插入镜出现主链已有道具的另一角度；「我」的手端着主链那只杯子（同场景＋身体局部双重比对）。
- 与 §一「插入镜即使与基准卡有细微外观差异也不会污染主链」不冲突：那条讲的是**人物形象一致性**，本条讲的是**场景细节一致性**；两者都靠「不共框、不共锚」解决。

设计顺序因此为：**剧本先声明 cut_point 与 scene_domain → 时间轴过适配性＋离场校验 → 再谈节奏数值 → 最后生成与拼接**。

## 五之四、主题明确・言之有物 + 推导层闸门（2026-12-17 三轮补充，强制）

**两条新口径**：① 插入镜虽不出现／很少出现主链画面内容，却**必须和主链内容息息相关**——零重合度是手段，不是目的；② 害羞／破防非必设，人物行为由剧情推导（`言行＝内核＋性格＋技法`，性格 B 甜软小狐狸型），当前剧「红茶煮得刚刚好」到下一镜突然害羞属无因由转折。

- **主题层**（《插入镜适配性规范》v3 §二之三）：每个插入 cue 必写单一 `thematic_anchor`、`theme_link`（∈ 主链 `story_elements`）、`narrative_payload`（剥掉氛围空词后仍有具体内容）、`readable_evidence`（≥2 项且逐项写进 prompt）。`h3_timeline.py plan` 第四层 `thematic_checks` 打印「主题关联度 N/M」，FAIL 计入返回码。
- **推导层**（《剧本设计方法论》§6、`h3_derive.py`）：每主链 cue 须有 `derivation`（`l2_context` 三字段＋`l3` 三问＋`specificity`）、`emotion_result`、`story_elements`；D1–D7 校验输入禁情绪词、三问齐全、角色特异性、情绪转变须有触发物＋回路、触发物前镜已埋或本镜首帧可见、技法不得先于推导、峰值镜不得标 `boundary`。由 plan 汇总报出。
- **现场审计结论**（如实报错，未改任何成片／prompt）：推导 FAIL 4 项 —— M2/M3 缺回路反馈（D4）、M4 情绪词进输入（D1）与峰值镜标 boundary（D7）；主题关联 1/2 —— I1 入园石径在主链 12 条叙事要素中无对应（跑题），I2 耳尖放大指向「耳尖泛粉」PASS。
- 顺序更新为：**人物推导长反应 → 剧本声明 cut_point／scene_domain／主题锚 → 时间轴过适配性＋离场＋主题＋推导校验 → 再谈节奏数值 → 最后生成与拼接**。

## 六、与既有规范的关系

- 不变：镜1 定标冻结、A1–A7 硬项、`h3_prompt_lint.py` L1–L6 内容闸门、每镜一采后立即二采、不合规自动 fail 改词重跑不降标、AGI CG 厚涂与服饰逐项写实口径。
- 新增：生成顺序与成片顺序分离；插入轨固定 `new_draft`；主链父卡由 EDL 解析；成片由 EDL 驱动 6160 拼接。
- 一致性比对：主链镜仍逐项 vs `基准特征卡_shot01.md`；插入镜只比对「无人物/无对白、画风 L6、动镜连续、无文字无 BGM」，**不拿插入镜的外观去修主链**，这正是旁路的意义。
