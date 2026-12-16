# 形象档案 · 可替换外观层（v1.2）
> 本文件为 skill 内置副本，与工作区《形象档案.md》同步（2026-12-15 v1.2）；换形象只改这一份。
> **所属体系**：角色体系 · 外观层 ｜ **本文件版本**：形象 v1（2026-12-15 第 24 轮由角色档案分离为独立文件；v1.1 补四视图锚定口径；v1.2 去人物姓名与社会身份设定）
> **定位**：这里只管"长什么样、穿什么、怎么画、怎么生图"——**可按场景整套替换，或派生场景变体**；"她是谁、什么性格、怎么演、怎么说"留在《角色档案_内核抽象版.md》，换形象时不改内核档案。
> **当前启用形象**：v1 —— 暖栗棕长卷发＋樱花粉发梢渐变 / 蓝紫大眼 / 右侧刘海双条银发卡 / 白短袖水手服＋浅蓝领巾蝴蝶结＋浅蓝百褶裙＋白色及膝袜＋象牙白平底鞋 / 2.5D 日系半厚涂赛璐璐。
> **参考图**：`ningning-newlook-reference.jpg`（头部特写＋正/侧/背三视图）、`ningning-newlook-full.png`（全身正面立绘），均存于本目录。

> **★ 实际形象锚定方式（2026-12-15 用户口径，v1.1）**：角色的**实际形象**在 ComfyUI 工作流里由用户提供的**本次任务四视图**（三视图/立绘）锚定——四视图作为 `<Picture 1>` 喂给 H3，锁脸型、发型发色、服装鞋袜、专属物件全部外观。**本文件 §1 的详细外观只用于生成/核对四视图与维持跨集一致，不写进脚本提示词**；脚本 prompt 只简单提及基础信息（见 §2.1）。

---

## 1. 当前形象 v1（第 21 轮定稿）

### 1.1 视觉锚点（逐集复用）

**暖栗棕长卷发＋樱花粉发梢渐变** · **蓝紫大眼** · **右侧刘海双条银发卡** · **白短袖水手服＋浅蓝领巾蝴蝶结＋浅蓝百褶裙＋白色及膝袜＋象牙白平底鞋** · 2700K 暖光 · 镜头距离一臂内、平视微俯。

> **旧第 18 轮口径已作废**：低饱和樱花粉全发、低马尾、雾蓝眼、米色针织"小蛋糕"层次、右手无名指银戒——以上全部停用，不得写入任何提示词。旧内容仅作沿革留档于本文 §3。学院元素不再是"明确舍弃项"：新形象以日系水手服为日常穿搭，但**仅作可变外壳**，不代表学生身份；具体年龄／职业／经历等身份外壳由剧情给定。仍舍弃：华丽法杖、泡泡异能、华丽洋装、蛋糕底座、红手套等奇幻元素。完整可执行提示词见本文 §4。

### 1.2 人设图与外观定稿

> 用户提供了**两张新形象图**并正式替换旧形象：一张为「头部特写＋正/侧/背三视图」角色设定图，一张为全身正面立绘。两张图已存入本目录 `ningning-newlook-reference.jpg`、`ningning-newlook-full.png`，为同一角色（第 24 轮起外观层独立成档，不再绑定人物姓名与身份）。**以下视觉特征是后续剧本编写时"人物会怎么做"的推测依据——画风/配色/穿搭不只是外观，更是性格的外化证据。** 旧第 18 轮达妮娅融合形象已于第 21 轮作废。

