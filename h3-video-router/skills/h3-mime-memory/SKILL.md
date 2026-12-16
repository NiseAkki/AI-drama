---
name: h3-mime-memory
description: "MiniMax H3 wordless POV short-film skill (mime + nostalgic-glow). Writes a 40-60s single-character, six-section prompt with ZERO dialogue, ZERO on-screen text, ZERO background music (diegetic ambience and Foley only; the user scores music in post), a readable warm nostalgic grade, micro-action performance detail, and a meteor-like 'she appeared and vanished' ending. The viewer's body stays out of frame by default, anchored by her gaze into camera; only when contact is essential (e.g. she takes his hand) may a local limb appear, under a strict four-element contract (what limb, how it enters, what it does, explicitly distinct from the character) that prevents disembodied/truncated 'short limb' artifacts. Every repeatable prop is locked to one instance per shot with a positive single-instance sentence, so H3 cannot split one cup into two. Supports two interchangeable skeletons: an event-action chain for solo daily slices and the five-beat structure for interactive scenes. Use when the user asks for a silent/mime H3 clip, a keepsake/old-recording look, a 'beauty already gone' feeling, or a POV scene explicitly without dialogue. Do NOT use when the user wants dialogue, on-screen text, mirrors/reflections, or multi-character scenes."
version: 1.2.0
author: Nise
---

# MiniMax H3 默剧·怀旧影像（S14）

把"没有台词、只有表情与动作"的 POV 短片，写成可直接提交 MiniMax H3 的六段式英文提示词。角色在 40–60 秒里像一颗流星——突然进入观众视线、灵动真实地过完一段日常、然后消失在感受里，留下"已经逝去的美好"的怅惘。**核心口径**：①"我"的身体默认不出画，POV 靠她看向镜头锚定；**仅当接触必需（如她来拉手）才允许局部出画，且必须走"肢体出画四要素契约"——写清什么样的肢体/怎么进入镜头/做什么动作/与女主明确区分，杜绝"短肢飞入"**（v1.2 修正）；②表演强度靠动作颗粒度（一动作拆 3–5 个微动作 + 表情层次递进），不靠幅度；③两套骨架按场景选——独处日常用事件动作链，互动场景用五拍。滤镜复古但五官与手部全程清晰可读。

> **本 skill 的生命线：观众端感受，不是提示词内容。** "逝去的美好""流星""她不在了"这类词**绝不写进任何输出**。它们由前置条件（虚拟身份）+ 正常剧情 + 怀旧滤镜三件事在观众心里自动合成。写一句"回忆""消失""逝去"就毁掉整个机制。

---

## 一、触发判定与互斥

**命中条件（满足任一即走本 skill）**
- 用户明确要"无台词 / 默剧 / 不看字幕 / 全程不说话"
- 用户要怀旧感、老录像感、旧照片感、"像很久以前拍下的"
- 用户要"她出现过又不见了""像流星""抓不住的美好""已经逝去的"
- 用户提到 Hash / Lapwing / 亡妻录像这类参考，并要求复刻其观看感受

**排除条件（命中则转其他 skill）**
- 用户要角色说台词 → 转 S1 / S8 / S2
- 用户要屏幕文字、字幕、信息牌 → 本 skill 拒绝，说明文字由后期加
- 用户要镜面、倒影、玻璃反射 → 本 skill 拒绝，按第三节替换
- 用户要双人 / 多人同框 → 转 S12 或其他

**与其他 skill 的关系**
- S14 是**六段式全流程容器**，与 S2 / S5 / S6 / S8 互斥，同一需求只选其一。
- S4（导演思维）可作为增强层挂到 S14 的镜头调度上，规则照旧。
- 用户说"台词可切换"时，默认走 S14；用户切换回台词版，退回 S1 或 S8。

---

## 二、五组硬标准（对齐定稿，不得改动）

### 组一 · 默剧边界

| 项 | 定稿口径 |
|---|---|
| 台词 | 零对白、零画外音、零内心独白。不写 `<d>...</d>`，不分配 `(S1)` 等说话人 ID，不定义音色参考 `<Audio N>` |
| 字幕 | 全禁。H3 脚本里不出现任何可读写文字，包括片尾"非真人"合规小字——该提示由用户后期剪辑加入 |
| 配乐（2026-12-10 口径变更） | **零背景音乐，只保留环境声与动作音效**。用户明确 AI 配乐不好听、音乐一律后期人工配。`non_diegetic_music` 固定写纯正向静默句（见模板），**禁止写任何乐器/旋律/人声歌唱/磁带质感**；`overall_soundscape` 写环境声与动作声，是唯一声音载体。旧版"一首低吟老歌 + 环境声"口径已作废。 |
| 声音锚点 | 环境声先行于画面：门响、脚步、杯子轻碰、呼吸、衣料摩擦，按镜头顺序排列 |

> 为什么改：怀旧感仍由画面滤镜（低饱和/暖偏移/halation）+ 环境声 + 零台词在观众端合成；音乐交给后期才能选到真正合适的曲子。提示词里写音乐只会得到 AI 随机生成的劣质旋律。告诫：音效（Foley/环境声）必须保留，去掉的只是配乐。

