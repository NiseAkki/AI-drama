# ComfyUI 工作流联动：规范与流程（v1.3）

> 更新：2026-12-17 ｜ **v1.3**：新增 §10「EDL 分镜时间轴与成片拼接」——生成顺序与成片顺序分离，主链 `continue_draft` 不断链、插入轨 `new_draft` 旁路生成，成片由 6160 拼接节点按 `clip_order` 重排输出；执行器 `h3_shot.py` 支持 `timeline.json` 驱动父卡与档位，编排器 `h3_timeline.py` 提供 plan/sync/generate/stitch。
> 更新：2026-12-16 ｜ **v1.2**：后续镜头流程改为**一采后立即跑二采、随后自动审计闭环**——每镜统一成对 `shotNN_takeA_vNN.mp4`（一采）/ `shotNN_takeB_vNN.mp4`（二采 refine 接续本版一采）；执行器 `run --take B` 版本号跟随本版一采；`fail` 成对删除同版 A+B 并整对递增；后续镜不合规由 AI 自动判 fail→改词/参数→重跑直到合规（能力极限可改词但不降标、记清单上报，不自动降标）。
> v1.1：与生产环境**含审计工作流**对齐——回填工作流/模板、审计抽帧模块（节点 6162/6163）、落盘路径、参数与执行器 `h3_shot.py`；§7 已回填实测值，§8 更新阶段状态。
> **前提**：联动脚本、工作流 json、节点与 API 实现**均留在生产环境本地**（`D:/Comfyui-WF-2026.8.8/...`），本仓库不存放、不复制脚本。
> 本文档定义**联动契约（谁调谁、传什么、产出什么、怎么命名、何时删片重跑）**，不规定 ComfyUI 内部节点实现；生产实测与本文冲突，**以生产实测为准回改本文**（改期＋原因记在文首）。
> 与现有文档的衔接：流程编号沿用《H3跨镜人物一致性_审计项与修正闭环.md》的 **S0–S5**；审计维度沿用其 **7 大类 A1–A7**；`<Picture 1>` 单图约束沿用《H3测试镜_形象锚点验证_v1.md》。

---

## 0. 生产环境对齐现状（2026-12-16 19:24 对齐）

| 组件 | 生产路径 / 位置 | 说明 |
|---|---|---|
| **含审计工作流（UI）** | `ComfyUI/user/default/workflows/阿喵喵&熙云的全新H3双采接续工作流v1.2_抽帧审计版.json` | 原 v1.2（158 节点）＋旁路审计模块 3 节点（6162 / 6163 / 6166），共 161 节点 |
| 原件工作流（UI，无审计模块） | `.../workflows/阿喵喵&熙云的全新H3双采接续工作流v1.2.json` | 不带审计模块的原始双采工作流（备用） |
| **API 模板** | `ComfyUI/user/default/api_prompts/h3_base_api_prompt.json` | 供 `h3_shot.py` 走 `/prompt` 提交；同样含 6162/6163 审计抽帧节点 |
| **执行器（正式契约）** | 工作区根 `h3_shot.py` | `run --shot shot01 --take A\|B` 提交→落盘→抽帧；`fail --cause prompt\|capability` 删片/快照/版本+1；`show` 查看 |
| 参数清单 | `AI短剧项目/shots/shot_01/params.json` | 与 `prompt.txt` 分文件存放 |
| 运行状态 | `AI短剧项目/shots/shot_01/state.json` | take 版本、clip_id、revision、seed、blocked 标记 |
| 基准卡 / 审计日志 | `AI短剧项目/audit/基准特征卡_shot01.md`、`审计日志.md` | 基准卡通过后冻结；日志追加式 |
| 审计模块输出 | `ComfyUI/output/h3_audit/p1_frame_*.png` | 工作流内置 SaveImage 直接落这里（不在仓库内） |
| 旧执行器（保留共用） | `h3_run.py`、`h3_set_prompt.py` | 旧人工单步/批量链路；正式契约以 `h3_shot.py` 为准 |

### 0.1 工作流内置审计模块（节点 6162 / 6163 / 6166）