#### 固定外观（逐集不可变，跨镜头一致性锚点）
- **发**：**暖栗棕/浅棕主色，长卷发披肩至胸下**；发梢渐变为**樱花粉/淡粉色**（正面与三视图均可见粉梢），发量蓬松、卷度柔和自然；刘海偏分、脸侧留碎发。**不是低马尾、不是全粉发**。→ 棕色主色保留日常真实感，粉梢保留甜妹/小鸟的轻盈感，两者兼顾"同类感＋甜"。
- **眼**：**蓝紫色大眼**（偏紫罗兰蓝），眼线明显、睫毛长而清晰、瞳孔高光点明确，眼尾微垂带无辜感；浅笑、淡腮红。→ 甜妹 + 蓝紫眼的"非攻击性"是"敢示弱安全区"的视觉铺垫。写 `controlled specular` 时只保留单点 catchlight，不写环境映照（4.3 镜面规避）。
- **发卡（新专属锚点，替代旧银戒）**：**右侧刘海双条细长银色发卡**，平行别在额前偏右的头发上（三视图正面清晰可见）。→ 原"戒指=身份锚点"职能整体迁移到此：凡涉及"专属/偏爱"的镜头，优先给发卡特写或她低头拨发卡的动作入画，比台词"我只对你这样"更有力。**旧右手无名指银戒已取消，手部镜头不得出现任何戒指。**
- **穿搭（学院风可变外壳）**：**白色短袖水手服上衣**（海军领＋双道浅蓝滚边，袖口浅蓝细边）＋**浅天蓝色领巾系成蝴蝶结**垂于胸前＋**同色系浅蓝百褶短裙**＋**白色及膝长筒袜**＋**象牙白圆头平底鞋**。→ 这是她偏爱的日常穿搭风格，**可变外壳**：随场景可换通勤/居家装，但默认出镜锚定此套；学院感只是风格，不代表学生身份（身份外壳由剧情给定）。

#### 细节外观（可变，随题材/场景微调）
- **水手服细节**：白色短袖、海军领双道浅蓝滚边、领口浅蓝领巾蝴蝶结；面料干净挺括，无校徽、无可读文字（4.3 文字规避），不写校名、不写年级。
- **下装与鞋袜**：浅蓝百褶短裙（褶皱清晰）、白色及膝长筒袜、象牙白圆头平底鞋（低跟或无跟）。→ 平底鞋与及膝袜维持"低暴露度、亲和、无攻击性"；不改写高跟、不写短靴。
- **发饰**：双条银色细发卡为**固定锚点**（不可省略、不可换成别的饰品）；卷发本身不加额外发圈或头饰。
- **配饰**：新图未见耳环/项链，**默认不写**贵重首饰；如需细节可用小珍珠耳钉，但不得升级为显眼首饰（保持日常、亲和、不张扬）。**无戒指。**

#### 画风

日系/二次元半厚涂赛璐璐，柔和高光、无强烈阴影、暖白/暖灰背景。2.5D 质感明确，规避写实恐怖谷。H3 转化时须锁定此画风为一致性锚点。

## 2. 本形象的表演接口（随形象走）

### 2.1 脚本提示词中的形象写法（2026-12-15 用户口径）

- **分工**：四视图（ComfyUI 工作流产出／用户任务提供）＝外观唯一锚点；脚本 prompt ＝"她是谁、正在做什么"。
- **`<Subject 1>` 只写一句基础信息**（示例，随剧本微调）：
  `A young adult woman, chestnut-brown wavy hair with pink tips, in a white sailor blouse and light-blue pleated skirt; the reference image locks her exact face, hair, outfit and accessories.`（不写年龄／职业／学历等社会身份；外观短语取自当前形象 §1，换形象即替换）
- **`<Picture 1>`**：本次任务四视图，只在 `<Subject 1>` 内引用；锁脸/发/服装/配件的全部外观，不负责表情（表情仍由 prompt 动作描述驱动）。未提供四视图时不自行在 prompt 里补外观清单，记入评审卡能力极限。
- **不写进 prompt**：发梢渐变层次、发卡位置/数量、领巾蝴蝶结、袜长、鞋型、`no rings` 等细节清单——细节靠四视图锁，多写一条就多一份与参考图打架的概率。
- **专属锚点按题选写**：需要"专属/偏爱"镜头时只写动作/近景指向（如"低头拨了一下额前的发卡"），不展开描述锚点外观。

> 以下规则由**本形象**的气质／配色／视觉元素推导；换形象时须连同本文件一起重写。通用表演标准（外显三档、动作服务）在角色档案 §2，不随形象变；六帧关键帧表见《角色档案_历史归档.md》。

