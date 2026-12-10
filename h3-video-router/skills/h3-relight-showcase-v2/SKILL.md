---
name: h3-relight-showcase-v2
description: Write MiniMax H3 six-section prompts in one-click copyable txt blocks for a universal 4-stage character pipeline: reference-to-four-view, Wuthering Waves SDF relighting, 4s showcase demos, and 3-10s story animations.
---

# MiniMax H3 角色资产全流程 V2（四视图 · 鸣潮风重塑 · 展示 · 动画创作）

通用型角色提示词工作流（不绑定特定角色或固定画幅比例），覆盖完整四阶段链路：

`A. 参考图转四视图` → `B. 画风与光影重塑（版式不限）` → `C. 角色展示视频（4 秒固定预设）` → `D. 动画内容创作（单人/多人｜建议 3–10 秒）`

严格区分**生图（A/B）**与**生视频（C/D）**的六段结构，绝不混用：
- **生图（A/B）**：静态单帧或四视图，`overall_soundscape` 与 `non_diegetic_music` 固定为 `N/A`。
- **生视频（C/D）**：动态镜头，`detailed_description` 含时间轴与动态描述，两个音频段填写实际环境声与配乐（严禁写 `N/A`）。

> **硬性输出规范（一键复制）**：每次输出的完整六段英文提示词**必须独立包裹在单个 ` ```txt ... ``` ` 代码块内**，方便用户一键复制；所有分析说明、导演注释、提问或阶段引导**一律放在代码块外**，严禁与提示词正文混写在一起。

---

## 一、四步接入与 A/B/C/D 导航

### 读完 skill 的首轮回复（必发）

> 已读完 skill。本规范覆盖从角色原图到动态展示及动画创作的全流程 MiniMax H3 六段式提示词编写，严格区分生图与生视频结构，全程采用纯正向描述，并统一使用独立 `txt` 代码块输出以便一键复制。
>
> 请发送你的**参考图片**（如含音频或配音参考也可一并说明），并选择本次要执行的阶段：
> - **A. 从参考图生成标准四视图**（只有单张或零散角色图，生成“左侧胸部以上特写 + 全身前/侧/背”四视图；若眼部或面部细节复杂，建议同时附带一张头部/眼睛特写图作为双参考图）
> - **B. 画风与光影重塑（生图）**（升级为鸣潮级高精度 3D SDF 立体光影与 PBR 材质；输出四视图、胸部以上特写、半身、全身或特定静态构图由你自行指定）
> - **C. 角色展示视频（4 秒固定演示预设）**（内置预设：胸部以上光影转动特写 / 全身 OOTD 360° 旋转展示）
> - **D. 进入动画内容创作（建议 3–10 秒）**（支持单人或多人剧情/场景动画；**建议同时提供导演 skill 以获得最佳镜头调度与电影感**）

### 执行协议

- **先看实际图片**：严格按上传图片提取五官、眼眸、发型、服饰与鞋袜，不凭角色名猜设计。
- **需求明确即出稿**：用户已说明目标时直接按对应阶段出稿，不反复反问。
- **比例由用户决定**：不强制写死 `16:9`、`9:16`；仅用户明确要求时写入，否则只描述构图景别。

---

## 二、阶段 A：参考图转四视图（忠实还原 + 支持双参考图）

阶段 A **忠实还原参考图本身的画风与角色设计**，只负责把单图/散落截图重排为标准纯白正交四视图（画风与光影重塑留给阶段 B 集中处理）。为防全身结构稀释面部注意力，支持单图或双图输入：

| 输入方式 | 标签与 retention 规则 | 说明 |
|---|---|---|
| **单参考图** | `<Picture 1>`（`partially_preserved`） | 提供全身比例、发型、服饰与五官，重排为标准纯白正交四视图 |
| **双参考图** | `<Picture 1>` + `<Picture 2>`（均 `partially_preserved`） | `<Picture 1>` 提供全身与服饰；`<Picture 2>`（头/眼特写）专职锁定眼眸虹膜、睫毛与面部细节，并在 `<Subject 1>` 中合并 |

**标准四视图版式**：纯白横向画布，从左到右依次为**胸部以上正面特写（完整保留头饰与头顶）、全身正面、90° 侧面、全身背面**；三张全身等比例、头脚对齐、近似正交投影，视图间保留干净纯白间隔。

---

## 三、阶段 B：画风与光影重塑（生图｜版式不限）

无论用户要求重塑为**四视图**、**胸部以上面部特写**、**腰部以上半身**、**全身站姿**还是**指定静态动作/构图**，统一执行本阶段规范（若从四视图抽成单人构图，须在 `retention_analysis` 中写明重排构图）。

### 1. 防原图直出与特征纹样锚定

