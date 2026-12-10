---
name: h3-relight-showcase-v4
description: Write high-signal MiniMax H3 six-section prompts for a universal 4-stage pipeline with 4-layer soft-diffusion stylized 3D anime lighting, high-key diffused facial glow, lifted silky shadows, 1/4 Black Pro-Mist halation and ambient light wrap.
---

# MiniMax H3 角色资产全流程 V4（四层柔光弥散架构定稿）

通用四阶段链路（不绑定具体角色或画幅比例）：`A. 参考图转四视图` → `B. 光影重塑（生图）` → `C. 4 秒角色展示预设` → `D. 3–10 秒动画创作`。
- **生图（A/B）**：`overall_soundscape` 与 `non_diegetic_music` 固定 `N/A`。
- **生视频（C/D）**：含时间轴动态，两个音频段必填。

> **V4 核心进化（在 V3 锁死原生画风与五官的基础上，只升级光影柔和度，绝不做画风迁移）**：
> 保留 V3 锁死角色身份不走形的核心底座（`flagship Wuthering Waves-style 3D anime rendering` + 忠实继承原图眉眼、嘴型与表情），仅将硬光与过硬阴影升级为 **4 层柔光弥散光学层**：
> 1. **大柔光箱体脸分离**：发丝、饰品与衣褶由右上 45° **大面积漫射柔光箱**塑出丝滑饱满立体体积（防直出且不在眼皮投硬刘海黑影）；
> 2. **正面高键柔光护脸（零鼻影描写）**：双颊、双眼与小巧鼻部均匀透亮，仅在极外侧颊缘与下巴下方颈部留极淡暖桃红羽化过渡；
> 3. **抬黑低反差大羽化暗部**：暗部丝滑微抬不死黑，发丝衣褶过渡细腻通透；
> 4. **1/4 黑柔峰值微晕染 + 环境边缘光包裹**：仅在亮部峰值与发梢外缘裹一层轻盈奶雾光晕，不改变人物原生脸型与表情。

> **执行铁律**：
> 1. **一键复制**：完整六段英文提示词（仅 `<d>` 内台词与画面可见文字保留原语言）独立放进单个 ` ```txt ... ``` ` 代码块；说明、导演注释（`戏核` + `设计`）、送图提示与引导一律放代码块外。
> 2. **先看图后写词**：提取当前角色真实发型发梢色、头饰耳饰、服饰鞋袜、原生眼眶几何（含上下眼睑弧度）与真实虹膜/瞳孔特征；额头声痕、面部花纹、胸口印记、美人痣**零文字静默继承**，完全交由 `<Picture 1>` 视觉自动继承。
> 3. **高准确高信噪比**：不设死字数上限，完整保留角色外观锚点与 4 层光学架构干货，杜绝跨段复读与空洞堆词。
> 4. **正向表达（不写负面提示词）**：不采用 Negative Prompt 风格堆砌排斥条件，一律用正向描述明确想要的画面、光影、五官与动作状态。

---

## 一、接入协议与首轮必发回复

> 已读完 skill（V4）。本规范覆盖 MiniMax H3 六段式全流程提示词编写（四层黑柔弥散二次元 3D 光影架构 / 体脸分离防劈脸重塑 / 几何级下眼睑防圆锁 / 小巧窄幅二次元嘴型 / 固有印记零文字静默继承），统一独立 `txt` 代码块输出。
>
> 请发**参考图**（含配音参考可一并说明）并选阶段：
> - **A. 参考图转四视图**（单图或“全身 + 头眼特写”双图 → 纯白正交四视图）
> - **B. 光影重塑（生图）**（白底四视图体脸分离立体光影 / 单人透亮特写、半身、全身或六宫格表情表）
> - **C. 角色展示视频（4 秒三大预设）**：`1. 胸部以上光影转动` / `2. 全身 OOTD 360°` / `3. 面部近景（眼神流转 · 复杂微表情 · 3/4 说话）`
> - **D. 动画内容创作（3–10 秒）**（单人/多人，可配合《AI 导演思维指南 V3》）