### 组二 · 表情动作描写（v1.1 强化：颗粒度，不幅度）

| 项 | 定稿口径 |
|---|---|
| 动作粒度 | **一个动作拆成 3–5 个可拍微动作序列**，每步都必须可见、可由单一镜头完成、有因果。例："穿上新衣"= 指尖捏住衣领→套下→发丝被领口蹭乱→推袖口露出手腕→指尖抹平衣摆一道褶皱。禁把动作压缩成一句"她穿上了衣服" |
| 表情写法 | 只写微部位：眉梢、唇角、眼睑、呼吸、停顿、视线落点，且**写出层次递进**（先抿住→再松开→眼尾微动），不只写一个静态状态。**禁** "难过""开心""温柔""不舍"等抽象情绪词；**禁**大幅表情、夸张五官（崩坏源头） |
| 情绪载体 | 每个情绪必须挂一个具体动作。角色动作库（逐集复用，见下）：指尖轻贴杯壁（静态）/ 笑前先抿嘴 / 拨发卡 / 碰手背 / 鼓脸颊 / 专属锚点（如发卡）入画。**桌面道具只做静态触碰，不转不推不端起**（2026-12-10） |
| 表情底色 | **本角色是甜妹型内核**：除明确的悲伤/愤怒等负面剧情外，**所有镜头默认带着浅浅的微笑**（嘴角微扬、眼尾轻弯）；只在"发现"那一拍先抿住再松开，其余镜次全程保持。微笑要逐镜写进 `detailed_description`，不能只在 summary 提一次（2026-12-10 用户口径） |
| 呼吸感陪衬 | 主动作之外的第二个、非主导的细微动作：眨眼、发丝滑落、呼吸起伏、衣摆轻晃。每镜 1 主动作 + 1 呼吸陪衬，陪衬不抢戏 |
| 表演强度铁律 | 加强表演走**颗粒度**（微动作数量与表情层次），**不走幅度**（动作大小、表情夸张度）。幅度加大必然触发 H3 五官漂移，颗粒度提高则稳定提升表演质量 |
| 因果铁律 | 情绪转折必须由动作或事件触发，不靠"她突然懂了"。写被捕捉的瞬间，不写成机械操作说明书——微动作要服务于一个连续意图（如"想被夸"），不罗列无关步骤 |

**两套骨架（按场景选，见第三章第 4 项）**：
- **骨架 A｜事件动作链**（默认，角色独处日常）：买到 → 拆开 → 穿上 → 整理 → 展示 → 等一个反应；镜头只跟她的手与身体，"我"不出画，最后她转头看向镜头（=看"我"）。
- **骨架 B｜五拍**（互动场景）：牵引=她独自在做事，**视线只在道具与环境间流动、不看镜头/不落向"我"的座位**（2026-12-10，见闸门 8）；发现=她动作停半拍+视线**第一次**落过来；接住=她朝镜头方向继续动作；抬升=签名细节串起情绪高点；专属=专属锚点（如发卡）/签名动作定格。**若本集有拉手/递物等接触，"我"的局部肢体只在对应镜头按四要素契约出画，其余镜头仍不出。**
- 两套骨架共用六段格式与组一/组三/组四/组五规则，只换 `detailed_description` 的镜头序列与时长分配。

**禁词表（英文提示词内）**：`no` / `not` / `without` / `avoid` / `never` / `free of` / `rather than` / `excluding`，以及 `film grain` / `35mm film texture`（见组四）。`stop` 等描述运动减速停稳的正向动词允许。

### 组三 · 九个技术闸门（针对实测翻车）

