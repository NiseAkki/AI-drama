---
name: h3-ar-realworld
description: Write official Ref2VA-compliant MiniMax H3 six-section prompts for AR / mixed-reality compositing: user-shot real videos or photos fused with anime character sheets, preserving raw real-world footage and V4 4-layer soft-diffusion lighting.
---

# MiniMax H3 实景 AR 角色降临 V1（全参考官方规范定稿）

将二次元/游戏角色以 **V4 4 层柔光弥散二次元 3D 质感**无缝融入用户实拍现实世界的通用全参考提示词规范，支持两种底片输入：
- **模式 A｜实拍视频**：`<Video 1>`（源实拍视频，支持直接改造 `video editing` 或结尾无缝续写 `video continuation`）+ `<Picture 1>`（角色参考图，仅在 `<Subject 1>` 内部引用）+ 可选 `<Audio N>`（音色参考或同步原音轨复用）。
- **模式 B｜实拍照片**：`<Picture 2>`（实拍照片，锁首帧/固定构图时单独建 `<Picture 2>` 行；自由换机位参考时归入 `<Subject 2>`）+ `<Picture 1>`（角色参考图，仅在 `<Subject 1>` 内部引用）+ 可选 `<Audio N>`（音色参考）。

> **核心初心**：**100% 守住用户实拍世界的真实感**——保留底片原本的曝光、白平衡、色彩与真实镜头感，不给实景强加电影滤镜、篡改时段或强行虚化；AR 高级质感来自角色与现实光场、曝光曲线及阴影的严丝合缝物理咬合。

> **执行铁律**：
> 1. **一键复制**：完整六段英文提示词（仅 `<d>` 内台词与画面可见文字保留原语言）独立放进单个 ` ```txt ... ``` ` 代码块；说明、素材槽位与导演注释放代码块外。
> 2. **防首帧大脸鬼影铁律（官方 `<Picture N>` 作用域）**：角色四视图/立绘仅用于定义角色外观，**严禁在 `subject_definitions` 和 `retention_analysis` 单独创建 `<Picture 1>` 条目**，仅在 `<Subject 1>` 定义内部引用 `<Picture 1>`。
> 3. **先看素材再动态创作**：写词前必须先查看实景底片与角色参考图，所有场景细节、尺度参照与交互提案均基于用户实际素材动态生成；额头/面部/胸口固有印记与鼻部阴影零文字留白，交由参考图静默继承。
> 4. **高准确高信噪比 + 正向表达**：不设机械字数上限，保证准确有用信息完整落地且避免跨段复读；不写负面提示词（Negative Prompt 风格），用正向描述明确想要的画面、光影与状态。

---

## 一、首轮协作协议

用户首轮未给全素材或想法时，简短确认并收集以下 4 项（已给全则跳过问答，直接审片出词）：

> 已读完《MiniMax H3 实景 AR 角色降临 V1（全参考官方规范定稿）》。请发我以下信息即可开始：
> 1. **实景底片**：实拍视频（`<Video 1>`，可选原片改造或结尾续写）或实拍照片（`<Picture 2>`）；
> 2. **角色参考图 `<Picture 1>`**（支持完整四视图）与角色设定身高；
> 3. **交互想法**：直接说明想做的动作/台词与拍摄节奏，或由我看完实景底片后为你动态提案；
> 4. **音频偏好**：是否挂载 `<Audio N>`（角色音色参考 / 复用实拍原环境音轨；默认纯实景收音、无背景音乐）。

---

## 二、审片与创作五项通用原则

1. **实景保真与物理光学咬合**
   - 原汁原味保留底片的色彩、曝光、白平衡与自然镜头感（若底片含文字水印或界面标识，正向描述为干净自然的原始表面）。
   - 角色严格吃进底片的同一曝光曲线、色温与投影质感，配齐扎实的接触面 AO 阴影，光滑表面补足微弱漫反射。
2. **四视图隐式锚定与原生五官保真**
   - 直接在 `<Subject 1>` 内部引用完整四视图 `<Picture 1>`，保留角色真实头身比、多面服设、原版眼眶轮廓、下眼睑弧度、原版嘴宽与虹膜特征（不在文本里写 `chest-up portrait` 避免诱发远/中景自动切特写）。
   - 保留与参考图同源的二次元 3D 渲染风格，正面由大面积高键柔光均匀护脸（零鼻影描写防大鼻子），近景说话或微笑保持眼睑放松。
3. **动态实景尺度标尺（防巨人症与大头娃娃）**
   - 不孤立写数字身高，而是现场提取底片中真实可见的建筑或物体作为参照，动态锚定角色的落脚深度、躯干参照位置与顶部留白，并结合角色实际头身比做整体约束。
4. **物理交互空间几何**
   - 涉及物体交互时，先判断物体交互后的实际画面方位与开合/受力方向，再准确映射角色自身的 `anatomical left/right` 肢体接触与物理反馈。