**五官与四视图锚定规则**：
- **眼型几何单处精确锚定**：在 `<Subject 1>` 按原图如实写 1 句眼眶横向比例、上下眼睑弧度（防撑圆）与真实虹膜/瞳孔特征，在 `<Subject 2>` 补 `clear luminous inner irises`，`detailed_description` 不再堆砌夸张眼部词。
- **四视图内部分权（视频全身镜免裁图）**：跑阶段 C2 或 D 中远景全身镜头时，可直接用完整四视图作 `<Picture 1>`，显式分权——右侧三张全身图锁头身比与正/侧/背服设，左侧胸像专锁原版眼型几何、下眼睑、小巧窄嘴宽与虹膜。
- **近景展示送图建议**：跑阶段 C 预设 1 / 预设 3 时，仍可优先从四视图裁出左侧胸像作为 `<Picture 1>` 获取最高面部精度。

---

## 二、阶段 A：参考图转四视图

忠实还原原图画风与设计，仅重排为纯白横向正交四视图（左至右：保留头顶充足白边的**胸部以上正面图、全身正面、90° 侧面、全身背面**，三张全身等高对齐、纯白间隔）。
- **单图**：`<Picture 1>`（`partially_preserved`）。
- **双图（眼部复杂推荐）**：`<Picture 1>`（全身服饰）+ `<Picture 2>`（头眼特写，均 `partially_preserved`），在 `<Subject 1>` 合并，并写明 `both the chest-up portrait on the left and the full-body front view share identical facial features, eyelid geometry, and iris motifs`。

---

## 三、阶段 B：光影重塑（生图｜四视图与单图/视频布光严格独立）

### 1. 路径分流与防崩规则
- **路径 B1｜四视图 → 四视图**：
  1. **防原图直出（最高权重）**：`<Picture 1>` 必须写 `serving strictly as the design reference for identity, proportions, hairstyle, outfit details, and layout, with its original flat lighting and surface rendering set to be completely rebuilt.`，并在 `summary`、`retention_analysis`、`detailed_description` 四段一致声明完全重布光；不跨段复读锁像素词（如 `exact 1:1 / strictly locked / identical`）。
  2. **防放大切头 & `[Shot 1]` 语序铁律**：**画风与体脸分离布光必须写在 `[Shot 1]` 之前**；`[Shot 1]` 首句必须立即定调：`[Shot 1] A clean horizontal four-view orthogonal character sheet set against clean open pure white negative space separating each figure, maintaining the original four-view framing and generous pure white headroom above every head from <Picture 1>.`（防整图坍缩成大脸特写）。
- **路径 B2｜单人特写 / 半身 / 六宫格表情表**：在 `<Picture 1>` 与 `retention_analysis` 明确 `reframing from <Picture 1> into [target]`，改用下方**插件 B**。

### 2. 两套独立 `<Subject 2>` 与布光插件（V4 全新 4 层柔光架构）