| # | 闸门 | 执行规则 |
|---|---|---|
| 1 | **单角色闸门** | **只传 1 张角色参考图**。**不建第二个 Subject，不建 `<Picture 2>`**——这是防多女主的绝对底线。默认"我"无身体入画，POV 靠她看向镜头锚定；**仅在剧情确有接触需要时（如她来拉手）才允许出画"我"的局部肢体**，且必须走下方"肢体出画四要素契约"。源视频即为 `<Video 1>` 时不追问文件名。除契约允许的局部外，全程 `a single character occupies the frame throughout` |
| 2 | **镜面与文字剔除** | 场景禁镜面、玻璃倒影、屏幕文字、书页文字、便签文字、水印。不写 `mirror` / `reflection` / `reflects` / `text reads` / `screen shows`。需要传达信息时改用纯动作 |
| 3 | **文字道具替代** | 档案里"便签愿望清单"这类文字道具，改成无字动作：她掏出一个小东西晃一晃、塞进你手心、用手指比个小圈。信息靠动作与道具形状传达，不靠字 |
| 4 | **道具单实例闸门（2026-12-10 新增，实测翻车）** | 每个可数道具（杯子、糖罐、手机、发卡等）每镜**只写一次、只写一个实例**，并在该镜 detailed_description 用**正向句**锁定数量：`Exactly one glass is present in the shot — the same single glass throughout.` 若某道具在动作中重复出现（看杯、指尖贴杯），一律用 `the same glass` / `that single glass` 回指，**禁止新写 `a second glass` / `another cup` / `the viewer's glass` 等产生第二个实体的措辞**。要表达"我"的位置/被等待感，用**折好的餐巾、桌面空侧留白、她手边已倒好的唯一一杯**等**静态死物**承载，**视线不参与**（视线在牵引拍承担"她尚未察觉我"，一看又移开就读成躲闪，见闸门 8），绝不靠"对面也有一个杯子"。实测翻车：镜头里写"一只手扶杯＋另一只手转杯"再补一句"对面还有一只杯"，H3 会把饮料分裂成两杯或让她双手各持一杯 |
| 5 | **家具静止闸门（2026-12-10 新增，用户实测）** | **不写任何家具位移**：椅子/凳子后移、拉开、推开、拖动、有人落座或起身带动座椅——一律删除。H3 会把"家具被移动"补全成"有第二个人在推/坐"，从而**冒出新的身体部位或造成比例失调**。表达"位置留着"改用**静态死物**（折好的餐巾、桌面空侧留白），家具只作静止背景；**视线不参与**（见闸门 8）。抽离镜里的**静态空椅**可保留，但同样不写它被移动。注意与闸门 6 分工：**位移动词禁写，静态位置关系必须写** |
| 6 | **空间位置关系闸门（2026-12-10 新增，用户实测）** | H3 对"人坐在家具旁"的几何关系没有常识：只写 `she is seated at the table`，它会把座椅摆得离桌很远、人物探身够物，**坐姿极不自然**。每个有人坐着的镜头必须正向写清三组静态几何：① **座椅贴桌**——`her chair sits close against the table edge`；② **上身后背有支撑、不悬空探身**——`she sits upright with her back supported, both forearms resting naturally on the tabletop`；③ **道具在触手可及处**——`the glass rests within easy reach of her hand`。POV 机位写成**常规坐姿视高**（`at the viewer's seated eye level across the table`），不写悬空/贴地/俯视机位。桌面用 `a small round table` 锁定尺度。写静态几何不违反闸门 5（禁的是**位移**，不是**位置**） |
| 7 | **桌面道具静止闸门（2026-12-10 新增，用户实测）** | **杯子、糖罐等放在桌面上的道具只写静止状态**：不转动、不滑动、不推近、不端起。H3 无法建模桌面支撑，一旦写位移就会把杯子**放在悬空处**。替代表达：指尖轻贴杯壁、掌心虚覆杯口、指尖点在糖罐盖上——动作落在**手**上，不落在道具位移。已定义道具仍可用 `the glass rests within easy reach of her hand` 这类静态句锁位置。与闸门 6 配合：静态位置写清，位移一个不写 |
| 8 | **牵引拍视线纪律（2026-12-10 新增，用户实测）** | 骨架 B 的**牵引拍 = 她独自在做事、尚未察觉"我"到来**，此拍她的视线只在**道具与环境之间**流动（杯→窗外→自己的手），**不看镜头、不落向"我"的位置**。写 `her gaze rests for a beat on the open side of the table then drifts back` 会让观众读成"眼神不定、心里有想法、在等别人"，且提前暴露"我"的存在，毁掉下一拍"发现"的戏剧张力。"被等待/留位"信息一律由**静态死物**承载（折好的餐巾、空位留白），不是靠她看那里。**第一次看向镜头只能发生在"发现"拍**，这是五拍结构的叙事开关 |
| 9 | **外观文字最小化（2026-12-10 用户口径）** | `<Subject 1>` **只写基本识别信息**：身份、性别、发色（例：a young adult woman, warm chestnut-brown long wavy hair with sakura-pink tips——只写成年女性＋一个外观短语，不写年龄/职业等社会身份）。**不写**眼型/瞳色、发卡、刘海、服装逐项、袜子、鞋子、饰品的英文罗列——这些全部交给 `<Picture 1>` 四视图引导，`<Picture 1>` 行声明 "all facial detail, eye color, hairstyle detail, accessories and outfit come from this image"。理由：文字二次转写的细节易与图本身出入，双重约束让 H3 摇摆；四视图是 H3 擅长的格式。注意区分：删的是**外观罗列文字**，不是闸门 1/4/6/7 的角色数量、道具数量、空间几何、道具静止等叙事技术约束，也不是组一的表演底色 |

### 组三补充｜"我"的肢体出画四要素契约（v1.2 新增，触发即用）

**何时触发**：只有剧情确有身体接触必需时才允许"我"的局部出画——最典型是**她来拉手/牵手**、递东西到手里、手背相碰。独处展示、纯观看的日常（骨架 A）一律不出。出画部位**仅限必要的局部**（多为一只手/前臂），禁出脸、肩、躯干、腿。因用户不提供"我"的参考图，**这四个要素必须逐字写进提示词，缺一即判 D3 不合格**：