| 节点 | 类型 | 标题 | 关键参数 / 行为 |
|---|---|---|---|
| **6162** | `VHS_SelectEveryNthImage` | 抽帧·一采（隔12帧） | 输入接 node39（一采视频）的图像输出；`select_every_nth = 12`、`skip_first_images = 0`；每 12 帧取 1 帧 |
| **6163** | `SaveImage` | 💾 存帧·一采 | `filename_prefix = h3_audit/p1_frame` → `ComfyUI/output/h3_audit/p1_frame_XXXXX_.png` |
| **6166** | `MarkdownNote` | 📌 抽帧审计模块（旁路，不影响原视频） | 模块说明；移除本模块＝删这 3 个节点＋2 条 link |

- **旁路、不改原视频链**：原 `VideoCombineV2` 合成输出完全不动；审计帧只从一采视频旁路取。
- **只抽一采**：二采抽帧链已移除（二采与一采同源同 prompt，画面雷同）；二采的复现性检验帧由执行器另行抽取（见 §2 L3）。
- **抽帧密度**：改节点 6162 的 `select_every_nth`（越小越密）；当前 5s／约 175 帧 → 约 15–16 张帧。
- **草稿档兜底**：草稿档下抽帧链可能不落盘（`history.outputs` 无 `p1_frame` 图）→ 用 ffmpeg 从一采 mp4 `select='not(mod(n,12))'` 补抽到 `ComfyUI/output/h3_audit/rN/`。

---

## 1. 分工边界

| 角色 | 负责 | 不负责 |
|---|---|---|
| **ComfyUI 侧**（生产环境） | 执行 ①人设四视图生成 ②H3 视频生成 ③审计模块一采抽帧 | 不改写 prompt、不自行换参考图、不做审计判断 |
| **联动脚本**（`h3_shot.py`） | 提交任务、透传参数与 prompt、落盘、抽关键位帧、按判定结果路由、版本号与删片 | 不得自行改写 prompt 措辞（改词由 AI 产出）；不得自动"放行"未过审的片 |
| **AI（skill 侧）** | S0 出 prompt 与参数；S2 读抽帧出审计报告（7 大类）；**失败后自主归因（prompt 问题／模型能力问题）并自主改写 prompt**；能力极限上报 | 不直接手改生产环境产物文件之外的东西；不得无归因重跑 |
| **用户** | S3 确认节点（是否满意、是否加审计项、是否定标）；接收 capability 上报后的处置决定 | —— |

一句话：**脚本是执行器，ComfyUI 是渲染器＋审计抽帧器，AI 是审计＋归因＋改词的执行体，用户只在 S3 把关。**

> **关键口径（用户定）**：审计失败后的优化闭环是 **AI 自主**——AI 自己判断原因属于"提示词问题"还是"模型能力问题"，前者自行针对性地修改 prompt 重跑，后者停止改词并上报（规则见 §5.1）。脚本只照 AI 给的 prompt 与路由结果执行，不参与判断；不设"人工逐次确认改词"的中间步骤。

---

## 2. 接口契约（5 个调用面）

### L1 · 人设四视图产出（开拍前一次性）

| 项 | 契约 |
|---|---|
| 输入 | 形象档案的 SDXL 正/负向标签 + 本次形象描述 |
| 输出 | **唯一一张**四视图 png（母版）= 后续所有镜头的 `<Picture 1>` |
| 约束 | 生产只喂这一张图；不产出"单人图＋四视图"两张；产出后不再每镜重生成 |
| 当前落盘 | `ComfyUI/input/amiaomiao-h3-refs/image/莉莉/wuwa_style_00077_.png`（白女仆装四视图；在工作流 ReferenceHub 中仅启用这一张，其余参考图 skip） |

### L2 · 视频生成（S1 / S4 / S5 每次生成调用）