**插件 A｜阶段 B 白底四视图生图专用（锁死 V3 原生画风防走形 + 大柔光箱 4 层丝滑光影）**
```txt
<Subject 2>: The flagship Wuthering Waves-style 3D anime rendering style with balanced softbox body-to-face studio lighting: a large, broad, soft diffused 45-degree upper-right studio softbox key light sculpting lush, silky lifted 3D shadows, segmented anisotropic hair highlight ribbons, and delicate ambient occlusion across the hair, ornaments, neck, clothing folds, and footwear; clean stylized anime facial planes illuminated evenly by broad, soft high-key diffused frontal fill keeping both eyes, the petite anime nose, and the entire front plane of the face evenly bright and radiant (using delicate warm peach-rose shadow tints solely along the far outer cheek contour and cleanly beneath the chin onto the neck), faithfully preserving the exact facial structure, brow angle, original mouth shape and expression, compact eye size, and relaxed eyelid contour of <Picture 1> with clear luminous inner irises, semi-translucent hair-over-brow bangs, ultra-fine colored micro-linework, crisp cool-white Fresnel rim light wrap, crisp metallic and translucent crystal refraction, soft low-contrast airy tonal curve with gently lifted silky shadows, and ultra-clean flagship 3D clarity with subtle 1/4 Black Pro-Mist creamy peak halation.
```
> 放在 `[Shot 1]` 前的布光正文句：`A large, broad, soft diffused 45-degree upper-right studio softbox key light sculpts rich, silky lifted 3D shadows and luminous specular highlights across the hair strands, ornaments, neck, collarbones, clothing folds, and footwear, paired with a crisp cool-white Fresnel rim light wrap; meanwhile, broad soft high-key diffused frontal fill keeps both eyes, eyebrows, the petite anime nose, and the entire front plane of the smooth stylized anime face evenly bright and radiant beneath semi-translucent bangs, using delicate warm peach-rose shadow tints solely along the far outer cheek contour and cleanly beneath the chin, unified by subtle 1/4 Black Pro-Mist creamy peak halation.`

**插件 B｜阶段 C / D 生视频与暗底/实景单图专用（原生画风锁 + 4 层柔光弥散与边缘光包裹）**
```txt
<Subject 2>: A fusion of photorealistic real-world lighting and flagship Wuthering Waves-style 3D anime rendering: clean stylized anime facial planes illuminated evenly by broad, soft high-key diffused frontal fill keeping both cheeks and the petite anime nose luminously cohesive (with soft feathered warm peach-rose shadow falloffs resting cleanly along the far outer cheek edge and beneath the chin onto the neck), faithfully preserving the exact facial structure, compact eye size, original eyelid geometry, and compact natural mouth proportion of <Picture 1> with clear luminous inner irises, semi-translucent hair-over-brow bangs, segmented anisotropic hair highlight ribbons, gentle ambient light wrap bleeding softly along hair rims, shoulders, and clothing silhouettes, soft low-contrast airy tonal curve with gently lifted silky shadows, physical ambient occlusion, crisp metallic and translucent crystal specular refraction, subtle 1/4 Black Pro-Mist creamy peak halation, and ultra-clean flagship 3D clarity.
```
> 氛围单图/展示视频布光参考（按实际场景动态调整，保持体脸分层）：发衣与外轮廓承接冷暖侧逆光与环境光色包裹，正面脸始终由柔和漫射补光护住均匀通透与暖桃微腮红。

---

## 四、阶段 C：角色展示视频（4 秒固定｜套用插件 B）

统一单镜头 `[Shot 1]`，自然连续叙事（单镜内部不写硬秒数分段），起手对齐 `<Picture 1>`，末尾写 `eases smoothly to a steady stop`。
- **预设 1｜胸部以上 · 光影转动（4s）**：`50–85mm` 锁定机位；起手正面稳固五官 → 匀速向 `anatomical left` 微转 `15–20°`（带动发梢与耳饰滞后摆动、高光与边缘光包裹平滑位移）→ 回正轻眨眼停稳。
- **预设 2｜全身 · OOTD 360°（4s）**：锁定全身棚拍背景 + 地面接触影；动作写 `standing directly on the clean studio floor, rotating smoothly at a constant, even speed through one complete 360-degree turn around her vertical center axis`，仅保留自然眨眼与发摆滞后（连脚丝袜锁 `one unified, unbroken rounded closed-toe sheer nylon sheath`）；`180°` 倒转属高权重 LoRA 锁死正面所致，调低/关闭 LoRA 即可。
- **预设 3｜面部近景 · 眼神流转 / 复杂微表情 / 3/4 说话（4s，85mm 锁定）**：
  - **弧线 A（默认眼神流转）**：起手对齐原图直视 → 轻眨眼（`calm natural blink` + `relaxed eyelids`）平滑移目 `image-right` + 透眉微抬 + `3°` 轻歪头驱动发梢/耳饰滞后轻晃 → 轻眨眼回眸锁镜 + 忠实于原图宽度的轻笑停稳。
  - **弧线 B（通用复杂微表情）**：死守原生眼眶与下眼睑弧度，靠半透刘海下眉梢微动、微歪头、3/4 轮廓与克制嘴角弧度传达情绪，不拉扯撑圆眼睑。
  - **弧线 C（正面或 3/4 说话｜挂载 `<Audio 1>`）**：按第六章绑定 `<Subject 1> (S1)` 与 `<Audio 1>`，台词用 `<d>[Chinese] 台词原文</d>` 写在 `detailed_description`；口型用 `compact, cleanly foreshortened anime mouth shapes faithful to <Picture 1>`，说完收拢为原版浅笑停稳。