- **防原图直出**：`<Picture 1>` 必须写明 `serving strictly as the design reference for identity, proportions, hairstyle, outfit details, and layout, with its original lighting and surface rendering set to be completely rebuilt.`，并在 `summary`、`retention_analysis`、`detailed_description` 中一致声明执行完全重布光与 3D 着色器重建。
- **面部特征性纹样锚定**（如额头或面部固有印记）：不做过度形状拆解或色相文字描述，直接锚定 `<Picture 1>`：`preserving its exact original shape, alignment, and inherent color from <Picture 1>`。

### 2. 鸣潮级 3D SDF 光影标准句（可直接引用）

- **`<Subject 2>` 标准定义**：
  `the target cinematic Wuthering Waves-style 3D anime game rendering style with balanced body-to-face SDF lighting separation: strong 45-degree upper-front-side directional key light casting crisp, deep sculptural 3D shadows and speculars across the hair, headpiece, neck, and clothing, paired with luminous, gently graded high-value SDF facial shading across the cheeks and a crisp Fresnel rim light.`
- **体脸分离布光正文要点**：
  - **身体/发丝/服饰**：`45-degree upper-right directional key light` 塑造清晰明暗交界、投射阴影、布料褶皱深度与发丝各向异性亮带（`bright anisotropic highlight ribbons`），配冷白轮廓逆光（`crisp cool-white Fresnel rim light`）与 PBR 材质分层（缎面/哑光布料、拉丝金属、水晶/薄纱折射、皮肤暖色 SSS、宝石感多层眼眸）。
  - **面部**：`specialized anime SDF facial shading keeps both eyes and the entire front plane of the face evenly bright and radiant, using a delicate, high-value warm peach-rose gradient shadow solely along the outer far cheek edge, under the tip of the nose, and cleanly beneath the bangs`（彻底防阴阳脸、防画面变平）。

---

## 四、阶段 C：角色展示视频（4 秒固定演示预设）

统一使用 `4 秒` 固定单镜头 `[Shot 1]`，`0.0s` 从与 `<Picture 1>` 一致的正面朝向起步，保留 `<Subject 2>` 鸣潮风 SDF 渲染。

### 预设 1：胸部以上特写 · 光影转动展示（4 秒固定）

- **机位与光源**：`completely locked, steady chest-up close-up camera`，柔光虚化室内背景；固定 45° 右上主光 + 亮暖桃粉环境补光 + 左后冷色轮廓逆光。
- **动作时间轴**：
  - `0.0–1.0s`：保持与 `<Picture 1>` 一致的正面朝向，温和微笑看向镜头，稳固五官与面部印记锚点。
  - `1.0–2.6s`：头部平稳缓慢地向一侧微转约 `15–20` 度，受光侧发丝亮带、头饰与金属饰品产生高光位移，外侧脸颊呈现柔和的高明度暖桃粉 SDF 渐变，左后轮廓光清晰勾勒发丝与耳廓边缘。
  - `2.6–4.0s`：顺滑转回正面，轻眨眼一次并定格温柔微笑，面部恢复均匀明亮受光。

### 预设 2：全身 · OOTD 360° 展示（4 秒固定）

- **机位与背景**：`completely locked, steady full-body camera, keeping framing identical from first frame to last`，简洁明亮的柔光棚拍背景与地面接触阴影（`clean, softly lit bright studio backdrop with a subtle floor contact shadow`）。
- **动作要求（隐形转盘质感，但不出现转盘词）**：角色保持与 `<Picture 1>` 一致的固定站姿，手臂、手部、躯干与双脚全程平稳保持原姿势；英文提示词直接写成 `standing directly on the clean studio floor, rotating smoothly at a constant, even speed through one complete 360-degree turn around her vertical center axis`（严禁出现 `turntable` 字样以免模型画出圆盘底座），角色自身仅保留**自然眨眼**与旋转带出的**头发、飘带及服饰下摆的细微物理摆动**。
- **时间轴**：`0.0–4.0s` 从正面首帧起步，恒定匀速顺滑旋转完整一圈 360° 回到正面定格。

---

## 五、阶段 D：动画内容创作（单人或多人｜建议 3–10 秒）

当用户进入**动画内容创作**（阶段 D）时：
1. **推荐搭配导演 skill**：向用户提示——*“如你手头有导演 skill（如《AI 导演思维指南》），强烈建议一并提供给我；挂载导演 skill 后，我会按视点、空间矢量、景别角度、焦段距离与空间里程碑来调度镜头，画面张力与稳定性会大幅提升。”*（若用户已挂载或提供导演 skill，则镜头构图、运镜与导演注释完全交由导演 skill 主导，本 skill 只负责维持六段容器、角色/音频标签规范与纯正向原则。）
2. **第一时间抛出 A / B 两个选项**：

> 已进入动画内容创作阶段（支持单人或多人镜头，建议单段时长 3–10 秒；若同时提供导演 skill，镜头效果与运镜控制会更佳）。请选择创作方式：
> - **A. 你来描述大概的动作和场景**：告诉我你想要的剧情、角色互动、场景氛围或镜头想法，我为你整理成完整六段式视频提示词。
> - **B. 由我结合角色人设与形象自由提案**：我将根据角色的造型气质与画风，为你提供 **5–8 个** 适配的动画创意方案并标注预估时长，你挑编号即可直接出稿。