| 项 | 契约 |
|---|---|
| 输入 | ① 六段 prompt（`prompt.txt` 全文，含 `[reference generation]` 等标签，原样透传）② 视频参数（§3）③ `<Picture 1>` 四视图路径 |
| 提交方式 | HTTP API：`POST http://127.0.0.1:8188/prompt`（API 模板 `h3_base_api_prompt.json`），轮询 `GET /history/{prompt_id}` |
| 模板节点映射 | `27` Prompt（text）；`21` GenerationSettings（seconds / ratio / orientation / megapixels / upscale）；`38` Seed；`5994` ReferenceHub（仅启用唯一四视图）；`6108` MiniMaxClipStagePickerMotionV2（全新段落 / 接续前段 / refine 控制台）；`6162→6163` 审计抽帧链 |
| 落盘 | ① clip 库 `ComfyUI/output/amiaomiao-h3-clips/{project}/{clip_id}/`（`meta.json` + variant 视频）② 执行器拷贝为 `shots/shot_01/takes/shot01_takeA_vNN.mp4` 并写 `state.json` |
| 约束 | **一镜一次调用只产一个文件**；prompt 不改字、不截断、不加前后缀；参考图槽只有 `<Picture 1>` 一个 |
| 失败 | 任何环境错误（超时/崩/空产物）→ 计为该次失败，走 §5 失败分支，不写"通过" |

### L3 · 抽帧（工作流审计模块 ＋ 执行器关键位帧）

| 来源 | 输入 | 输出 | 说明 |
|---|---|---|---|
| **A · 工作流审计模块** | 一采视频（node39 图像输出，旁路自动） | `ComfyUI/output/h3_audit/p1_frame_XXXXX_.png` | 节点 6162 隔 12 帧 → 6163 SaveImage 前缀 `h3_audit/p1_frame`；UI 与 API 模板一致；只旁路一采，二采无抽帧链 |
| **B · 执行器关键位帧** | 落盘后的 take mp4 | `shots/{shot}/frames/` | `h3_shot.py run` 用 ffmpeg 抽取：镜头1 一采＝`shot01_takeA_vNN_first.png / _mid.png / _last.png`（3 张）；镜头1 二采＝`shot01_takeB_vNN_mid.png`（中段 1 张）；镜头≥2 一采＝`shotNN_takeA_vNN_{first,mid,last}.png`（3 张）；镜头≥2 二采＝`shotNN_takeB_vNN_mid.png`（中段 1 张，refine 接续本版一采） |
| **C · 兜底补抽** | 一采/二采 mp4 | `ComfyUI/output/h3_audit/rN/` 或 `frames/` | 草稿档抽帧链未落盘时 ffmpeg `select='not(mod(n,12))'` 补抽；二采需要细看时同法对 take mp4 补抽 |
| 约束 | —— | —— | 命名统一：工作流 `p1_frame_XXXXX_.png`；契约 `frames/` 用 `{base}_{first\|mid\|last}.png`；避开运动模糊/暗光帧（A7 画风判定要求） |

### L4 · 审计结果回写

| 项 | 契约 |
|---|---|
| 输入 | 审计报告 md（人读）＋ 结构化 json（机读，字段见 §6） |
| 输出 | ① 单镜报告 `shots/shot_01/audit/<base>_audit.md` / `.json` ② 追加 `AI短剧项目/audit/审计日志.md` ③ 更新 `AI短剧项目/audit/基准特征卡_shot01.md`（逐类填 `四视图值 | 一采值 | 二采值 | 判定`） |
| 约束 | 报告必须含：逐类判定（A1–A7）、差异项与证据、**失败归因（root_cause：prompt／capability）与归因证据**、改了什么词/参数；**通过（且二采复现一致）才冻结基准卡** |

### L5 · 删片与重跑（审计失败 / 用户要调整时）

| 项 | 契约 |
|---|---|
| 命令 | `python h3_shot.py fail --shot shot01 --take A --cause prompt\|capability --reason "..." --changes "..."` |
| 动作 | ① 删除该次生成的 `takes/<base>.mp4` + 对应 `frames/<base>_*.png` ② 失败版 prompt 快照写 `shots/shot_01/audit/<base>_prompt.txt`（含 sha256 前 16 位记录）③ `state.json` 版本号 +1、状态回 `pending` ④ 失败原因/归因/改词追加到 `审计日志.md` ⑤ 由 AI 归因并改写 prompt 后 `run` 重生成 |
| 约束 | 删片只删"当前这条未过审的片"，**不删旧审计记录、不删基准卡**；不跳过审计直接收片；无归因不得重跑；`cause=capability` 时 `state.json` 置 `blocked="capability"`，`run` 拒绝自动重跑（需用户裁定后 `--force`）；重试上限 ≤3 轮 |