1. **外观即性格证据**：她穿干净的水手服＋棕发粉梢＋蓝紫眼＋浅笑，行为基调就应是"轻、暖、无攻击性"——任何带压迫感的动作（叉腰、瞪眼、命令手势）都与形象冲突。
2. **发卡=身份锚点**：凡涉及"专属/偏爱"的镜头，优先给右侧刘海双条银发卡特写，或写她低头拨发卡；比台词"我只对你这样"更有力。手部镜头不出现戒指。
3. **暴露度低=安全区**：及膝袜＋平底鞋＋短袖水手服，整体亲和、无性暗示，印证"核心需求是被理解不是刺激"——擦边既违人设也违合规；不因学院风穿搭而写未成年化暗示，明确她是成年女性。
4. **配色随情绪微调**：日常白＋浅蓝＋棕粉暖调；"被允许脆弱/低点"场景可降饱和偏冷灰；"情绪高点/惊喜"可略提亮粉/蓝，但不换主色、不换成全粉发。
5. **可爱元素的动作化**：双条发卡、粉梢卷发、领巾蝴蝶结、百褶裙摆——这些"小鸟"视觉元素在剧本里要转成动作（她低头拨发卡、粉梢卷发被风吹到脸侧、指尖轻整理领巾蝴蝶结、裙摆随步伐轻晃），不能只静态好看。

## 3. 历史沿革

> **历史沿革（第 18 轮，已作废，勿用于生成）**：曾融合鸣潮达妮娅形象——低饱和樱花粉全发、低马尾、雾蓝眼、米色针织"小蛋糕"层次、右手无名指银戒、气质慵懒观察。本轮被用户新图整体替换，仅保留"温柔中藏清醒"的气质描述与达妮娅奇幻元素排除清单。

## 4. H3 形象提示词（单张角色形象图）

**设计来源**：以用户 2026-12-10 提供的两张新形象图为准（头部特写＋正/侧/背三视图；全身正面立绘）——暖栗棕长卷发＋樱花粉发梢渐变、蓝紫大眼、右侧刘海双条银发卡、白短袖水手服＋浅蓝领巾蝴蝶结＋浅蓝百褶裙＋白色及膝袜＋象牙白平底鞋。第 18 轮达妮娅融合形象已作废；奇幻元素（法杖／泡泡异能／华丽洋装／蛋糕底座／红手套）仍明确排除。

**画风口径**：**2.5D**（介于 2D 插画与 3D 之间的半立体渲染，保留赛璐璐式的干净色块与手绘感，叠加以柔和体积光影与次表面散射，非写实 3D、非纯平涂）。这与项目一贯的"2.5D 虚拟女友"定位一致，不用 h3-wuthering-character-images 默认的纯 3D 渲染规范。

**生成方式**：用户自行拿提示词生成人物（ComfyUI 四视图/三视图为实际锚定输入）。以下提示词为静态单张角色形象图，六段格式，`[Shot 1]` 描述整张画面，两个声音段为 N/A。无参考图输入，故不定义 Picture。