| 要素 | 必须写明什么 | 默认写法（用户未给形象时用，已定稿） |
|---|---|---|
| ① 什么样的肢体 | 年龄感、肤色、骨相、饰品状态 | `a natural adult male hand with warm healthy skin tone, clearly defined knuckles and fingers, no rings, no watch, no jewelry of any kind` |
| ② 怎么进入镜头 | 从哪一侧/下缘进入、什么轨迹、是否完整连贯 | `enters the frame from the lower edge in one continuous natural motion, the forearm leading into a fully formed hand — never a disembodied or truncated limb` |
| ③ 做什么动作 | 具体、克制、与她的动作咬合 | `gently meets her outstretched hand and closes around her fingers for a brief moment` |
| ④ 与女主明确区分 | 声明是两个不同身体、不同来源 | `This hand belongs to the viewer only and is a completely separate body from the female character; it is never her hand, never an additional limb on her body, and the two hands are visually distinct in skin tone and size.` |

**防"短肢飞入"铁律**（用户点名的翻车，最高优先级）：
- **禁**孤立写 `a hand reaches in` / `a hand appears` / `my hand`，不给来路——H3 会生成一个凭空出现、截断、比例失真的断肢。
- **必**写"前臂引导 + 完整成型的手 + 从画面边缘单一连续动作进入"，即要素②的 `the forearm leading into a fully formed hand — never a disembodied or truncated limb`。
- 手必须有"根"：来自画面外观众自己的身体，不悬浮、不从中间凭空截断、不突然出现在画面中央。
- 饰品要做**反向区分**：**本角色双手均无戒指**（专属锚点为本次形象档案的可特写物件，如发卡），所以"我"的手**同样必须写 `no rings`**，两只手靠肤色/尺寸/独立身体声明区分，H3 才不会把两只手读成同一人。
- 出现篇幅克制：局部肢体镜头只占 1–2 个短镜，且服务于接触那一下；不写成"我的手"的特写表演。

**身份锚定正向写法**（写进 `subject_definitions`）：
- 镜头 = 观众自己的眼睛；默认无身体入画写 `The camera stays in the first-person eye-level viewpoint throughout and never cuts to a third-person view. The viewer is present mainly through the character's gaze directed into the lens.`
- 她 = `<Subject 1>`，来自 `<Picture 1>`；画风 = `<Subject 2>`（最后一个 Subject）
- 看向镜头是 POV 主锚：写 `She occasionally lifts her eyes to look straight into the lens as if sharing the moment with the viewer.`
- **若本集有肢体接触**：在 `subject_definitions` 末尾追加一条独立的 viewer-hand 声明（用四要素四句，注意这里建的是**文字描述的局部肢体，仍不建 `<Picture 2>`、不建新 `<Subject>`**）；同时在 `detailed_description` 该镜头按要素②③写明进入与动作。
- 不建 `<Audio N>`；不建第二个 `<Picture N>`（除非真实首帧/关键帧需要）

### 组四 · 怀旧滤镜（正向写法，绕开 S8 禁令）

**禁**：`film grain` / `35mm film grain` / `film texture` / `VHS artifact`（S8 实测会触发锐度崩坏与文字状伪影）；**`soft-focus diffusion` / `soft-focus over fine detail` 同样禁**（v1.1：柔焦会糊掉微动作与表情层次，直接抵消组二的表演强化，也影响观看）。

**改用的正向插件句（逐字放进 `<Subject 2>` 画风定义末尾）**：
```
a gently time-worn keepsake-recording look: softly faded low-saturation palette with warm amber-shifted highlights, lifted milky shadows, gentle halation blooming around bright edges, crisp and legible facial details and hand movements that stay fully readable throughout, and a subtle uneven warm exposure like an old home video kept for years
```

**滤镜铁律：复古但不影响观看**——怀旧感来自低饱和/暖偏移/halation/轻微过曝这四件"时间标记"，**不来自模糊**。五官、手部微动作必须 `crisp and legible` 全程清晰可读，观众要能看清她的每一次眉眼与指尖。

**时间标记靠剪辑，不靠颗粒也不靠糊**：呼吸式切镜、轻微过曝转场、结尾一帧以轻微 halation 收束（不是柔焦收束）。滤镜是"时间标记"，不是装饰。

**画风底座**：本角色为日系/二次元半厚涂赛璐璐、柔和高光、无强烈阴影、暖灰背景、2.5D 质感；`<Subject 1>` 只写一句基础信息（成年女性＋一个外观短语，不写年龄/职业等社会身份、不罗列细节），外观锚点（脸型/发型发色/服装鞋袜/专属物件）全部交给本次任务的四视图 `<Picture 1>`；画风句只写绘制方式不改设计。

### 组五 · 流星感（观众端，不写进提示词）

| 手段 | 执行 |
|---|---|
| 切入 | 突然进入——不铺垫她从哪来，第一帧就在余光里，符合"突然出现" |
| 停留 | 中段灵动真实（小鸟四维：身轻、快进快出、情绪亮、清醒），像一段真实日常 |
| 收尾 | **不给闭合**。末段一个抽离镜头：我眨眼/视线移开，再回看时她已走远或不在画面；停在她的背影、**静止的**空椅子、或余温未散的位置。空椅只作静止背景，不写它被移动；禁"她消失了/回忆/逝去/永别"字眼 |
| 时长 | 40–60 秒。末段抽离占最后 5–8 秒，不解释、不补台词、不加字幕 |
| 禁止 | 不写"回忆""消失""逝去""再见""永远""最后一次"；不写旁白总结；不写黑屏配字幕 |