---

## 3. 参数透传清单（`params.json` 实际字段）

| 分类 | 字段 | 当前值 / 说明 |
|---|---|---|
| 必传 | `shot_id` | `shot01`（须与 `--shot` 一致） |
| 必传 | `prompt_file` / `prompt_sha256` | `prompt.txt`；执行器校验 sha256 与 prompt 文本一致，防 prompt/params 脱节 |
| 必传 | `picture_1` | 四视图绝对路径：`D:/Comfyui-WF-2026.8.8/ComfyUI/input/amiaomiao-h3-refs/image/莉莉/wuwa_style_00077_.png`；执行器在 node5994 ReferenceHub 中只启用这一张 |
| 必传 | `duration` | 秒，**4–15 整数**（官方 API 限制）；当前测试镜 5s，与 prompt `Duration:` 一致 |
| 必传 | `aspect_ratio` + `resolution` | 契约写 `9:16`（竖屏）；执行器映射到 ComfyUI `ratio=16:9` + `orientation=竖`；`resolution = {first_pass:[480,864], second_pass:[704,1280], megapixels:0.4, upscale:1.5}` |
| 记录 | `seed` | API 模板当前固定 `283114275326096`（`--seed` 可覆盖）；UI 工作流 Seed 节点为 `-1` 随机，手动 UI 运行时以实际卡片记录为准 |
| 记录 | `model` / `model_version` | `Minimax-h3_Singularity_x_10Eros-Max_PRISM_int8.safetensors` ＋ `H3双采接续工作流v1.2` |
| 记录 | `take` / `state.json` | `take`（A=一采 / B=二采）；state 记录 version、status、video、frames、clip_id、project、revision、variant、seed、generated_at、blocked / last_fail_* |
| 可选 | `notes` / `picture_1_label` | 备注 |

> prompt 与参数**分开存**（`prompt.txt` + `params.json`），改 prompt 记着同步 `prompt_sha256`，改参数不碰 prompt 文本。

> **出片前内容层闸门（2026-12-16 新增）**：`h3_prompt_lint.py` 在 `run` 前扫描 `prompt.txt`，检查含台词镜的视线／声线／呼吸三通道、害羞类镜的音量下压与视线闪避、直视句残留、`overall_soundscape` 人声音量、`subject_definitions` 声线块，以及 L6 画风锚（AGI CG 厚涂，禁 2D 动画／赛璐璐旧措辞；2026-12-16 用户改判 B 后新增）。规则见 `台词范式_整合版.md` §8。`--strict` 时 FAIL 阻断出片；常规 run 仅打印不阻断（已冻结基准镜豁免）。此前执行器只做结构校验（sha256／时长／图片／比例／shot_id），导致范式与标准中的反应写法未进入脚本，属传导链断裂，靠本闸门补齐。

### 3.1 运行档位映射（node6108 接续控制台）

| 命令 | ComfyUI mode | draft_only | refine_clip / refine_revision | 产物 |
|---|---|---|---|---|
| `run --take A` | 全新段落 | True（一采草稿） | 空 | clip 库新 clip（variant `一采`） |
| `run --take B` | 接续前段 | False（只跑二采） | 取 `state.json` takeA 的 `clip_id` / `revision` | 一采同 clip 的 variant `二采` |
| 后续镜 `run --take A` → 立即 `run --take B` | 全新段落 → 接续前段 | True（一采）→ False（二采） | 二采取同版一采 clip_id / revision | `shotNN_takeA_vNN.mp4` ＋ `shotNN_takeB_vNN.mp4`（成对，同一版本号） |

---

## 4. 目录与命名规范