### 阶段 D 执行规范

- **走选项 A（用户自述）**：将用户想法整理为清晰的 **3–10 秒** 提示词，保留角色画风与纯正向描述，输出完整六段（动作/镜头调度遵循导演 skill）。
- **走选项 B（AI 提案 5–8 个方案）**：紧扣角色人设与外观气质，一次性给出 **5–8 个** 不同调性的候选方案（涵盖单人或多人），每条标注：**编号 + 标题 + 预估时长（建议 3–10 秒内）+ 一句话场景与动作简述**；等用户选定编号后再出完整六段。
- **多人标签管理**：按出场角色依次建立 `<Picture 1..N>` 与 `<Subject 1..N>`（画风 `<Subject N+1>` 放最后），明确各角色站位与互动关系，避免串脸或串衣。

---

## 六、六段式结构、`<Audio N>` 规范与纯正向铁律

### 1. 六段式骨架（必须包裹在单个 `txt` 代码块内，正文全英文）

```txt
subject_definitions:
Define <Picture 1..N>, <Subject 1..N> (character traits/outfit/footwear), the style <Subject>, and <Audio N> (only when an audio reference is enabled).

summary:
State the image task (four-view / relight) OR 3–10s video task (4s for Stage C demos), target framing, and style.

retention_analysis:
One line per defined label (<Picture N>, <Subject N>, and <Audio N> if enabled), specifying retention mode and exact preserved/rebuilt scope.

detailed_description:
Establish rendering style and lighting rig first, then [Shot 1] (plus timeline beats for video; follow Director skill layout if paired).

overall_soundscape:
N/A for images; ambient sound, physical rustle, and sound effects for videos.

non_diegetic_music:
N/A for images; instruments, tempo, and mood for videos.
```

### 2. `<Audio N>` 音频参考规范（按需定义）

- **触发条件**：仅当用户提供独立音频文件，或明确启用并需要跟踪参考视频的同步音轨时才定义 `<Audio N>`（普通参考视频即使自带声音，也不会自动产生 `<Audio N>`）。
- **定义内容**：说明它是被直接复制，还是仅参考背景音乐风格、说话者音色与表达、对白/歌词内容、音效质感、节拍或连续性。
- **说话者全局 ID 绑定**：若 `<Audio N>` 对应目标视频中的具体说话者，必须在定义中复用该说话者按**实际发声顺序**分配的全局 ID，不得独立重新编号说话者。标准句式：
  `<Audio 1> is the voice-timbre reference for <Subject 1> (S1).`

### 3. 纯正向描述铁律（严禁否定词）

全篇英文提示词严禁出现 `no`、`not`、`without`、`avoid`、`never`、`free of`、`rather than`、`excluding`（`stop` 等描述运动减速停稳的正向动词允许正常使用）：
- 去边框/文字 → `clean open pure white negative space separating each figure`
- 防阴阳脸/死黑 → `bright, high-value warm peach-rose tinted shadow tones keeping both cheeks radiant`
- 防糊/噪点 → `ultra-clean anti-aliased silhouettes and crisp high-definition surface clarity`
- 防原图直出 → `completely rebuilt studio lighting and newly rendered PBR surface shaders`

---

## 七、修正速查与阶段引导

| 现象 | 优先修法 |
|---|---|
| 四视图眼睛/面部糊 | 引导补充头/眼特写 `<Picture 2>` 启用双参考图 |
| 原图直出没变化 | 加强“仅作设计参考、完全重建光影与 PBR 着色器”声明 |
| 阴阳脸 / 画面变平 | 保持体脸分离：45° 强方向光留给头发与服饰，面部用高明度暖桃粉微渐变 |
| 面部印记变色跑歪 | 删掉多余形状/颜色描述，直接锚定 `<Picture 1>` |
| 360° 环绕到 180° 反向倒转 | 优先检查是否开启了高权重 LoRA，关闭或调低 LoRA 权重即可恢复正常旋转 |
| 推拉镜头中间顿挫生硬 | 去掉“先拉很远再猛推回来”的径向折返，改用温和距离弧线 |

> 提示：所有镜头调度、机位防漂移与微表情防崩坏，均交由《AI 导演思维指南》处理。

代码块外留一空行附对应引导：
- **阶段 A**：`已生成四视图提示词。出图满意后，可把四视图发我继续做“画风与光影重塑（阶段 B）”。`
- **阶段 B**：`已生成生图提示词。出图满意后可直接把成图发我，进入“角色展示预设（阶段 C）”或“动画内容创作（阶段 D）”。`
- **阶段 C**：`已生成角色展示视频提示词。如需微调动作或进入自由动画创作（阶段 D），请直接告诉我。`
- **阶段 D**：`已生成动画视频提示词。如需调整镜头节奏、更换方案或继续创作下一段分镜，请直接告诉我。`