5. **机位与运动动静分流（防定点镜自动急推/切特写）**
   - **完全固定静止机位**：将 `<Picture 2>` 设为全片固定构图锚点，在 `[Shot 1]` 首句硬锁静止机位、恒定焦段、恒定物距与前景/背景地标不变，明确声明即便角色抬头/转头说话也保持完全静止原构图，同时去掉 `handheld` / `chest-up portrait` 及微距特写诱因词；
   - **连续行进式生活记录**：`<Picture 2>` 作开篇实景视角锚点，保持人镜全程不间断自然行进与手持呼吸微晃，角色在移动中自然互动或回眸，不做生硬刹停摆拍。

---

## 三、官方全参考六段式结构与渲染底座

### 1. `<Subject 2>` 渲染底座（V4 4 层柔光弥散底座；若场景单独建 `<Subject 2>` 则顺延为 `<Subject 3>`）
```txt
<Subject 2> is a fusion of photorealistic real-world lighting and flagship Wuthering Waves-style 3D anime rendering: clean stylized anime facial planes illuminated evenly by broad, soft high-key diffused frontal fill keeping both cheeks and the petite anime nose luminously cohesive (with soft feathered warm peach-rose shadow falloffs resting cleanly along the far outer cheek edge and beneath the chin onto the neck), faithfully preserving the exact facial structure, compact eye size, original eyelid geometry, and compact natural mouth proportion of <Picture 1> with clear luminous inner irises, semi-translucent hair-over-brow bangs, segmented anisotropic hair highlight ribbons, gentle ambient light wrap bleeding softly along hair rims, shoulders, and clothing silhouettes, soft low-contrast airy tonal curve with gently lifted silky shadows, physical ambient occlusion, crisp metallic and translucent crystal specular refraction, subtle 1/4 Black Pro-Mist creamy peak halation, and ultra-clean flagship 3D clarity.
```

### 2. 官方全参考核心铁律
- **标签与帧锚点**：`<Picture 1>` 仅在 `<Subject 1>` 内引用、绝不单独占行；`<Picture 2>` 仅在充当首帧/关键帧/固定构图锚点时单独建行，并在镜头内用官方原生句式接入（`the shot begins from <Picture 2>` / `the shot's keyframe corresponds to <Picture 2>` / `the shot ends on <Picture N>`）；仅作自由场景参考时归入 `<Subject 2>`。
- **`summary` 任务前缀（多关系用 `+` 拼接）**：
  - 模式 A：`[video editing + reference generation]`（紧跟 `The target video is an edited version of <Video 1>.`）或 `[video continuation + reference generation]`；
  - 模式 B：锁首帧/构图锚点用 `[keyframe completion + reference generation]`；自由参考场景用 `[reference generation]`；
  - 叠加音频：参考音色加 `+ audio reference`；复用实拍原音轨或 BGM 加 `+ audio reuse`。摘要内只用已定义标签。
- **`retention_analysis` 官方枚举**：可视标签仅用 `fully_preserved / partially_preserved / attribute_transfer / weak_reference`；音频 `<Audio N>` 仅用 `reference / fully_copy / partially_copy / weak_reference`；**本段严禁出现 `(S1)` 等说话人 ID**。
- **音视频独立编号与语音规则**：`<Video N>` 与 `<Audio N>` 编号独立，传带声视频不会自动生成 `<Audio N>`；需复用实拍原环境音轨时显式定义 `<Audio N> is the synchronized audio track of <Video 1> and is reused in the target video.`；音色参考写 `<Audio N> is the voice-timbre reference for <Subject 1> (S1).`（不抄目标台词）。
- **`detailed_description` 与音效分工**：`[Shot 1]` 之前先写 1–2 句整体画风与实景光影定调；**单镜内部不写硬秒数分段**（时间戳仅用于多镜切点 `[Shot N] At MM:SS.mmm`），用自然连贯的播放顺序叙事；对话写 `<Subject 1> (S1) says, <d>[Chinese] 台词</d>`（仅留 `, . ? !` 基础标点，删波浪号；画外音写 `<Subject 1> (S1) off-screen`；非主体说话人如第一人称自己用稳定声音描述 + `(S2)`；跨镜/截断用 `<scenetrans>` / `<cutoff>`；对口型不新建 `(Sx)`）。**对话与单点动作同步音效只留在 `detailed_description`**，`overall_soundscape` 只汇总贯穿全片的环境底噪与持续物理底声（若复用 `<Audio N>` 环境层在此说明）。