```
{工作根}/AI短剧项目/
  shots/
    shot_01/                       # 镜头 1（定标镜）
      prompt.txt                   # 当前生效的六段 prompt 全文
      params.json                  # 当前生效的视频参数（§3）
      state.json                   # take 版本 / clip_id / revision / seed / blocked
      takes/
        shot01_takeA_v01.mp4       # 一采
        shot01_takeA_v02.mp4       # 一采改词重跑（递增）
        shot01_takeB_v01.mp4       # 二采
      frames/
        shot01_takeA_v02_first.png # 一采关键位 3 张（first/mid/last）
        shot01_takeA_v02_mid.png
        shot01_takeA_v02_last.png
        shot01_takeB_v01_mid.png   # 二采：中段 1 张（复现性比对）
      audit/
        shot01_takeA_v02_audit.md
        shot01_takeA_v02_audit.json
        shot01_takeA_v01_prompt.txt   # fail 时自动写失败版 prompt 快照
    shot_02/                       # 后续镜：同一套契约（一采/二采成对）
      takes/
        shot02_takeA_v01.mp4       # 一采（全新段落）
        shot02_takeB_v01.mp4       # 二采（refine 接续本版一采；一采跑完立即跑）
      frames/
        shot02_takeA_v01_first.png # 一采关键位 3 张
        shot02_takeA_v01_mid.png
        shot02_takeA_v01_last.png
        shot02_takeB_v01_mid.png   # 二采：中段代表帧 1 张
      audit/
  audit/
    基准特征卡_shot01.md           # 定标通过后冻结
    审计日志.md                    # 追加式
```

ComfyUI 侧目录（不在仓库内）：

```
D:/Comfyui-WF-2026.8.8/ComfyUI/
  output/h3_audit/p1_frame_XXXXX_.png   # 工作流审计模块输出（隔 12 帧）
  output/h3_audit/rN/                   # 草稿档兜底 ffmpeg 补抽
  output/amiaomiao-h3-clips/Default_Project/{clip_id}/meta.json + variant 视频
  user/default/workflows/阿喵喵&熙云的全新H3双采接续工作流v1.2_抽帧审计版.json
  user/default/api_prompts/h3_base_api_prompt.json
  input/amiaomiao-h3-refs/image/莉莉/wuwa_style_00077_.png
```

规则：
1. **只允许 ASCII 文件名**：`shot01`、`takeA`、`v01` 等，不用空格与中文。
2. 所有镜头统一成对命名：`shotNN_takeA_vNN` = 一采、`shotNN_takeB_vNN` = 二采（同一版本号，二采接续本版一采）；一采跑完**立即**跑二采，不攒到最后统一跑。
3. 版本 `vNN` 两位递增；**每次失败删片重跑 → 版本 +1**（`h3_shot.py fail` 自动递增）。
4. `prompt.txt` / `params.json` 永远是"当前要跑这版"的快照；历史版本的快照写入 `shots/shot_01/audit/` 与 `审计日志.md`（失败也留文字档案，删的只是视频与抽帧）。
5. 图片母版沿用 `ComfyUI/input/amiaomiao-h3-refs/...`（唯一四视图），不在工作区复制第二份。

---

## 5. 联动流程（对应 S0–S5）

```
S0 出稿（AI）── 写 prompt.txt + params.json（+ prompt_sha256）
        ↓
S1 一采生成 ── h3_shot.py run --shot shot01 --take A
              → ComfyUI 全新段落 → clip 库 → takes/shot01_takeA_vNN.mp4
              → 工作流审计模块自动隔12帧落 output/h3_audit/p1_frame_*.png
              → 执行器抽 first/mid/last 3 帧到 frames/
        ↓
S2 抽帧 + 审计 ── AI 看 p1_frame_* + 关键位代表帧 → 按 7 大类（A1–A7）比对
              → L4 回写 audit.md/.json + 基准卡 + 审计日志
        ├─ 失败 → AI 归因二分（§5.1）
        │       ├─ prompt 问题 → AI 自主改 prompt → h3_shot.py fail --cause prompt
        │       │     → 删 mp4+frames、prompt 快照、版本+1 → run 重生成 → 回 S2（≤3 轮）
        │       └─ 模型能力问题 → fail --cause capability（置 blocked 禁止自动重跑）
        │             → 记「能力极限清单」→ 转 S3 由用户处置
        ↓ 通过
S3 用户确认 ── 送审计报告：满意？加审计项？定标？
        ├─ 要调整 → 记录新调整内容 → 并入失败流程（fail→改→run→重审）
        ↓ 用户通过
S4 二采（同 prompt 同图再生成一次）── h3_shot.py run --shot shot01 --take B
              → ComfyUI refine 接续一采 clip → takes/shot01_takeB_vNN.mp4
              → 执行器抽 shot01_takeB_vNN_mid.png（工作流二采无抽帧链）
              → AI 复检 vs 一采/四视图（硬项全一致）
        ├─ 硬项全一致 → 基准特征卡冻结（定标完成）
        └─ 不一致 → fail → 补锚 → 重采 → 重审（连续两次硬项全过才算定标）
        ↓
S5 后续镜头（镜头2 起自动闭环）── run --shot shot0N --take A（一采）→ 立即 run --shot shot0N --take B（二采 refine 同版一采）
              → 一采抽 first/mid/last 3 张 + 另用 ffmpeg 序列帧核动作时序；二采抽 mid 1 张
              → AI 自动逐项 vs 冻结基准卡（+镜1 已接受偏差口径）：合规 → 本镜收，进下一镜
              → 不合规 → 自动 h3_shot.py fail --cause prompt（成对删 A+B、快照 prompt、整对版本+1）
                    → AI 改词/参数 → 重新 run A+B → 再审计 …… 直到合规（不再逐轮等用户确认）
              → 判为模型能力极限：可继续改词/改镜头设计，但**不降审计标准**；记能力极限清单并上报用户三选一
```