---

## 三、首轮接入协议

收到请求后，先确认以下信息齐备；缺项一次只问一个，不追问第二遍：

1. **角色参考图**：1 张（三视图优先，半身亦可）。缺 → 问："请发一张角色参考图（三视图或半身均可）。"
2. **场景主题**：一个生活切片。缺 → 问："这次想拍哪个日常片段？（如加班晚归、赖床、雨天、礼物）"
3. **情绪钩子**：把哪个旧解读换成什么新解读。缺 → 按档案 §7 情绪钩子互斥池选一个未用过的，并说明。
4. **骨架**（二选一，问一次）：
   - **A 事件动作链**（默认）：角色独处完成一段日常（如买到新衣→穿上→朝镜头展示寻求夸奖），"我"不出画，只在结尾由她看向镜头锚定 POV。
   - **B 五拍**：需要"她注意到我/与我互动"的段落，牵引→发现→接住→抬升→专属。
   - 用户没明确要求互动时默认 A；说"她发现我/她递给我/她陪我"时用 B。
5. **肢体接触确认**（仅骨架 B 且含接触时问）：她是否有拉手/递物到手里/碰手背的接触动作？有 → 该镜头"我"的局部出画，按四要素契约写（用默认肢体描述，除非用户另给），并在摘要里注明"含 1–2 处我的手部出镜（已按四要素锚定）"；无 → 全程不出画。
6. **确认摘要**（中文，代码块外）：
```
📋 信息确认：
- 参考图：<Picture 1> ✓（单角色闸门已锁，不建第二 Subject/Picture）
- 场景：[场景主题]
- 骨架：[A 事件动作链 / B 五拍]
- 我的出画：[全程不出 / 含 1–2 处手部出镜（四要素契约已锚定）]
- 情绪钩子：[认知重估命题]
- 时长：[40–60s] · 台词：零 · 字幕：零 · 配乐：零（用户后期人工配）· 音效：环境声＋动作声
确认无误请回复「确认」，或告诉我需要修改的内容。
```

用户确认后再出稿。用户说"随便你/你决定"时按默认推进，不反复确认。

---

## 四、输出格式（铁律）

1. **说明在块外**：路由说明、戏核、设计注释、素材槽说明、时长与风险点一律放代码块外，中文。
2. **提示词在块内**：完整六段英文提示词放进**单个 ` ```txt ` 围栏代码块**，一键复制。
3. **段名固定、顺序不可变**：`subject_definitions / summary / retention_analysis / detailed_description / overall_soundscape / non_diegetic_music`。
4. **评审卡在块后**：空一行，附固定格式评审卡（见第六节）。
5. **修改请求**：按第七节翻车表定位病根，只改一处、重给完整脚本、重新打分。

---

## 五、六段结构模板（出稿时替换为实际内容）

```txt
subject_definitions:
<Picture 1> is the single character reference: the design sheet and appearance anchor. All facial detail, eye color, hairstyle detail, accessories and full outfit are taken from this image. It functions as a design sheet and appearance reference, with its flat layout and studio lighting left behind; it is not the target video's first frame.
<Subject 1> is the character from <Picture 1>: [只写一句基础信息——成年女性＋一个外观短语，不写年龄/职业等社会身份。例：a young adult woman with warm chestnut-brown long wavy hair fading to sakura-pink at the tips]. All facial detail, eye color, hairstyle detail, accessories and outfit come from <Picture 1> and stay fixed across the shot. This is the sole character in the video. <Picture 1> is used only for identity and appearance, not as the target video's first frame.
<Subject 2> is [日系半厚涂赛璐璐画风句 + 组四怀旧插件句，逐字引用].

summary:
[reference generation] A [X]-second wordless first-person POV short film, [aspect ratio if specified], a single character [名称/描述] in a [场景] setting. No dialogue, no on-screen text. [一句话场景与动作]. Natural ambience and diegetic Foley carry the entire audio track; complete musical silence throughout, with score added in post-production by the user. [怀旧质感一句]. The camera stays in the first-person eye-level viewpoint throughout; the viewer is present mainly through the character's gaze into the lens. [若有接触：A single natural adult male hand of the viewer appears briefly only for the contact moment, clearly a separate body from the character; otherwise: No part of the viewer's body appears in frame.]

retention_analysis:
<Picture 1> (design reference only): partially_preserved - identity, proportions, hairstyle, outfit, and accessories; original lighting and surface rendering not carried over.
<Subject 1> (appears throughout): fully_preserved - identity and basic traits stay consistent; all appearance detail is carried by <Picture 1> and preserved across all shots.
<Subject 2> (visual style throughout): fully_preserved - the drawing method and the gentle time-worn keepsake grade with crisp legible detail applied consistently.