```txt
subject_definitions:
<Video 1> or <Picture 2> is the source real-world video (Mode A) / opening viewpoint or fixed static framing anchor for [Shot 1] (Mode B), detailing visible scale landmarks and untouched raw exposure, white balance, and colors. (When Mode B is a free scene ref, define <Subject 2> from <Picture 2> instead.)
<Subject 1> is the anime character from <Picture 1> (height & head-to-body ratio, exact facial structure, eye geometry, irises, compact mouth, and complete factual outfit written once; omit chest-up portrait wording and tacet marks).
<Subject 2> is [paste V4 4-layer soft-diffusion rendering base above]. (named <Subject 3> when scene uses <Subject 2>)
<Audio 1> is the voice-timbre reference for <Subject 1> (S1). / <Audio N> is the synchronized audio track of <Video 1> and is reused in the target video. (optional)

summary:
[official task type prefix] (Mode A edit starts with: The target video is an edited version of <Video 1>.) 1 concise paragraph summarizing duration, aspect ratio, AR compositing, scale, core action, and reference roles using only defined labels.

retention_analysis:
<Video 1> or <Picture 2> ([Shot 1] source edit / framing anchor): partially_preserved - ...
<Subject 1> (appears in [Shot 1]): fully_preserved - ...
<Subject 2> (appears in [Shot 1]): fully_preserved - ...
<Audio 1>: reference / partially_copy / fully_copy - ... (ZERO Sx IDs in this section).

detailed_description:
1-2 sentences establishing overall authentic real-world AR style, untouched exposure/white balance, and physical optical grounding BEFORE [Shot 1].
[Shot 1] Continuous vivid playback-order narrative (ZERO per-second timestamps inside a single shot; use `At MM:SS.mmm` only on shot cuts), starting naturally (e.g., `the shot begins from <Picture 2>`), locking static or continuous camera feel, dynamic scale landmarks, concrete visual actions & anatomical limbs, preserved facial/eye geometry, synchronized single-point Foley, and dialogue in <Subject 1> (S1) says, <d>[Chinese] ...</d>.

overall_soundscape:
Continuous real-world ambience and sustained physical background sounds throughout the video (dialogue and single-point shot Foley stay solely in detailed_description; note copied <Audio N> ambience layer here if reused).

non_diegetic_music:
Complete musical silence throughout; purely authentic real-world acoustics and grounded ambience carry the entire audio track (or note reused <Audio N> score if applicable).
```

---

## 四、通用翻车速查表

| 常见偏差 | 病根 | 修法 |
|---|---|---|
| **第 1 帧闪现大脸特写 / 强行切出四视图** | 给角色参考图单独建了 `<Picture 1>` 条目和 `retention` 行，引擎把它当成了镜头首帧锚点 | 彻底删除独立的 `<Picture 1>` 定义行与 `retention` 行，只在 `<Subject 1>` 定义内部引用 `<Picture 1>` |
| **失去真实感、变电影/动画风** | 给实景叠加了改时段、调色滤镜或强虚化 | 去掉实景滤镜与虚化修饰，严格锁定原片曝光、白平衡与自然景深 |
| **人物走形 / 硅胶娃娃 / 2D 纸片 / 阴阳脸** | 删了原生画风锁、写了写实面部雕刻、用了 2D 线稿嘴或强单侧硬光 | 死守 V4 4 层柔光底座（原生画风锁 + 正面高键柔光护脸 + 抬黑丝滑暗部 + 1/4 黑柔峰值微晕染） |
| **鼻子阴影太大块 / 显得大鼻子** | 文字中写了鼻侧阴影，触发文本注意力将其放大成块 | 彻底删掉鼻影描写，只写正面高键柔光均匀覆盖双颊与小巧鼻部，投影仅落在下巴下方颈部 |
| **眼睛未对齐原图 / 变圆** | 缺原版眼型几何锚定或近景表情词过度夸张 | 在 `<Subject 1>` 如实描述原版眼眶与下眼睑弧度，近景保持眼睑自然放松 |
| **比例失调（过高或大头）** | 未绑定实景参照物或缺少头身比与落脚深度约束 | 现场选取底片参照物锚定落脚深度、躯干对齐与顶部留白，并写明真实头身比 |
| **定点远/中景镜头突然自动急推/切特写** | 未把 `<Picture 2>` 设为全片固定构图锚点，或写了 `chest-up portrait`、`handheld` 及耳坠/眼睑微距词诱发切近景 | 把 `<Picture 2>` 设为 `[Shot 1]` 全片固定构图锚点，删掉 `chest-up portrait` 与 `handheld`，声明角色抬头/说话时也保持静止原构图 |
| **跟拍生硬刹停像摆拍** | 连续行进镜头误写了停步收束或硬切秒数顿挫 | 去掉镜内硬秒数与停步词，改为人镜全程不间断自然行进中连贯互动或回眸 |
| **物体交互别扭 / 穿模** | 空间方位与角色自身左右映射混乱 | 先确定物体交互后的画面落位，再对应写明角色 `anatomical left/right` 肢体动作 |

---

代码块外引导句：
`已生成符合全参考官方规范的实景 AR 提示词。实测后如发现首帧构图、眼型对齐、空间比例、光学咬合或运动节奏需要调整，直接发反馈给我即可针对性微调。`