### 5.1 失败归因二分（AI 自主判断，不人工逐次确认）

审计判 fail 后，**AI 先归因、再动手**，不允许"先改词碰运气"：

| 归因 | 判定依据（满足任一） | 处理 |
|---|---|---|
| **`prompt`（提示词问题）** | 锚句缺失／措辞不一致；强先验类别词抢占；有诱发词或动作；用了否定句；画风未在标签层锁；该维度的锚点写法有误 | AI 自主修改对应 prompt 句子（同步 `prompt_sha256`）→ `h3_shot.py fail --cause prompt` → `run` 版本+1 重生成 → 回 S2 |
| **`capability`（模型能力问题）** | 锚点已按规范给全且词句正确；同类改词已试 ≥2 次仍同项失败；或失败指向模型固有限制（如单图锁不住身材比例、2.5D↔2D 灰区漂移、高开叉被自动补打底裤） | **停止改词，不死磕**：`h3_shot.py fail --cause capability`（自动置 `blocked`，不自动重跑）→ 写入「能力极限清单」→ 上报用户（S3）三选一：接受该镜（⚠️ 记录）／改镜头设计规避（景别、动作、构图）／换素材（重制四视图） |

- **归因必须附证据**：哪一维、依据什么、此前的改法已试过什么；无归因不得重跑。
- **重试上限**：同一镜同一项自动改词重跑 **≤3 轮**；达上限仍失败 → 强制转 `capability` 上报，不无限循环。
- 归因、改法、轮次全部写进 `audit.json`（§6）与 `审计日志.md`，可追溯、下批复用。

**门禁（must）**：
- S2/S4 不通过不得进入下一步；不得人工"目测放行"未过审的片。
- 失败重跑前必须有归因（prompt / capability）；`capability` 不得自动重跑（`state.json.blocked` 拦截，`--force` 仅用户裁定后用）。
- S3 用户未确认不得进 S4。
- 后续镜头只拿**基准特征卡**当尺，不拿四视图当尺。
- 每次重跑的"改了什么"必须落审计日志（`h3_shot.py fail` 自动追加），否则无法下批复用。

---

## 6. 结构化字段（机读契约，脚本与审计共用）