detailed_description:
[1–2 句定调：画风 + 怀旧质感（清晰可读）+ 单一角色 + 第一人称，放在 [Shot 1] 之前]. The camera stays in the first-person eye-level viewpoint throughout and never cuts to a third-person view. [全程无接触时：No part of the viewer's body appears in frame.] [有接触时：The viewer's hand appears only for the brief contact moment under the four-element contract below, never a disembodied or truncated limb.]

=== 骨架 A｜事件动作链（角色独处日常，默认）===
[Shot 1] 得到 0-8s：[环境声先行；她进入画面，手里拿着/拆开某物，3–5 个微动作写全，如指尖捏住袋口→撕开→取出→举到眼前→歪头端详]. [呼吸陪衬：发丝滑落/衣摆轻晃].
At 00:08.000, the camera cuts to [Shot 2] 上手 8-20s：[使用/穿戴的连续微动作，每步可见且有因果，禁止压缩成一句]. [呼吸陪衬].
At 00:20.000, the camera cuts to [Shot 3] 成形 20-35s：[动作完成，她端详/整理，唇角先抿住].
At 00:35.000, the camera cuts to [Shot 4] 展示 35-50s：她转向镜头，视线直直落进镜头（=看向"我"），微微扬起下巴、把成果朝镜头方向轻推，眼尾微动、唇角才慢慢松开——无声地寻求一个夸奖；她轻轻点头一次，像在等回应.
At 00:50.000, the camera cuts to [Shot 5] 余韵 50-60s：她收回视线、转身走远几步，我视线未追；画面停在她的背影/空出的位置/余温未散的道具，不给闭合，eases smoothly to a steady stop.

=== 骨架 B｜五拍（互动场景，替换上面 Shot 1–5）===
[Shot 1] 牵引 0-8s：[她独自在做事，3–5 个微动作，环境声先行；本拍无接触，"我"不出画；视线只在道具与环境间流动，不看镜头/不落向"我"的座位，"留位"靠静态餐巾或空侧留白].
At 00:08.000, the camera cuts to [Shot 2] 发现 8-15s：她动作停半拍、视线落向镜头、微微歪头，无台词得知反应；转折动作：[指尖离开杯壁/抿嘴笑/拨发卡]. 浅笑全程保持。
At 00:15.000, the camera cuts to [Shot 3] 接住 15-30s：[她朝镜头方向继续动作，像把我纳入她的小世界；不写我回头]. [若本集有拉手接触：At this moment a natural adult male hand with warm healthy skin tone, clearly defined knuckles, no rings or jewelry enters the frame from the lower edge in one continuous natural motion, the forearm leading into a fully formed hand — never a disembodied or truncated limb — and gently meets her outstretched hand, closing around her fingers for a brief moment; this hand belongs to the viewer only and is a completely separate body from the female character, never her hand nor an additional limb on her body, visually distinct in skin tone and size. 接触后该手退出画面，后续镜头仍无身体入画.]
At 00:30.000, the camera cuts to [Shot 4] 抬升 30-50s：[情绪高点，串 2–3 个签名细节：指尖轻贴杯壁/碰手背/鼓脸颊]，一镜内不写硬秒数分段，用自然播放顺序叙事. 浅笑全程保持。
At 00:50.000, the camera cuts to [Shot 5] 专属 50-60s：视线锁定她，专属锚点特写（如发卡）/她低头拨发卡入画，签名动作定格；末段抽离——我视线移开，再回看时她已走远或不在画面，停在 [空椅子/背影/余温位置]，不给闭合，eases smoothly to a steady stop.

overall_soundscape:
[环境声与动作声，按镜头顺序：门响、脚步、衣料摩擦、拆袋声、杯子轻碰、呼吸、窗外的远处车声]. Continuous ambient tone and sustained physical sounds. No spoken words, no dialogue.