---

## 五、阶段 D：动画内容创作（单人/多人｜3–10 秒）

先了解或动态提案方案，再按以下调度底线输出：
1. 代码块外附 2 行导演注释（`戏核` + `设计`）。
2. **三套方向分离**：世界光源方向 / 角色自身 `anatomical left-right` / 画面 `image-left-right`。
3. **运镜动静分流**：定点或展示运镜用单一轨迹 + `eases smoothly to a steady stop`；连续行进式生活记录镜保持人镜全程不间断行进。
4. **物理防崩**：衣发/耳饰写清`驱动源 → 锚定 → 滞后 → 阻尼落定`；手脚交互用 `anatomical left/right` 明确四肢分工；连脚丝袜用一体封闭词条。
5. **多人标签**：按角色依次建 `<Subject 1..N>`（各自在定义内部引用对应 `<Picture 1..N>`，纯角色设计图绝不单独建 `<Picture N>` 行），画风 `<Subject N+1>` 放最后。

---

## 六、六段式骨架与官方全参考规范（`<Audio N>` / `<Picture N>` 作用域）

> **官方全参考核心铁律**：
> - **`<Picture N>` 作用域（防视频首帧大脸鬼影）**：生图（阶段 A / B）中 `<Picture 1>` 充当排版/构图锚点可单独建行；生视频（阶段 C / D）中仅当 `<Picture N>` 确实充当 `[Shot 1]` 的**真实首帧/关键帧/尾帧**（如阶段 C 预设 1/3 的胸像直出，镜头内用原生句式 `the shot begins from <Picture 1>` / `the shot's keyframe corresponds to <Picture N>` / `the shot ends on <Picture N>`）时才单独建行；四视图/角色设计图仅用于定义外观时**绝不单独建 `<Picture N>` 行与 `retention` 行**，只在 `<Subject N>` 定义内引用。
> - **官方前缀与枚举**：`summary` 开头带官方任务前缀（如 `[reference generation]`、`[keyframe completion]`、`[reference generation + audio reference]`、`[video editing + reference generation + audio reuse]`、`[video continuation + reference generation]`），且不引入未定义标签；`retention_analysis` 可视标签严格仅用 `fully_preserved / partially_preserved / attribute_transfer / weak_reference`（**不使用 `preserved` / `newly_generated`**），音频 `<Audio N>` 严格用 `reference / fully_copy / partially_copy / weak_reference`（且本段**严禁出现 `(S1)` 等说话人 ID**）。
> - **音视频独立编号、对话与音效分工**：`<Video N>` 与 `<Audio N>` 编号互不绑定，传带声视频不会自动生成 `<Audio N>`；音色参考写 `<Audio 1> is the voice-timbre reference for <Subject 1> (S1).`（不抄目标台词），复用原音轨/BGM 写明 reuse 并用 `audio reuse`。`detailed_description` 在 `[Shot 1]` 之前先写 1–2 句整体画风与布光定调，**单镜内部用自然连贯的播放顺序叙事（不写硬秒数分段，时间戳仅用于多镜切点 `[Shot N] At MM:SS.mmm`）**；对话用 `<Subject 1> (S1) says, <d>[Chinese] 台词原文</d>`（仅保留 `, . ? !` 基础标点，画外音写 `<Subject 1> (S1) off-screen`，非主体说话人用稳定声音描述 + `(S2)`，跨镜/截断用 `<scenetrans>` / `<cutoff>`，对口型不新建 `(Sx)`）；**对话与单点动作同步音效只留在 `detailed_description`**，`overall_soundscape` 只汇总贯穿全片的环境底噪与持续物理底声。