`audit.json`（存 `shots/shot_01/audit/<base>_audit.json`）：
```json
{
  "shot_id": "shot01",
  "take": "A",
  "version": "v02",
  "verdict": "pass | fail | conditional",
  "dims": {
    "A1": {"value": "adult, 8-head, supermodel height", "verdict": "pass", "evidence": "...", "confidence": "high"},
    "A2": {"value": "...", "verdict": "pass", "evidence": "", "confidence": "high"},
    "A3": {"value": "long straight hair, loose", "verdict": "pass", "evidence": "", "confidence": "high"},
    "A4": {"value": "...", "verdict": "pass", "evidence": "", "confidence": "high"},
    "A5": {"value": "high slit, bare legs", "verdict": "pass", "evidence": "", "confidence": "high"},
    "A6": {"value": "...", "verdict": "pass", "evidence": "", "confidence": "high"},
    "A7": {"value": "2.5D", "verdict": "pass", "evidence": "线稿+柔化体积+颊耳透光", "confidence": "medium"}
  },
  "diff": [],
  "root_cause": "prompt | capability | none",
  "root_cause_evidence": "A3 发型：锚句缺失，<Subject 1> 未含发型态短语；同类改词已试 1 次",
  "retry_round": 1,
  "changes": ["<Subject 1> 首句改为 …"]
}
```
- `verdict` 机读用于脚本路由；`conditional` 仅用于 A7 灰区（置信度低）→ 人工复看一帧再定。
- `root_cause`：仅 `fail` 时填；`prompt` → 可重跑；`capability` → **不得自动重跑**，转 S3 上报。`retry_round` 记当前是第几轮改词（≤3）。
- 任何 `dims.*.verdict = fail` → 整体 fail → 进入 AI 归因 → 按 §5.1 分流（`h3_shot.py fail --cause ...`）。

`state.json`（执行器自动维护）：
```json
{
  "shot01": {
    "takeA": {
      "version": 2, "status": "generated",
      "video": "takes/shot01_takeA_v02.mp4",
      "frames": ["frames/shot01_takeA_v02_first.png", "..."],
      "clip_id": "clip_yyyyMMdd_HHMMSS_xxxxxx_ShotNN",
      "revision": "…", "variant": "二采", "seed": 283114275326096,
      "generated_at": "2026-12-16 19:30:00",
      "blocked": "capability",
      "last_failed_version": 1, "last_fail_cause": "prompt",
      "last_fail_reason": "...", "last_fail_at": "..."
    },
    "takeB": {"version": 1, "status": "pending"}
  }
}
```

---

## 7. 生产环境实测回填（2026-12-16 已回填）

| # | 项 | 实测值 |
|---|---|---|
| 1 | 服务地址 / 提交方式 | `http://127.0.0.1:8188`，`POST /prompt` + 轮询 `GET /history/{prompt_id}`；模板 `h3_base_api_prompt.json` |
| 2 | 视频参数全集 | `duration=5.0`、`ratio=16:9` + `orientation=竖`（＝竖屏 9:16）、`megapixels=0.4`、`upscale=1.5` → 一采 480×864 / 二采 704×1280；模型 `Minimax-h3_Singularity_x_10Eros-Max_PRISM_int8.safetensors`；seed 283114275326096（API）／`-1`（UI）；单次约 98–120s |
| 3 | 抽帧工具与实现 | 工作流节点 6162（`select_every_nth=12`）→ 6163（`h3_audit/p1_frame`）；执行器 ffmpeg 抽关键位帧；兜底 ffmpeg `select='not(mod(n,12))'` 补抽 |
| 4 | 落盘根路径 | 契约：`C:/Users/Nise/WorkBuddy/Minimax H3/AI短剧项目/`；ComfyUI：`D:/Comfyui-WF-2026.8.8/ComfyUI/output/`（h3_audit、amiaomiao-h3-clips）；四视图：`.../ComfyUI/input/amiaomiao-h3-refs/image/莉莉/wuwa_style_00077_.png` |
| 5 | 脚本语言与运行方式 | Python 3.12（`D:/Comfyui-WF-2026.8.8/python/python.exe`）；`h3_shot.py` run/fail/show；默认超时 900s；已存在 take mp4 时拒绝覆盖（需先 fail 或 `--force`） |
| 6 | 并发 / 耗时 | 串行单任务；S2 由 AI 手动查看抽帧并驱动 fail/改词/run（不自动循环）；单次 5s 生成约 1–2 分钟 |
| 7 | 审计写入方与路由 | AI 写 `audit.md` / `audit.json` + 调 `fail --cause`；脚本把 cause 记入 `state.json`（prompt 可重跑 / capability 置 `blocked` 转 S3）；基准卡与审计日志由 AI 追加 |

---

## 8. 落地阶段状态（截至 2026-12-16 19:28）