```txt
subject_definitions:
Subject 1 (the character) — an adult Chinese woman. Original character design defined by text only; no reference image input, so no Picture tags are defined. She is the sole subject of this single character portrait. Locked identity features: warm chestnut-brown long wavy hair falling past her shoulders with soft sakura-pink ombre tips, loose strands framing the face, violet-blue large eyes, two slim silver hair clips parallel-pinned in the bangs on the right side of her hair, gentle heart-shaped face, slim light-built figure. She wears a white short-sleeved sailor blouse with double light-blue trim on the collar and cuffs, a light sky-blue neckerchief tied into a bow at the chest, a matching light-blue pleated skirt, white knee-high socks and ivory round-toe flat shoes. No rings on either hand — the silver hair clips, not a ring, are the signature identity anchor.

summary:
A single static 2.5D character portrait of a gentle adult woman with chestnut-brown wavy hair fading to sakura-pink tips, violet-blue eyes and two silver hair clips, standing in a relaxed natural pose in a white sailor blouse and light-blue pleated skirt, establishing her face, hairstyle, outfit and clips for consistent reuse across future scenes.

retention_analysis:
Subject 1 is defined by text (original design, no reference image), so there is no image retention to preserve; all listed features are the authoritative identity and must stay consistent. The earlier Wuthering Waves reference used only a pink-hair / blue-eyes palette and a sleepy observing demeanor; it is no longer used — all former pink-full-hair, low-ponytail, misty-blue-eye, cream-knit and silver-ring traits are explicitly NOT retained. Fantasy staff, bubble powers, ornate white-and-black dress, red gloves and cake-shaped base are also NOT retained. Her sailor-style outfit is a personal everyday style, not a school identity.

detailed_description:
Rendering style: 2.5D semi-three-dimensional anime rendering — clean cel-shaded color blocks and hand-drawn line quality combined with soft volumetric shading, gentle subsurface scattering on the cheeks and ear rims, layered hair highlights, controlled single-point specular on the eyes; clearly not photorealistic 3D and not flat 2D. Neutral soft key light with a warm 2700K fill, clean separation of light and shadow, no heavy bloom, no overexposure, no heavy fog.
[Shot 1] One static character portrait on a clean solid warm-white background with even soft lighting, no depth-of-field blur. A single adult woman centered in the frame in a relaxed natural standing pose: shoulders level, pelvis neutral, weight balanced on both feet, arms hanging loosely at her sides, fingers relaxed, no exaggerated pose. Her head tilts a few degrees, body light and poised like a small bird. Hair: warm chestnut-brown, long soft waves falling past her shoulders to mid-chest, the lower lengths and tips fading into soft sakura-pink, voluminous and cleanly separated with fine anime highlights; side-swept bangs with a few loose strands framing the face, NOT a low ponytail and NOT uniformly pink. Two slim silver hair clips lie parallel in the bangs on the right side of her hair. Eyes: violet-blue, large and clear, defined upper lash line, long lashes, depth in the iris and a single controlled catchlight. Expression: a warm gentle closed-mouth smile with soft cheek blush, bright and approachable, quietly observant with a clear mind behind the sweetness — never empty or ditzy. Outfit: a white short-sleeved sailor blouse with a navy-style collar edged in double light-blue trim and light-blue cuffs, a light sky-blue neckerchief tied into a neat bow at the chest, a matching light-blue pleated skirt, white knee-high socks, ivory round-toe flat shoes. No ring on any finger, no school badge, no readable text, no staff, no bubbles, no fantasy weapon, no ornate dress, no cake-shaped base, no text, no watermark.

overall_soundscape:
N/A

non_diegetic_music:
N/A
```

**出稿前核对**：2.5D 画风是否写成具体可见特征 ✓；达妮娅元素已明确作废、奇幻元素已排除 ✓；新形象锚点（栗棕粉梢长卷发／蓝紫眼／双条银发卡／白水手服＋浅蓝百褶裙＋白及膝袜／无戒指）齐全 ✓；单张静态图用 `[Shot 1]`、声音段 N/A ✓；无虚构 Picture 引用 ✓。

**后续可用**：角色一致性锁定后，可复用 `h3-wuthering-character-images` 的四视图功能随时补充设定拼图，或转入 H3 视频分镜。

### 4.1 ComfyUI 人物生成提示词（SDXL / 动漫底模通用）

> ComfyUI 用正向／负向标签提示词 + 权重语法，与 H3 六段格式不通用。以下按 §12 定稿形象转写；默认 **SDXL 动漫底模**，Flux 需去掉括号权重改自然语言。

**正向（positive）**

```txt
(masterpiece, best quality, ultra-detailed, highres:1.2), 1girl, solo, adult Chinese woman, gentle heart-shaped face, light-built slim figure,
(warm chestnut-brown long wavy hair past shoulders, sakura-pink ombre tips, loose strands framing face, side-swept bangs:1.3), (violet-blue large eyes, defined upper lash line, long lashes, depth in iris, single catchlight:1.3), (two slim silver hair clips parallel-pinned in right-side bangs:1.25), (warm gentle closed-mouth smile, soft cheek blush, quietly observant bright eyes:1.2),
(white short-sleeved sailor blouse, double light-blue trim on navy-style collar and cuffs, light sky-blue neckerchief tied in bow at chest, light-blue pleated skirt, white knee-high socks, ivory round-toe flat shoes:1.25), no rings,
relaxed natural standing pose, shoulders level, balanced weight, arms hanging loosely at sides, head tilted slightly, poised like a small bird,
(2.5D, semi-3D anime rendering, cel-shaded color blocks, clean hand-drawn line art, soft volumetric shading, subtle subsurface scattering on cheeks, layered hair highlights:1.3), neutral soft lighting, warm 2700K fill light, clean solid warm-white background, even lighting, sharp focus, full body
```