non_diegetic_music:
Complete musical silence throughout; purely natural diegetic room acoustics, subtle Foley and object sounds carry the entire audio track. The user adds the score in post-production.
```

> `<Picture 1>` 在视频中**仅在 `<Subject 1>` 定义内引用**，不单独建行写 retention——防止引擎把它当首帧锚点，导致视频第 1 帧闪现大脸/四视图。

> **"我"肢体出镜只写在文字里**：不建 `<Picture 2>`、不建新 `<Subject>`，只在 `subject_definitions` 末尾加一句文字声明（四要素），在 `detailed_description` 对应镜头写进入与动作。若用户日后提供"我"的参考图，可另议；默认用四要素里的成年男性手部描述。

---

## 六、评审卡（每次出稿必附，格式固定）

```
【评审卡】
总分：XX/100（档位）
D1 路由 15｜D2 格式 20｜D3 标签 15｜D4 一致 20｜D5 镜头 15｜D6 音频 15
得分明细：D1 x/15 · D2 x/20 · D3 x/15 · D4 x/20 · D5 x/15 · D6 x/15
主要扣分：……（逐条点名，不空泛）
能力极限：……（本次受限于素材/工具/模型的点）
可优化幅度：……（改哪 1–3 点能涨到多少分，量化到维度与分值）
```

**S14 专项加分/扣分点（写进主要扣分或得分说明）**
- D1：是否命中默剧条件、是否与 S8/S1 正确互斥、是否只传 1 张参考图
- D2：是否单个 txt 块六段齐全、是否零 `<d>`/零 `(Sx)`/零文字
- D3：是否 `<Picture 1>` 只在 `<Subject 1>` 内引用、是否有第二个 Subject 或 Picture、是否 `<Audio N>` 缺席
- D4：**外观是否与本次四视图 `<Picture 1>` 一致（不写细节清单）**、画风是否赛璐璐+怀旧插件、是否出现镜面/文字
- D5：骨架是否与场景匹配（独处用 A / 互动用 B）、**动作是否拆成 3–5 个可拍微动作**（未压缩成一句）、表情是否写出层次递进而非静态、**"我"是否默认不出画；若有接触出画，四要素是否齐全且写了"forearm leading into a fully formed hand — never a disembodied or truncated limb"与"separate body"声明**、末段是否有抽离且不给闭合、是否出现"消失/回忆"字眼
- D6：**是否零 BGM（non_diegetic_music 为纯正向静默句、无任何乐器/旋律/歌唱词）、环境声与动作音效是否写足**（2026-12-10 口径变更：旧版"缺老歌扣分"已反转，出现音乐才扣分）、是否零对白

评分诚实：信息不全时 D4 必扣并在"能力极限"说明；不因讨好用户虚高。

---

## 七、翻车速查表（实测问题 → 只改病根）

| 现象 | 病根 | 一键修法 |
|---|---|---|
| "我"和女主身份混淆 / 出现多个女主 | 建了第二个 Subject 或第二张参考图给"我" | 删掉"我"的 Subject 与 `<Picture 2>`，只留角色 1 张图；`a single character occupies the frame throughout` |
| 台词语气不自然、破坏意境 | 写了 `<d>` 台词或说话人 ID | 全部删除；情绪改挂动作（指尖轻贴杯壁/抿嘴/碰手背/拨发卡） |
| 杯子被放在悬空处 / 糖罐悬空 | 写了转杯、推杯、滑动、端起等桌面道具位移，H3 无法建模支撑 | **道具位移全删**；改为静态触碰（指尖贴杯壁/掌心虚覆杯口/指尖点糖罐盖），位置用 `the glass rests within easy reach of her hand` 锁定 |
| 牵引拍她眼神不定 / 像心里有想法 / 提前看见"我" | 牵引拍写了她看向桌面空侧（"我"的位置）再移开，视线提前指向观众 | 视线只在道具与环境之间流动（杯→窗外→手）；"第一次看镜头"严格留给发现拍；"留位"靠静态餐巾/空侧留白 |
| 角色全程没笑 / 显得冷淡 | 只在 summary 写了一次微笑，或逐镜 detailed_description 漏写 | 逐镜补 `a faint smile at the corners of her mouth, her outer eyes gently curved`；除悲伤/愤怒剧情外浅笑全程保持 |
| 文字扭曲不可读 / 镜面反射不同步 | 脚本里有屏幕文字、便签文字、镜子、倒影 | 全删；信息改用无字动作（掏小东西晃一晃、塞手心、比小圈） |
| 视频第 1 帧闪现大脸/四视图 | 给纯角色图单独建了 `<Picture 1>` 行与 retention | 删掉独立行，只在 `<Subject 1>` 定义内引用 `<Picture 1>` |
| 怀旧感没出来 / 画面太干净太新 | 写了 `film grain` 被 S8 规则顶掉，或没写怀旧插件句 | 贴入组四插件句逐字引用；靠低饱和+暖偏移+柔焦+halation，不靠颗粒 |
| 出现 AI 生成的廉价配乐 | `non_diegetic_music` 写了乐器/旋律/人声歌唱/磁带质感 | 改为纯正向静默句 `Complete musical silence throughout; purely natural diegetic room acoustics, subtle Foley and object sounds carry the entire audio track.`；音乐由用户后期人工配。音效要写进 `overall_soundscape`，不要一并删掉 |
| 流星感没出来 / 结尾太圆满 | 收尾给了闭合（她留下/说话/对视定格）或写了"消失/回忆" | 改成视线移开→回看她已走远的抽离镜头，停在中景，不解释不加字 |
| 表情崩坏 / 五官漂移 | 写了大幅表情或抽象情绪词 | 收敛为眉梢/唇角/眼睑/呼吸小幅，情绪由动作触发 |
| 表演平淡 / 像木偶摆件 | 动作被压缩成一句、只有静态表情 | 每个动作拆 3–5 个可拍微动作序列，表情写"先抿住→再松开→眼尾微动"层次递进；强度走颗粒度不走幅度 |
| 怀旧滤镜糊掉五官和手部、看不清动作 | 插件句里写了 `soft-focus diffusion` | 删掉该词，换成 `crisp and legible facial details and hand movements that stay fully readable throughout`；怀旧靠低饱和+暖偏移+halation，不靠糊 |
| 出现"短肢飞入"：断肢、凭空出现的手、比例失真、悬浮截断 | 只写了 `a hand appears` / 孤立的手，没给来路 | 按四要素重写：前臂引导 + 完整成型的手 + 从画面下缘单一连续进入 + `never a disembodied or truncated limb`；禁裸写 `a hand reaches in` |
| 家具一动就冒出新身体部位 / 人物比例失调 | 写了椅子/凳子后移、拉开、拖动、落座起身带动座椅，H3 脑补出第二个人在操作家具 | **删掉全部家具位移描写**；"位置留着"靠**静态死物**（折好的餐巾、空侧留白）承载，家具只作静止背景。抽离镜的静态空椅可留，但不写它被移动 |
| 凳子离桌子很远 / 坐姿别扭 / 探身够杯 | 只写 `she is seated at the table`，缺静态几何，H3 把座椅摆远 | 正向补三组几何：`her chair sits close against the table edge` + `she sits upright with her back supported, both forearms resting naturally on the tabletop` + `the glass rests within easy reach of her hand`；机位用 `at the viewer's seated eye level across the table` |
| "我"的手和角色的手被读成同一人 | 没写"两个不同身体"声明，或任一方写了饰品 | 写 `a completely separate body from the female character` + `no rings, no jewelry`；本角色双手均无戒指，"我"的手也无任何饰品，靠肤色/尺寸区分 |
| 非接触镜头里"我"的身体乱入 | 未在无需接触的镜头保持零入画 | 接触只在对应 1–2 镜出现，出现后退出；其余镜头写 `No part of the viewer's body appears in frame` |
| 镜头乱飘 / 运镜过载 | 复合运动或没写机位意志 | 每镜锁定或单一轨迹 + `eases smoothly to a steady stop`，按 1–2 秒写空间里程碑 |