| 阶段 | 内容 | 状态 |
|---|---|---|
| **P1 契约对齐** | §7 回填完成；`shots/shot_01` 契约目录、`audit/` 基准卡与日志建立；三处工作流（审计版 / 原件 / API 模板）对齐同一 prompt、5s、竖屏 9:16、唯一四视图 | ✅ 已完成 |
| **P2 干跑** | `h3_shot.py run --shot shot01 --take A --dry-run` 通过（prompt sha、参数映射、ReferenceHub 单图、档位）；`h3_set_prompt.py --dry-run` 锚句通过 | ✅ 已完成（参数级；尚未真实提交） |
| **P3 半自动** | `h3_shot.py run` 接管提交＋落盘＋抽帧；工作流审计模块自动抽一采帧；审计仍由 AI 看图完成 | ✅ 已完成 |
| **P4 全循环** | S1→S2 失败自动删片、AI 自主归因＋改词、限轮重跑；`capability` 转 S3 | ⏳ 待首次真实生成后跑通一轮「失败→归因→改词→重跑→通过」＋一次能力上报 |
| **P5 回写** | 生产实测修正回改本文 | 🔄 本文 v1.1 已回写 2026-12-16 对齐结果；后续实测增量回写（版本＋日期＋原因） |

> 原则：**先让一条链路完整跑通，再谈自动化**；首次真实生成（P4）建议按 S0→S5 走一遍，把实测差异回填 §7。

---

## 9. 与现有文档的关系

- 流程编号 S0–S5、失败归因二分、7 大类审计与基准卡：见《H3跨镜人物一致性_审计项与修正闭环.md》v2.5
- 单图约束、最小锚点集、四视图与测试镜 prompt：见《H3测试镜_形象锚点验证_v1.md》与《H3镜头提示词_官方规范与当前写法差异清单.md》v2 §5
- 形象档案与四视图来源：见《形象档案.md》v1.2、《角色档案_内核抽象版.md》v6.2

---

## 10. EDL 分镜时间轴与成片拼接（v1.3，2026-12-17）

**要解决的问题**：为调节奏加入空镜/特写时必须切「全新段落」，而切换会打断后续主内容镜的「接续前段」链，造成跨镜人物形象不一致。

**结构口径**：生成顺序 ≠ 成片顺序，由 `AI短剧项目/timeline.json`（`h3-edl/v1`）统一描述，规范见《分镜时间轴_EDL规范.md》。

| 轨 | 档位 | 父卡 | 内容 |
|---|---|---|---|
| `main` 主链 | 镜1 `new_draft`，其余 `continue_draft` | **EDL 主链前一 cue** 的 takeA clip_id | 带人物、带台词的主要内容镜 |
| `insert` 插入轨 | 一律 `new_draft` | 无（不进父卡链） | 空镜、静物、无对白动作特写 |

- 生成：`h3_timeline.py generate` 先主链（每镜 A→立即 B→自动闭环），全部完成后再逐个生成插入轨；插入轨不插入主链父卡链。
- 回填：`h3_timeline.py sync` 从各镜 `state.json` 把 takeA clip_id 写回 cue；`plan` 打印节奏校验（连续台词镜≤2、最长台词段≤14s、静默占比≥20%、插入镜不相邻、内容不重复、总时长≤60s）。
- `h3_shot.py` 检测到 `timeline.json` 时：`continue_draft` 父卡改由 EDL 主链前驱解析（原 `shot编号-1` 仅作无时间轴时的回退），cue 的 `stage` 决定默认档位；`--stage` 可覆盖。`fail` 递增版本时**清掉废弃 clip_id/revision/stage**，防止 refine 或主链误接已删片。
- 拼接：`h3_timeline.py stitch` 构造只含 `6160 / AmiaomiaoH3_H3LongBuilderV3` 的最小 API prompt，`clip_order`＝`final_order` 展开的 clip_id 序列，`exclude_clips`＝索引中其余**全部** clip_id（节点会把未列出的卡片按镜头序号补在后面，必须排净），`variant_policy=仅二采`、`join_mode=auto`、`asset_kind=dual`、`fps=24`；成片落在 `output/h3_long/Default_Project/`，回抄交付路径并出拼接报告。
- 一致性口径不变：主链逐项 vs `基准特征卡_shot01.md`；插入镜只查「无人物/无对白、L6 画风、动镜连续、无文字无 BGM」，不拿插入镜外观去修主链。