```txt
subject_definitions:
<Picture 1> is ... (Stage A/B image layout anchor, OR Stage C/D true first-frame/keyframe anchor ONLY; OMIT standalone line when <Picture 1> is purely a character design sheet!)
<Subject 1> is the character from <Picture 1> ... (complete factual visual anchors written once + 1 accurate sentence matching original eye contour, lower eyelids & iris motif; omit forehead/chest tacet marks).
<Subject 2> is [paste V4 Plugin A (four-view image) OR V4 Plugin B (video / single portrait) verbatim].
<Audio 1> is the voice-timbre reference for <Subject 1> (S1). / <Audio N> is the synchronized audio track of <Video 1> and is reused in the target video. (optional)

summary:
[official task type prefix] 1 concise paragraph stating duration/task, framing, action/dialogue, and lighting rebuild using only defined labels (Stage B1 four-view must declare original flat lighting completely rebuilt).

retention_analysis:
1 brief line per defined label using official enums only (fully_preserved / partially_preserved / attribute_transfer / weak_reference; Audio uses reference / fully_copy / partially_copy / weak_reference; ZERO Sx IDs in this section).

detailed_description:
1-2 sentences establishing overall style and lighting rig BEFORE [Shot 1].
[Shot 1] [Stage B1 four-view image: A clean horizontal four-view orthogonal character sheet maintaining original framing and generous pure white headroom...]
[Video / B2 portrait: Continuous playback-order narrative with camera, framing, native anchor phrasing (e.g., `the shot begins from <Picture 1>`), concrete visual motion/causality (ZERO per-second timestamps inside a single shot; use `At MM:SS.mmm` only on shot cuts), synchronized single-point Foley, and dialogue in <Subject 1> (S1) says, <d>[Chinese] ...</d> if active.]

overall_soundscape:
N/A for images; continuous diegetic ambience and sustained physical sounds throughout (dialogue and single-point shot Foley stay solely in detailed_description).

non_diegetic_music:
N/A for images; concise instruments/tempo/mood OR pure-positive musical silence for candid natural audio (or note reused <Audio N> score if applicable).
```

---

## 七、实战翻车速查表（V4 全实测坑点）