---

## 八、出稿前自检清单

- [ ] 零台词：无 `<d>`、无 `(S1)`、无 `<Audio N>` 音色参考
- [ ] 零字幕：脚本内无任何可读写文字，含片尾合规小字
- [ ] 单角色：只有 1 张参考图、1 个角色 Subject，`<Picture 1>` 不单独建行
- [ ] **"我"出画合规**：默认全身不出画、POV 靠她对视锚定；仅接触镜头允许局部出画，四要素齐全（什么样/怎么进/做什么/与女主区分），写有 `forearm leading into a fully formed hand` + `never a disembodied or truncated limb` + `separate body`，且我手 `no rings`（v1.2）
- [ ] **动作颗粒度**：每个主动作拆成 3–5 个可拍微动作，未压缩成一句；表情有层次递进（v1.1）
- [ ] **骨架已选**：独处日常用 A 事件链 / 互动用 B 五拍，只保留一套 Shot 序列（v1.1）
- [ ] 无镜面无文字：场景与描述均无 `mirror`/`reflection`/`text`
- [ ] **零 BGM（2026-12-10）**：`non_diegetic_music` 为纯正向静默句，无乐器/旋律/歌唱/磁带词；环境声与动作音效在 `overall_soundscape` 写足，音频段不写 `N/A`
- [ ] **道具单实例**：每镜可数道具只用一次正向句锁定数量（`Exactly one glass...`），重复出现用 `the same glass` 回指，无 `a second glass` / `viewer's glass` 等分裂措辞
- [ ] **家具静止（2026-12-10）**：全片无椅子/凳子后移、拉开、拖动、落座起身带椅；"位置留着"靠静态死物（餐巾/留白）表达，抽离镜空椅只作静止背景
- [ ] **空间几何（2026-12-10）**：有人坐着的镜头写全三组静态关系（座椅贴桌沿／后背有支撑且前臂自然搭桌面／道具在触手可及处），POV 为常规坐姿视高，桌面用 `a small round table` 锁尺度
- [ ] **桌面道具静止（2026-12-10）**：全片无转杯/推杯/滑杯/端杯，改用指尖贴杯壁等静态动作；糖罐同理
- [ ] **甜妹浅笑（2026-12-10）**：非悲伤/愤怒剧情下，每镜 detailed_description 都写浅浅微笑（嘴角微扬＋眼尾轻弯），不只写在 summary
- [ ] **牵引拍视线纪律（2026-12-10）**：牵引拍视线只在道具与环境间流动，不看镜头、不落向"我"的座位；第一次看镜头留给发现拍；"留位"靠静态死物
- [ ] **外观文字最小化（2026-12-10）**：`<Subject 1>` 只写一句基础信息（成年女性＋一个外观短语），无眼型/发卡/服装/鞋袜/饰品罗列；细节全部由 `<Picture 1>` 承担，图上声明已写
- [ ] **怀旧清晰可读**：插件句逐字在 `<Subject 2>` 内，无 `film grain`/`35mm`/`soft-focus diffusion`，有 `crisp and legible` 清晰句（v1.1）
- [ ] 选定骨架走完 40–60 秒，末段抽离不给闭合
- [ ] 提示词内无"回忆/消失/逝去/再见/永远"字眼
- [ ] 单个 txt 块、六段齐全、段名顺序未变
- [ ] 评审卡六维齐全，能力极限与可优化幅度已量化