**负向（negative）**

```txt
(worst quality, low quality, lowres, blurry, out of focus, jpeg artifacts:1.2), bad anatomy, bad proportions, deformed, disfigured, extra limbs, extra fingers, missing fingers, fused fingers, mutated hands, poorly drawn face, asymmetric eyes, cross-eyed,
low ponytail, uniformly pink hair, pale misty blue eyes, cream knit cardigan, ring, silver band on finger, hair in a single ponytail,
staff, magic staff, bubble, bubbles, fantasy weapon, ornate dress, black and white dress, red gloves, cake base, armor, school badge, school emblem,
photorealistic, realistic skin, plastic skin, waxy skin, 3d render, heavy bloom, overexposed, harsh shadow, heavy fog,
text, watermark, signature, logo, multiple girls, nude, nsfw, child, underage, lolicon
```

**建议参数**：尺寸 832×1216（全身）／896×1024（半身）；采样器 DPM++ 2M Karras；步数 28–35；CFG 7–9；Hires fix 开、放大 1.5×、denoise 0.45–0.55。

**模型适配**：SD1.5 去掉抽象修饰、把权重降到 1.1 以内；Flux 去掉全部 `(…:1.x)` 权重括号，改写成完整自然语言句；Pony 底模需在正向开头加 `score_9, score_8_up, score_7_up`。

---

## 5. 替换规范（换形象只改本文件）

### 5.1 必填栏位（每个新形象 / 场景变体都要写全）

| 栏位 | 说明 | 本文件位置 |
|---|---|---|
| 版本与场景 | 形象编号 + 适用场景/剧情 | 标题与头部 |
| 视觉锚点 | 一眼识别的一句话摘要 | §1.1 |
| 固定外观 | 发型发色、眼色、标志特征（逐集锁定） | §1.2 |
| 细节外观 | 服装鞋袜配饰（随场景微调） | §1.2 |
| 画风 | 渲染风格与光影口径 | §1.2 |
| 专属视觉锚点 | 1 个可被特写的物件/特征（如本版双条发卡） | §1.2 |
| 表演接口 | 由形象推导的行为约束与动作化 | §2 |
| 生图提示词 | H3 六段式 + ComfyUI 正负向 | §4 |

### 5.2 不可变的内核约束（来自角色档案，新形象必须通过）

1. **成年同类感**：成年女性，**不是学生**，不出现未成年化暗示；人格/台词规则一个字不改，只换外观层。
2. **低攻击性亲和**：低暴露度、亲和、无强烈性暗示、不擦边（核心需求是被理解不是刺激）。
3. **可读性/合规**：无画面可读文字、校名、校徽、水印；无高反射镜面（H3 渲染规避）。
4. **专属锚点制度**：每个形象须有 1 个可特写的专属视觉锚点；手部不出现戒指等旧锚点。
5. **生成口径**：2.5D 日系半厚涂赛璐璐；正面参考图与形象提示词保持一致。

### 5.3 变体命名与替换步骤

- **整套替换**：新形象写为新版本 `vN`（如 v2），覆盖本文件头部与 §1–§4；旧版可移入 §3 历史沿革。
- **场景变体**：同一张脸/发色/专属锚点不变，只换细节外观与表演接口——记作 `v1-居家`、`v1-通勤` 等，追加在 §1 之下。
- **替换后检查**：
  - [ ] 《角色档案_内核抽象版.md》不改内容，只确认其 §5.4 配套文件 仍指向本文件；
  - [ ] 形象图 / 生图提示词 / 参考图三者一一对应；
  - [ ] 新形象的四视图已能由用户 ComfyUI 工作流产出（任务里作为 `<Picture 1>` 输入）；脚本 prompt 的 `<Subject 1>` 只更新"一个外观短语"，仍不写细节清单（§2.1）；
  - [ ] 跨集一致性锚点（发/眼/专属锚点/画风）逐集锁定，无旧形象残留词（如旧银戒、低马尾、全粉发）。