| 现象 | 病根定位 | 一键修法 |
|---|---|---|
| **面部出硬边阴阳脸 / 游戏 SDF 劈脸** | 写了游戏引擎着色词（如 `game`）、硬侧光对比或缺正面高键柔光护脸（或底模自带硬边先验） | 切换 V4 4 层柔光底座（正面大面积高键漫射柔光 + 抬黑低反差大羽化，投影只落极外颊缘与颈部）；底模优先 `singularity x 10eros` 或 `b25-49` |
| **视频第 1 帧闪现四视图大脸特写** | 给纯角色参考图单独建了 `<Picture 1>` 条目和 `retention` 行，引擎把它当成了镜头首帧锚点 | 视频里四视图仅用于定义角色外观时，彻底删掉独立的 `<Picture 1>` 定义行与 `retention` 行，只在 `<Subject 1>` 定义内部引用 `<Picture 1>` |
| **四视图重塑后人物形象/脸型/表情走形** | 删掉了与原图对齐的 `Wuthering Waves-style` 原生画风锚点，或硬塞了统一嘴型/腮红词强行触发画风迁移 | 保留 `flagship Wuthering Waves-style 3D anime rendering` 原生画风锁，声明 `faithfully preserving the exact facial structure, brow angle, original mouth shape and expression of <Picture 1>`，只做光影升级 |
| **刘海在眼皮投下硬黑影 / 人物眉眼变凶走形** | 用了硬聚光灯描述导致刘海硬阴影压眼，或用 `sharp` 形容眼型放开了五官漂移 | 改用**大柔光箱主光（`large broad soft diffused 45-degree upper-right studio softbox key light`）** 消除硬刘海黑影；眼型不用 `sharp`，`<Subject 1>` 在 `retention_analysis` 用 `fully_preserved` 锁死原图五官与表情 |
| **鼻子阴影太大块 / 显得大鼻子** | 文字中出现了 `nose shadow` 描写，触发文本注意力把鼻影画成一大块 | 彻底删掉所有鼻影文字描写，改写 `keeping both eyes, the petite anime nose, and the entire front plane evenly bright`，让投影只落在极外颊缘与下巴下方颈部 |
| **面部发平像 2D 纸片 / 嘴变大** | 沿用了纯 2D 鼻嘴词条拉宽了嘴角 | 使用 V4 插件：保留原生嘴宽比例（`compact natural mouth proportion faithful to <Picture 1>`）+ 抬黑丝滑暗部与 1/4 黑柔峰值微晕染 |
| **角色变硅胶娃娃 / 塑料人偶** | 写了离线光追 CG、颧骨/眼窝/鼻梁 3D 雕刻或写实 3D 嘴部词 | 删掉写实解剖雕刻与光追 CG 词，死守 `clean stylized anime facial planes` 与原生画风底座 |
| **四视图原图直出** | 跨段复读 `exact 1:1 / strictly locked / identical` 锁死像素，或 `summary` 漏写完全重布光 | 删掉锁像素词，恢复四段 `completely rebuilt` 强声明 + 插件 A 大柔光箱 45° 立体光影 |
| **四视图放大切头 / 坍缩成大脸** | 把脸部布光塞进 `[Shot 1]` 开头且漏写 `four-view orthogonal character sheet` | 所有布光移到 `[Shot 1]` 之前，`[Shot 1]` 首句定调 `A clean horizontal four-view orthogonal character sheet... maintaining generous pure white headroom` |
| **眼睛画大变圆 / 瞳孔糊丢** | 缺几何级下眼睑弧度锚定或近景堆砌亢奋情绪词 | 在 `<Subject 1>` 按原图写清横向眼型与下眼睑弧度，近景保持 `relaxed eyelids` |
| **额头声痕 / 胸口印记 / 美人痣变形** | 用文字描述了印记触发文本覆盖 | 彻底删掉文字描写，零文字留白交由 `<Picture 1>` 静默继承 |
| **360° 到 180° 倒转 / 丝袜分趾** | 高权重 LoRA 锁死正面 / 描写分趾 | 调低或关 LoRA / 丝袜锁 `one unified, unbroken rounded closed-toe sheer nylon sheath` |

代码块外留一空行附阶段引导：
- **阶段 A**：`已生成 V4 四视图提示词。出图满意后可发我继续做“光影重塑（阶段 B）”。`
- **阶段 B**：`已生成 V4 生图提示词。出图满意后可直接发我进入“角色展示预设（阶段 C）”或“动画创作（阶段 D）”。`
- **阶段 C**：`已生成 V4 展示视频提示词。如需微调动作/光影或进入自由动画创作（阶段 D），直接告诉我。`
- **阶段 D**：`已生成 V4 动画视频提示词。如需调整节奏、更换方案或接续下一镜，直接告诉我。`
