---
name: h3-ningning-pov
description: "Ningning (宁宁)专属 POV 虚拟女友短剧 skill。当用户点名宁宁/莉莉，或要做第一人称情感陪伴类 40–60 秒 H3 短剧时使用。固化 21 轮定稿的宁宁人设（第 21 轮替换新形象：栗棕粉梢长卷发/蓝紫眼/双条银发卡/白水手服+浅蓝百褶裙/无戒指）、五拍 POV 框架、2.5D 画风口径、变量层插槽、情绪钩子与句式轮换、闯入机制、翻车避坑。核心机位口径：'我'在剧本层是人物、在提示词层只是一台镜头——脚本层零'我'表述；机位分两层不可互替：情绪机位层（'我'想靠近/在意=推进，远离/目送=拉远，否认=左右晃，同意=上下点，只表达我的情绪）与物理位移层（'她'朝我走来=锁机三脚架＋背景钉死＋只让她变大，绝不写 push-in；push-in=我走向她、必带背景视差，两者互斥）。微表情/动作渐变口径：拒绝一秒完成，用空间扩散路径替代时间数字，hold→onset→spread&settle 三段式，完成态不得前置到角色定义/摘要。场景可渲染性口径：H3 读不懂的场景（night club/霓虹/复杂人群）一律降级为可画死物（bar＋门框＋暖光＋哑光墙＋画外人声）；场景词对≠场景身份像，身份不成立时按 A 模型能力极限（不扣脚本分、走画外声音＋行为＋台词交代）/ B 脚本缺硬锚点（可修扣分）二分；场景四锚＋身份判定＋六项合规审计，出稿前与抽帧后双查。身材比例口径：目标为九头身正常超模体型（用户 2026-12-15 重申，禁 Q 版幼态）——莉莉女仆装参考图 `wuwa_style_00077_.png` 面部约身高 1/9、躯干腿修长，禁极端沙漏词、禁 1/7 弱化、禁 `childlike` 正面化；`<Subject 1>` 角色定义＋`[Shot N]` detailed_description 各写**一次**九头身正向锚句（第 13 轮 2 秒探针：单次 A 组最优、重复两次反而更幼态；写死 one ninth＋fashion-model 最成熟），全片逐字一致，属脚本可修项。提示词零否定写法（4.11，硬性）：H3 不接受 `no XXX`／`never XXX`，否定词会把概念引进画面，全篇六段只写正向描述，用 `h3_body_probe.py` 的 find_negatives 自检零命中才提交。跑片审计按逐镜闭环（跑一采→逐帧审→通过即当场跑二采→才进下一镜，不通过改词重跑到过）。产出六段式 H3 分镜脚本并按宁宁适配的 D1–D6 评审。Do not use for 10s Chinese dialogue scenes (h3-short-drama-director) or generic non-Ningning shorts."
version: 1.6.1
author: Nise
---

# 宁宁 · POV 虚拟女友短剧（H3 专属）

宁宁项目的**唯一执行口径**。本 skill 把 21 轮定稿的宁宁人设与短剧框架转成可直接写 H3 提示词的规则。完整推导与全部场景镜头见 `references/ningning-character-profile.md`（定稿档案，What）与 `references/ningning-handover-derivation.md`（推导脉络与 9 条被推翻规则，Why）。**遇到档案与本文件冲突时，以档案为准。** 第 21 轮（2026-12-10）已按用户新形象图整体替换外观层，身份内核与框架不变。

## 零、三条不可越界的体系边界

1. **这是第三套体系**：宁宁 = POV 第一人称 **40–60 秒**五拍短剧，不是 10 秒中文文戏（h3-short-drama-director 的领地），也不是熙云制 4–10 秒短片。用户拿宁宁需求来时**不要转介给那两个专家**，走本 skill。
2. **交付格式由熙云 skill 决定，不由宁宁档案决定**：宁宁档案只管人设与剧情（拍什么），交付格式（怎么交付）遵循熙云逐镜交付惯例——六段式 `subject_definitions / summary / retention_analysis / detailed_description / overall_soundscape / non_diegetic_music`，**每个镜头一个独立 `txt` 代码块、六段完整、单镜 3–10 秒**。绝不把多个镜头塞进一个代码块。五拍体现在分镜总表与逐镜戏核中。正文英文，台词中文保留原样。
3. **画风是 2.5D，不是纯 3D**：不要用 `h3-wuthering-character-images` / `h3-relight-showcase-v4` 的默认鸣潮纯 3D SDF 插件。2.5D = 赛璐璐干净色块＋手绘线感＋柔和体积光影＋次表面散射，非写实 3D、非纯平涂。详见第四节。

## 一、宁宁人设（固定内核，逐集锁定）

### 1.1 身份与内核
- **宁宁，23 岁，本科毕业一年**，早 9 晚 6 普通上班族，非技术非特殊岗（默认文职：运营/行政/策划）。**固定内核不可变**——这是"同类感"来源，变了就失去贴近性；可变的只有行业/岗位名/同事/当日事件/通勤装款式（外壳随题材）。
- **核心命题**：完美 ≠ 顺从，而是「**清醒地偏爱 + 允许你脆弱**」。她会轻微拒绝、调侃你——小摩擦是真实感来源。
- **定位**：E 人，活泼的"小鸟"型。她有自己的生活节奏，被用户吸引才转过头来——**不是围着用户转的卫星**。
- **目标用户**：20–30 岁需情感陪伴的年轻男性，收缩为 I 人（情感性孤独、怕压力、有不配得感、被比较敏感）。
- **男主"我"（两层定义，硬性）**：**剧本层**——"我"是剧中真实存在的人物，即这位年轻男性本人（成年男性，不是中性视角/女性/旁观者），他说话、被照顾、有情绪反应。**提示词层（关键）**——"我"**就是一台摄影机**，不是有身体、有位置的角色：脚本里一个"我"字都不出现，她的脸、前臂、袖口、手、身体不定义不入画，也不写 `a young adult male`／`masculine hand`／`male forearm`／`the viewer` 等视角者实体。"我"在剧本里的**动作与情绪反应，全部翻译成镜头运动**（想靠近/在意=推进／远离/目送=拉远／否认=左右晃／同意=上下点，见 4.6 情绪机位层）。**分层铁律（v1.4）**：以上只管"我"的情绪；若剧情是"她朝我走来"，位移主体是她，走 4.7 物理位移层（锁机、背景钉死、只让她变大），绝不写成 push-in——push-in 是"我走向她"，两义不可互替。画面里只有她与环境；"我"的在场感只靠三样：她对镜头的视线、机位/景别、声音（环境音＋她的台词）。理由：H3 一旦读到一个有身体/位置的"我"，就会去构建这个不存在的视点主人，引发身份混淆、多女主、断肢、参考系漂移；把"我"压成纯镜头，H3 只需处理"镜头怎么拍她最好"，最稳。此口径 2026-12-11 由"零出镜"升级而来——零出镜是被动禁令，"我=镜头"是主动转译。

### 1.2 三层人格与五标签
| 层 | 特质 | 解决的痛点 | 台词示例 |
|---|---|---|---|
| 温度层 | 松弛、有生活气、会犯懒、会笑场 | 去圣人感和 AI 味 | "别贫，先把汤喝了。" |
| 默契层 | 读空气、会接话、会留白、不追问 | 不会爱/表达失能 | "不想说就不说，我在这儿。" |
| 唯一层 | 只对你这样，记得你随口说的话 | 不配得感/渴望被看见 | "你上次说胃不好——这个不冰。" |

五个标签（**前四条本质是成对约束，过火与不足两端都要写进提示词作负面约束**）：
1. **甜妹**——包装非内核，甜来自具体生活动作（指尖贴杯壁、抿嘴笑），不是"哥哥你好棒"；靠清醒制衡。**默认表情（2026-12-10 用户口径）：除悲伤/愤怒剧情外全程浅浅微笑，嘴角微扬＋眼尾轻弯，逐镜写进 `detailed_description`。** 桌面道具不写位移（转杯/推杯会触发 H3 悬空）。
2. **清醒，会犯傻不蠢，会点拨不命令**——主心骨。点拨=替你命名情绪，不是说教。犯傻用行为库（转洒杯子/认错东西/自己绊自己），勿生成夸张表情的"真蠢"。
3. **主动但不烦人**——不追问第二次、进一步退一步、被冷落不演苦情、不用愧疚留人。
4. **同理**——落地为"观察→命名→留白"三步，每句"我懂"必配具体观察；同理≠纠正，帮助须征询式。
5. **专属（只对你这样）**——靠记忆锚点系统落地（台词变体/固定道具/23:47 时间点/签名动作）。

### 1.3 小鸟四维参数（"活泼小鸟"的可执行翻译）
| 维度 | 要 | 不要 |
|---|---|---|
| 体态 | 身轻、头微歪、弹跳感 | 夸张蹦跳 |
| 节奏 | 快进快出、句短、突然留白 | 叽叽喳喳填满 |
| 情绪 | 亮、外放、能带走丧气 | 傻乐 |
| 清醒 | 看得穿逞强、判断力在线 | 空脑 |

### 1.4 视觉锚点（第 21 轮新形象定稿，锁角色一致性，逐集复用）
> **旧口径全部作废**：全粉发、低马尾、雾蓝眼、米色针织、右手无名指银戒——不得写入任何提示词；旧第 18 轮达妮娅融合形象仅作历史沿革。

- **发**：**暖栗棕/浅棕长卷发披肩至胸下，发梢樱花粉渐变**，脸侧留碎发。不是低马尾、不是全粉发。
- **眼**：**蓝紫色大眼**，眼线明显、睫毛长、单点 catchlight；温柔心形脸，纤细轻盈体型。
- **发卡（新专属锚点，替代旧银戒）**：**右侧刘海双条细长银色发卡**，平行别在额前偏右。凡"专属/偏爱"镜头优先给发卡特写/低头拨发卡；**手部镜头不得出现任何戒指**。
- **穿搭（学院风可变外壳）**：**白色短袖水手服**（海军领＋双道浅蓝滚边）＋**浅天蓝领巾蝴蝶结**＋**浅蓝百褶短裙**＋**白色及膝长筒袜**＋**象牙白圆头平底鞋**。无校徽、无可读文字；学院感只是风格，身份仍是 23 岁上班族。
- 2700K 暖光；镜头距离一臂内、平视微俯；气质：温柔浅笑 + 静静观察 + 温柔中藏清醒。
- **仍明确舍弃**：法杖、泡泡异能、华丽洋装、蛋糕底座、红手套、任何奇幻元素；不写未成年化暗示（她是 23 岁成年上班族）。

**固定小动作两个（2026-12-10 修订）**：听你说话时指尖轻贴杯壁、杯子保持静止（旧"转杯半圈"作废，H3 会渲染成悬空杯）；笑之前先抿一下嘴。
**固定道具四件**：马克杯、毛毯、窗边绿植、**便签愿望清单**（经济类场景专属锚点）。
- 便签愿望清单使用边界：只在礼物/收入/花钱类场景触发；不得写成"体谅你没钱"（同情＝坐实不配得感）；清单上必须是具体小物（小发夹/糖/贴纸），不能空泛；跨集复现保留同一张便签、同一笔迹。
**记忆锚点系统**：每集埋一个"我们有过往"的回响——同一句台词的变体、同一个道具、同一个时间点（如 23:47）。剧情不必真连续，锚点复现就激活熟悉感。

## 二、视频框架（双层架构）

**本质**：40–60 秒 POV 短剧＝一次"微型情感供给"，她在几十秒内替用户走完"从被生活磨损到被重新看见"。节奏按**用户的情感状态变化**分，不按"她做了什么"分。
- **恒定层（每集不动）**：五拍节奏、呼吸律、POV 镜头语法、小鸟四维底线。
- **变量层（每集替换）**：场景主题、痛点类型、情绪钩子、参与模式、情绪载体组合。写新场景只填变量层。

### 2.1 五拍规格表（最终职能）
| 拍 | 时长 | 职能 | 用户感受 | 节奏 | 禁忌 |
|---|---|---|---|---|---|
| 牵引 | 0–8s | **纯镜头所见**：直接切入镜头拍到的画面（睁眼/屏幕/价格页/消息）＋声音；**脚本层零"我"，镜头无身体** | 熟悉、无压力 | 声音先行＋视线落点锚定，快 | 让用户先开口/冷启动/**第三人称描写自己的姿态**（"我蜷着""我瘫在沙发上"一律禁）；**不写她的任何人物身影**（见 4.4，防 H3 复制出两个女主）；**不写"我"的任何身体部位**（见 4.5） |
| 发现 | 8–15s | **双向发现**：用户发现她＋她发现痛点，但先给合理第一反应（惊讶/不解/假嗔）顺带交代背景，2–3 秒快速软化 | 被看见 | 视线由你及物再回镜头，静 | 诊断句"你怎么了"/过度对抗/软化拖沓 |
| 接住 | 15–30s | 她进入应对，用户第一次回头（注意力交叉点，写成视线切换） | 被接住 | 视线落点切换＋景别推进，动 | 直接上手修/替用户决定；写"我"的动作 |
| 抬升 | 30–50s | 用户行为仍在继续但回头频率增加、互动密度上升 | 被抬高 | 一个连续镜头叠 2–3 个签名细节，定 | 空泛情话/平均用力 |
| 专属 | 50–60s | 视线锁定她成唯一焦点，签名/修复锚点留余韵 | 被专属 | 定格或退半步＋字幕，余 | 每集换动作/无锚点 |

- **情感递进链**：被需要→被看见→被接住→被抬高→被专属。
- **呼吸律**：快→静→动→定→余。小鸟靠"静""定"两拍立住清醒，不靠全程活泼。
- **首次回头落在接住拍**（约 30s 注意力交叉点），她从背景变焦点靠"我主动看她"完成，不靠她凑到面前；且这次"回头"写成**视线切换**而非身体转身（4.5）。

### 2.2 变量层插槽表（每集填这五项）
| 插槽 | 填什么 |
|---|---|
| 场景主题 | 一个生活切片，不是剧情 |
| 痛点类型 | 状态/形象/情绪/社交/生活，选一 |
| 情绪钩子 | **认知重估命题**：把哪个厌烦场景的旧解读换成什么新解读（先定这一句，五拍都为它服务） |
| 参与模式 | 她动手 / 她加入 / 她只在场 / 失谐修复 |
| 情绪载体组合 | 共同参与/身体动作/环境氛围/台词的组合（见 2.5） |

### 2.3 情绪钩子互斥池（选过就换，防同质化）
被接纳 · 被陪伴 · 被记得 · 被允许脆弱 · 被偏爱 · 被等待 · 被目送 · 被加入 · 被允许 · 被同盟
**已用**：出门=被接纳，雨天=被陪伴，生日=被记得，崩溃=被允许脆弱；赖床=被允许，游戏=被加入，受挫=被允许脆弱，礼物=被偏爱，朋友高就=被同盟，加班晚归=被陪伴，发薪日=被偏爱，约会=被等待。
> 同一钩子连续两集不得复用；新集优先选未用过的钩子。

### 2.4 抬升拍情话句式轮换表
**使用前提（铁律）**：抬升拍台词只是点睛不是主力。情绪载体优先级 共同参与 > 身体动作 > 环境氛围 > 台词。每集抬升拍台词 ≤2 句，其余靠动作／氛围完成；抽象词（累/难过/压力）全场不超过一句。

| 族 | 功能 | 适配钩子 | 句式骨架 |
|---|---|---|---|
| A 在场承诺 | 用"我不走"替代"你别怕" | 被陪伴/被允许脆弱 | "就这么待着，我哪儿也不去" |
| B 具体记忆 | 搬出只有你们知道的细节 | 被记得/被偏爱 | "你上次说X——这个（不/正好）Y" |
| C 同盟站队 | 站你这边一起不服 | 被同盟/被加入 | "他那个有什么了不起的，我又不认识他" |
| D 自嘲化解 | 把压力揽自己身上用玩笑卸掉 | 被偏爱（经济类） | "看不起我？我就值这些" |
| E 退路许可 | 把退出权还给你 | 被允许/被接纳 | "不想说就不说，我在这儿" |
| F 假嗔独占 | 假装生气表达在乎 | 被偏爱/被同盟 | "你要是敢X我真生气" |
| G 同类共担 | "我也一样"拆掉照顾者姿态 | 被允许脆弱/被陪伴 | "我今天也烦死了"＋"反正今天结束了" |
| H 当下锚定 | 把此刻定成"这就够了" | 被允许/被接纳 | "今天不X了，就这样也挺好" |
| I 悄悄话独占 | 靠物理距离＋私密语气，内容不重要 | 被偏爱/被专属 | 踮脚耳边说，可短到一个字 |
| J 陪玩投入 | 加入你的活动跟你一起较劲 | 被加入 | "再来一把，我看着你赢" |

**禁用/停用清单（全片）**：
- "你在我这儿不用…" —— 停用（已用≥2 次，同质化源头）
- "你怎么了 / 你是不是…" —— 禁（诊断句，退回全知视角）
- "有我在 / 一切都会好的" —— 禁（空泛情话）
- "其实…挺好的 / 你应该…" —— 禁（说教，触发 I 人压力）
- "我理解你" —— 禁（理解要演出来，不说出来）

**轮换规则**：写新集前先查档案 §3.4 登记栏选未用过的族；同族连续两集不得复用；某钩子下适配族用尽则造新族并回填档案；同一钩子连续两集不得复用（换族不换钩子可以）；台词之外必须至少一个动作或氛围载体。

### 2.5 矛盾分级 → 参与模式 + 情绪载体优先级
**根本纠正**：真正的轴不是"解决 vs 逃避"，而是"**站你对面 vs 站你旁边**"。项目不解决问题，只做情绪充能。

| 级别 | 类型 | 参与模式 | 例子 |
|---|---|---|---|
| ① | 可解决小摩擦 | 她动手但问你一句 | 挑衣服/选择困难 |
| ② | 不可解决但可共鸣 | 她加入你的发泄方式，不打乱你 | 熬夜游戏/想躺平 |
| ③ | 深层打击 | 她只在场，不分析不支招 | 工作受挫/被比较 |
| ④ | 失谐修复 | 她没接住→回来修复 | 她说错话、你沉默 |

**情绪表达四载体优先级**：共同参与（一起打/一起不甘）> 身体动作（蹭/抢手柄/靠过去）> 环境氛围（不关屏幕/递水/留灯）> 台词（容量最小最易同质化，只在关键拍点睛）。

## 三、理论地基（指导写法的底层逻辑）

- **核心命题**：调节不是一个人完成的，是在关系里被"组建"出来的——她的神经系统成为他的外部调节器（＝情绪充能）。
- **五大机制映射**：依恋（退出通道＋包办启动）· 抱持（关心剂量可控不轰炸）· 共同调节（共同参与，非围观式安慰）· 情绪镜映（鼓脸颊装生气的机制）· 游戏治疗（一起打游戏，目标不是解决问题）。
- **标记性镜映**：镜映需后效性（紧跟情绪）＋标记性（夸张化游戏化，与真实焦虑区分）。鼓脸颊＝"我看见你的挫败，但用一种不用你负责的方式演出来"。**无标记镜映（真跟着愁眉苦脸）会把她情绪错误归因到用户身上，反而加重。** → 小鸟活泼不只是可爱，是标记性的载体。
- **失谐—修复**（唯一被反复证实的因果杠杆）：健康互动协调只占约 1/3，决定质量的是失谐后能否修复。**必须单集内闭环**。修复台词不是"我永远懂你"，是承认"我刚才掉线了/我瞎说的"。
- **锚点分工**：签名锚点（鼓脸颊/惊喜表情）每集可现；修复锚点只在高风险场景（她容易说错话）周期性复现。两类分工，不互相取代。
- **退行性误用防线**：绝不把成年人真当婴儿照顾——单向照顾者结构会滑向妈系、加重不配得感。靠"决定权还给用户"＋"双向性"（她打哈欠/靠过来/因你笑了才亮）防守。

## 四、闯入机制 + POV 镜头语法

### 4.1 闯入机制（叙事修正）
- 短剧本身对用户现实是一种"闯入"；POV 须贴近用户原本行为模式进入，女主一开始**不作为主角被锁定视线**。
- **视线递增暗线**：用户主要行为持续（看比赛/打游戏）→ 她的存在由**道具/声音**暗示（不放人物身影，防 H3 复制出第二个她，见 4.4）→ 她首次正面入画 → 用户首次回头 → 回头频率增加 → 视线锁定她。约 30s 两条注意力曲线交叉。
- **得知反应链条**：不知情（她有自己的节奏）→ 突然察觉（动作停半拍）→ 得知反应（标记性外化）→ 进入应对。
- **得知反应台词规则**：✅ 反应句可说（描述眼前事实＋惊讶/假嗔＋顺带交代背景，如"哇这么晚你还玩""说好的晨练呢"）；❌ 诊断句禁（"你怎么了""你是不是不开心"）。判断标准：**描述事实 vs 下诊断**。
- **快速软化的物理锚点**：惊讶到理解之间必留可见转折动作（啧一声/放下东西/坐过来），2–3 秒完成，不展开对抗。

### 4.2 POV 镜头语法（写 detailed_description 时逐条遵守）
- 前 3 秒以**视线落点＋环境音**锚定在场感（＝"我的行为在继续"）：眼光落在眼前之物（屏幕/桌面/门/道具），耳朵先"进屋"，**脚本层零"我"，镜头无身体**（见 4.5）。
- 她直视镜头＝直视你；她视线移开＝情绪翻转前兆。
- 环境音先进、画面后进（耳朵先"进屋"）。
- **画面绝不出现"我"的脸、镜子、倒影**（落地写法见 4.3）。
- **剧情靠镜头运动/视线落点变动推动，不靠"我"的肢体动作**——"我"的情绪反应一律转译成推/拉/摇/点（见 4.5/4.6），"她"的位移走 4.7 锁机——两层不可互替。
- 走路用手持呼吸感，坐定用静态。
- 竖屏中心 1/3 放她，字幕避开底部。
- **单镜头 ≤10 秒，多小镜头无缝拼接**——40–60 秒约拆 5–8 个 `[Shot N]`，五拍可一拍多镜。
- 尺度红线：改变落在认知不落在行为结果——结尾不要拍"用户真的出门了/收拾好了"，拍她的表情、视线落点、一个轻松定格；结尾的"我"反应（目送/怅然）转译成镜头缓拉远，不写"我"的身体（见 4.6）。

### 4.3 H3 渲染短板规避：镜面与文字（硬性口径）

**★ 总纲：H3 没有负向提示词通道，正向提示词里的否定会被当成正向执行（2026-12-12 用户点明的模型级事实，最高优先级）**
- 原理：MiniMax H3 不存在 negative prompt；写进正向词的 `no X` / `never X` / `does not X` / `without X`，模型会把 X 的**概念本身**当作要生成的内容读进去。所以"不许特写"会画出特写、"不看镜头"会看向镜头、"没有第二人"会招出第二人——**否定＝反向强调**。
- **通用做法：一切画面/实体/外观/表演意图都写成正向陈述（描述"是什么"），不写"不是什么"。** 需要"她专注看花"就写 `her eyes stay on the flowers`，不写 `never looks at camera`；需要"全身"就写 `seen whole from head to feet at a steady distance`，不写 `no close-up`；需要"无戒指/手表"就**不提**戒指手表（靠参考图锁），不写 `no rings/no watch`；需要"她站定"就写 `already standing in place`，不写 `no one walking`。
- **授权例外（实测有效、可保留的否定句）**：① 角色计数 `Exactly one instance ... never two`（4.4）；② 机位锁定 `no push-in / no pull-back / no zoom / no dolly / no truck / no retreat / no drift`（配正向 same-size／fixed-distance 锚句才生效）；③ 音频层 `no human voices` / `no music` / `Complete musical silence throughout`（无 BGM 硬约束）；④ `no change in scale`（same-size 配套）。除此之外**一律正向化**。

H3 对**镜面/反射面**与**画面内文字**的渲染明显不稳——反射会糊、会漂移，文字会乱码、会变形。宁宁剧一律把信息从"画面渲染"转移到"动作＋声音＋背景交代"，按以下口径写：

**镜面（能避就避）**
- 不写镜子、玻璃反光、水面/金属高反射、屏幕倒影、瞳孔里的环境映照。场景材质优先哑光（木质、布艺、磨砂、暖光漫射）；窗光写成 `soft diffused daylight`，不写玻璃本身。
- **不用 "no reflection in glass/screen" 这类否定句**——否定词会把镜面概念带进生成。改为在 detailed_description 用正面陈述落地：`The scene uses matte wood and fabric only, with no mirror-like surfaces in frame.`
- 蓝紫眼睛的 `controlled specular` 只保留单点 catchlight，不写环境映照或程序化反射。
- 受 4.2 红线约束：画面里永远没有"我"的脸、镜子、倒影。

**视线落点（2026-12-12 实测追加，禁止"看镜头"否定句）**
- 需要她"不看镜头"（牵引拍/练球/忙自己的事）时，**用视线落点正向句**、不写否定句：`her eyes stay on her ball and the racket` / `her gaze stays on the court ahead` / `her attention stays on the props in her hands`。
- **禁** `never looks into the camera` / `never turns toward the lens` / `does not look at the camera`——否定暗示把"看镜头"概念带进生成（与镜面否定句同族；第 9 轮 `no body in frame` 补出腿也是此理）。实测：镜 1 写了 `never looks into it` 仍生成她正脸对镜头微笑。
- 配合 subject_definitions 的 `a faint constant smile`（甜妹底色）时必须同时给出注意力落点，如 `a soft faint smile while her attention stays on her own play`，否则特写镜头会被读成"对镜微笑"。

**静态"不看镜头"拍必须用侧脸＋横向偏离落点（2026-12-12 第9轮实测，硬性）**：视线落点句 `her eyes stay on the flowers in her arms` 只在**有持续动作**的拍有效（走下台阶时 H3 注意力被位移占住，镜2 实测全程低头成功）；**静态停住的拍（牵引/发现）落点若在怀里＝与镜头同方向**，H3 必然渲成正脸直视（镜1/镜3 实测翻车）。此类拍必须：① 身体＋头＋脸一起写成侧向 `Her upper body, head and face are turned clearly to [left/right] side into a near-profile view`，`the lens sees the side of her face rather than its front`；② 视线落点移到**横向偏离镜头光轴的第三方道具**（侧边的 planter / leaves），不落在怀里；③ **朝向句放 detailed_description 段首**，并加 `from the opening frame`＋`hold that sideward turn from the first frame to the last` 贯穿锚；④ 察觉/发现的戏剧张力只靠**指尖微动作＋浅笑收放**，禁写 `some small presence caught her attention`／`her head inclines`（会让 H3 先渲"抬头察觉"＝正脸直视）。侧向锚句若排在"察觉"句之后会失效（镜3 r14 前半正脸、后半侧脸；提到段首后 r15 全程侧脸）。

**文字（交给后期，不交给 H3）**
- 画面内不出现需要 H3 渲染的可读文字：手机屏幕消息、招牌、菜单字、便签字迹、字幕、角标。
- 信息改由**角色动作**（指尖贴杯壁/扣手机/拨发卡）＋**环境音**（手机震动/门铃/提示音）＋**summary 背景交代**＋**中文台词**承载。
- 便签愿望清单只作为**道具外形**出现，不要求渲染可读字迹；清单内容由台词交代。
- 合规角标"非真人"**不写进 H3 提示词**，改为后期制作叠加；H3 只输出干净画面。
- 例外：`<d>[中文台词]</d>` 是配音/字幕声音层输入，按熙云格式保留，不属于"画面文字"。

### 4.4 单角色唯一性：绝不允许画面出现两个宁宁（硬性口径）
H3 在 POV 场景里高概率把"背景中的她"渲染成**第二个完整人物**（实测：前景特写＋背景桌边各一个棕发粉梢女性）。根因是牵引拍写了"余光中一个身影／她在中景慢慢转杯子"这类**背景人形指代**，模型把它实体化，再叠加 `<Picture 1>` 角色参考，产出双份。按以下口径写：

**牵引拍彻底不写她的人形**
- 删掉所有"背景中一个模糊身影／她在余光／中景的她／远处一个女人"等描述。牵引拍里她**零人形出镜**。
- "她已到"改用**道具与环境**暗示：桌上已放着一杯冒热气的饮品、椅子被轻轻拉开、门铃刚响、手机刚震过。首次正面出镜放到发现拍。
- **2026-12-11 实测追加：牵引拍连"点名＋画外方位"都要清零**。不要写 `Lili is not in frame yet`、`her voice comes from beside the frame`、`no figure of her`、`no second body` 这类句子——只要点出她的名字或把她锚定在"镜头旁"，H3 就会把她实体化；一旦镜头同时在缓推/沿街前进，模型为了维持"她在镜头旁"会让她**倒退着走向门/背景**，变成第二个位移主体（用户实测：Shot 1 生成成"莉莉倒退到门边"）。牵引拍正确写法：**全镜零角色指代、零 `(S1)` 台词行**，`subject_definitions` 只留画风（编号顺延为 `<Subject 1>`），detailed_description 只写环境＋镜头运动＋环境音，用正向句 `Only the matte wall, the doorway and soft light occupy the frame.` 收尾。她第一句台词顺延到发现拍，入画后再说。

**牵引拍两种合法形态（2026-12-11 晚补充，先判定再写）**：
| 形态 | 触发 | 写法 |
|---|---|---|
| A. 静态纯环境牵引 | 用户要"她尚未入画、先闻其声" | 严格按上一条：零角色指代、零 `(S1)` 台词、只留画风 `<Subject 1>`、只写环境＋镜头缓推＋环境音 |
| B. **动态并肩跟拍** | 用户要"两人一起走／侧身拍她走路／走路途中发现目标"（如夜店门口剧情） | 她**本就在画中**，不适用零角色指代规则；用下面四要素写，重点是**位移主体唯一＝同向同速跟拍** |

**形态 B 四要素（缺一扣分，专治"倒退到门边／背景放大"）**：

> **2026-12-11 晚二次实测纠偏（硬性，覆盖上一版）**：即使写了 `walks forward alongside her at a constant distance`，H3 仍把她生成成"**面对镜头走＋背后参照物放大＝倒退感**"。根因：`forward alongside`＋背景视差被理解成**纵深位移**——她朝镜头走＋镜头同时后退跟拍，背景放大正是镜头后退的物理证据。**修法：把镜头运动从纵深前进改成纯横向平移（lateral truck）**，横向视差只有左右移动，不会让背景放大/缩小，从物理上根除倒退错觉。

1. **纯横向平移，禁一切前后推拉**：`The camera travels sideways in a level, steady move at a walking pace, keeping a constant distance and a constant height beside her — the camera moves only parallel to the street, never pushing toward her and never pulling away from her.` 镜头只做**左右平移（lateral truck / tracking shot）**，绝不写 `walks forward / advances / follows behind` 等纵深位移词——这正是上一版被误解成"镜头后退"的元凶。
2. **背景横向掠过＋距离恒定（关键）**：`The shopfronts and awnings slide horizontally across the frame from right to left and pass out of view at an even rate, their distance to the lens staying unchanged — a flat sideways parallax only, with no approach, no retreat, and no enlargement or shrinking of the background.` **必须写死 `distance staying unchanged` 与 `no enlargement or shrinking`**——"背景放大"就是镜头后退的证据，封死这条路。方向明确写 `from right to left`，不写含混的 `slide backward past them`。
3. **她侧身朝前、走路时不看镜头**：`She walks at the same even pace in clean side profile, her face and body pointing along the street toward the right of the frame; the lens shows the side of her face and her profile, not her front, and she does not look at the camera while she walks.` 用 `clean side profile`＋`not her front` 明确朝向，别用抽象的 `side three-quarter profile`（H3 会生成成正脸朝镜头）。
4. **转头是唯一朝向变化、无纵深位移**：走路的视线变化写 `she turns her head toward the lens ... the focus then lifts past her to the street ahead ... she turns her head onward to follow that direction`，**只转头、不给 `advances / walks toward / grows larger`**。走到门口停下后再交给下一拍（锁机＋她位移）。

**形态 B 的角色/台词**：她既已入画，`subject_definitions` 就要完整写 `<Subject 1> is <角色>` ＋ `<Subject 2>` 画风，`retention_analysis` 按两人写；台词写进本镜 `(S1)`，不必顺延。判形态时以**用户描述为准**：只要出现"一起走／并肩／边走边／侧身拍她走路"就是 B，不要机械套 A 的零角色指代。

**每一镜都加单实例约束**
- 有宁宁出镜的镜头，detailed_description 场景定调后写：`Exactly one instance of <Subject N> appears in this shot — the same Ningning, never two. The background holds only empty matte furniture, a plain wall and soft light, with no second figure of her and no other woman.`
- `<Picture 1>` 只作身份参考，绝不写成场景里的第二个实体；`<Subject N>` 是画面里唯一的她。
- 角色计数的 `exactly one / never two` 是本节授权的有效写法，与 4.3"镜面/文字不用否定句"不冲突（见本节末）。

**取景距离全镜一致（2026-12-12 实测追加，硬性）**：同一镜内不得既写"她在远处"（`across the net` / `on the far half` / `in the distance`）又写"看清服装细节"（`read clearly at medium distance` / `the outfit reads clearly`）。远景看不清细节、中景才看得清，两诉求冲突时 H3 的折中方案是**前景拉一个特写她展示服装＋背景保留一个她满足"远处"**＝双女主（用户实测：网球场镜1生成"前景特写白裙精灵＋背景球场第二个白裙人"）。修法：**全镜锁定一个取景距离**——横移/中景镜统一用 `held at a steady medium distance that shows her from head to feet`，删掉所有 `read clearly ... at medium distance`；要交代外观靠 `<Subject 1>` 定义与 `<Picture 1>` 参考图，不靠镜头拉近。取景距离一旦定下，全镜（summary＋detailed_description＋retention）保持一致。

**首帧取景：正向句必写，半身/特写可接受（2026-12-12 第6轮定稿，从"硬否决"降级；用户裁定"乙"）**：即使全镜已锁中景、即使全用正向句，H3 仍可能在**开头几帧**给半身/脸部特写，再跳回全身中景（实测：石阶捧花镜第5轮 f1–f3 特写＋直视镜头，第6轮改正向句后 f1–f4 半身但视线已低垂、f5 起全身）。**这是模型固有先验**——H3 看到 `<Subject 1>` 详细外貌定义就把镜头渲成人像近景开场，正向句压不住。**裁定：首帧半身/特写不再作为否决项、不再为此反复重跑**（边际收益为零，第4/5/6 三轮均卡此点）。通过条件改为只看四项：① 视线正确（该镜不看镜头时 `her eyes stay on ...`，无直视）；② 单角色唯一；③ 服装锚点齐全；④ 中段全身中景稳定。四项全过即判该镜通过，首帧半身接受。

仍须保留的正向句写法（它们能修好"看镜头/视线"，不是为消除特写）：summary 写 `A woman in a white dress is already [doing X], seen whole from head to feet at a steady medium distance, her eyes lowered to [object].`；detailed_description 在 `[Shot 1]` 场景定调后用 `The camera holds one fixed medium distance from the first frame to the last: Lili is seen whole from head to feet, and her body stays exactly the same size in every frame — no push-in, no pull-back, no zoom.`（`no push-in/pull-back/zoom` 是治拉远授权句，可留）。**全文禁写 `no opening close-up` / `no face close-up` / `opening beat (牵引)`**（否定句会把"特写"概念招进来，且第5轮实证诱发直视）。本条是取景距离一致性的特例，与上面"取景距离全镜一致"配套执行。

**连续镜"双女主"闸门（2026-12-11 晚实测，硬性）**：相邻两镜都写她位移时，H3 会把**上一镜的行走状态**与**本镜的出场位移**叠加，生成两个她（用户实测：Shot 2 台词前出现"一个还在行走、一个从酒吧门里出来"）。**修法：需要她"已在某处"的镜头，写成首帧即已站定、零出场位移**——`She is already standing in place just outside the doorway ... holding her position at an unchanging distance and an unchanging size in the frame for the entire shot`，并正向补 `there is no one walking, no one arriving and no one coming out of the doorway anywhere in the frame`。**禁** `steps into view`／`advances into the glow`／`walks in`／`steps close` 等出场位移词，summary 与 soundscape 也要同步删（`as she steps close` 改 `a gentle rustle of her sleeve`）。上一镜已经走到门口，本镜就让她直接站在门口说话，不要再"走进来"一次。

**连续镜"台词重复"闸门（2026-12-11 晚实测，硬性）**：相邻两镜**禁用同一句台词或同一句开头**——H3 会把上一镜的台词状态带到本镜，导致同一句被说两遍（用户实测：Shot 1 结尾"你刚刚在看那边哦~ 想进去？"，Shot 2 开头"想进去？姐姐带你见见世面~"，结果镜头二把"想进去？"说了两次）。**修法：一句话只在一镜说完整，下一镜直接接新信息**（上镜问"想进去？"，本镜只说"姐姐带你见见世面~"，不再重复问句）。检查每个 `<d>...</d>` 的开头几个字在相邻镜是否雷同；变体也不行（"想进去？"／"想进去吗？"判为同一句）。台词块的 summary 若复述台词也要同步去重。

**背景只写死物**
- 背景只允许：哑光木桌椅、素色墙面、绿植、暖光灯、门框、窗光。禁止出现"一个身影／有人坐着／另一个客人／店员"等任何人物指代，哪怕是模糊的。
- 需要交代"她在等你"时，用她提前点的杯子、拉开的椅子、她的一句画外音来承载，不靠背景人形。

**与 4.3 的口径区别**：4.3"不用否定句"只针对镜面/反射类视觉特效；角色计数用 `exactly one / no second figure` 是有效且必要的，两者不冲突。

### 4.5 "我"即镜头：剧本人物 → 提示词转译（2026-12-11 v1.3 重构，硬性）
**两层分离（本节总纲）**：剧本设计上"我"是**剧中真实人物**（成年男性、被陪伴者、会点头会摇头会走近）；但提交给 H3 的提示词里，"我"**只是一台摄影机**——脚本层一个"我"字都不出现，"我"的一切动作与反应都**翻译成镜头运动**。不要为"我"定义身体、位置、朝向，也不要纠结机位是否等于"我"的生理视点；镜头唯一要考虑的是"怎样呈现她最好看、最贴情绪"。H3 不需要理解有一个隐形人在场，只需要知道镜头怎么动。

**为什么这样最稳**：H3 一旦在提示词里读到一个有身体/位置的"我"（哪怕只是 `first-person viewpoint`、`the viewer watching`、`my hand resting`），就会主动去构建这个视点主人，于是出现身份混淆、第二个女主、断肢、背景被拖动。"我=镜头"把整个视点主人从生成任务里删掉，H3 只处理"她＋环境＋镜头运动"，这是它最擅长的。

**转译对照（剧本层 → 提示词层）**
| 剧本层"我"的写法（构思用，绝不入提示词） | 提示词层落法 |
|---|---|
| 我想靠近她（"我"主动的情绪） | 镜头推进 push-in（`The camera pushes in gently toward her.`）——**这是我走向她，不是她走向我** |
| 她朝我走来（"她"主动的位移） | **不写 push-in**；走 4.7：机位锁死＋背景钉死＋只让她变大（`Only she advances toward the lens...`） |
| 我后退／我目送她离开 | 镜头拉远 pull-back（`The camera pulls back slowly.`）——这是我退开，不是她走开 |
| 我摇头／我不认同 | 镜头左右轻晃（`The camera sways gently from side to side.`） |
| 我点头／我认同 | 镜头上下轻点（`The camera dips and rises in a small nod-like motion.`） |
| 我看向桌面／看向她 | 焦点/视线落点转移（`The focus lowers to the table, then lifts to her eyes.`） |
| 我注意到她（情绪节拍） | 景别变化／焦点切换，主语一律 `the camera`／`the frame`／`the focus` |

**执行规则（硬性）**
- **不建视角者 `<Subject>`**：`subject_definitions` 只有宁宁（Subject 1）＋2.5D 画风（Subject 2），无第三主体；绝不写 `a young adult male`／`masculine hand`／`male forearm`／`the first-person viewpoint holder`／`the viewer`。
- **提示词里零"我"身体**：不出现手、袖口、前臂、手指、身体、肩膀——前景有物只写物本身。detailed_description 主语只用 `the camera`／`the frame`／`the focus`／`the shot`，不用 `I`／`my`／`we`／`the viewer`。
- **删掉视角者 retention 行**：retention 只保留宁宁与画风。
- **"我"的在场只靠三样**：她对镜头的视线＋镜头运动＋声音（环境音、她的台词）。
- **首次回头（接住拍）写成焦点/视线转向**，不是身体转身：`the focus turns to her for the first time`。
- **物理接触场景**：需要"碰手背/递物"时，只拍她那一侧（她伸手停在半空、她的指尖轻触某处后收回），不写"我"的手回应；"我"的接收靠她的表情与视线确认。**剧本层允许"我"伸手这个动作，但提示词层必须转译成她单侧动作＋镜头轻推进**，绝不写出一只"我的手"。

**递物后的紧接镜禁止"两者之间持有"措辞（2026-12-12 第10轮实测，硬性）**：若上一镜是"她把花/物递向镜头"，下一镜（破防/专属）**禁写** `Having offered the flowers`／`the bunch held between them`／`toward her lips` 等暗示"我"在场接物的措辞——实测即使删了 `between them` 仍会渲出一只画外"我的手"握花（因上一镜递物语义延续）。**修法**：把道具改写成**全程只在她自己手里**——summary 与 detailed 都写 `the bunch held in her own arms against her own chest the entire time`／`gathered in the crook of her own arm`，删掉一切"递/接/between them/向镜头举"的动作；用 `The grass, the path and that one figure are all that appear` 正向锁定画内只有她。**注意**：正文中禁写 `nothing enters the frame from outside` 这类否定句（H3 无负向通道，会把"画外伸手"概念带进来），只用正向"只有她与环境"句。

**破防娇羞必须给物理动作锚（2026-12-12 第10轮实测，硬性）**：破防不能只写抽象情绪词（`freezes`／`color rises`／`eyes dart away`）——实测这些会被甜笑＋近距盖过，渲成全程甜笑无破防。**必须给一个 H3 能渲的具体物理动作**：`one of her own hands rises to cover her own mouth`＋`a sweet smile slips out between her own fingers`（手掩嘴＋笑从指缝透出），或 `peeks at the lens over the top of her own bouquet`（花上方偷瞄）。破防闭环＝撩（practiced gleam 偷瞄）→ 自己先破（手掩嘴／脸红到耳尖／眼神躲闪）→ 甜笑从指缝透出、红晕留住。道具（花束）改由她**另一只手臂**抱持，避免与掩嘴手抢同一只手造成断肢/多余手。

### 4.6 情绪化机位语言：默认映射表（2026-12-11 v1.4 硬性，出稿默认）
**核心**：镜头是"我"的表达器官。剧本里"我"的每个**情绪反应**，**默认转译成一种镜头运动**。这套映射是出稿默认值——写 detailed_description 时先问"这一拍'我'的情绪是什么"，再按表选机位，无需逐集确认。H3 对纯镜头运动（推/拉/摇/点）的还原远好于对人物相对位移的还原，所以这是安全区。

**⚠️ 语义分家（v1.4 铁律，先分清再选表）**："走近/走开"这类词在剧本里有两种相反含义，**不能一律翻成推/拉**：
- **"我想靠近她"（我主动的情绪）→ 推进 push-in**：主语是镜头，画面里她变大＋背景产生视差，读起来是"我朝她过去"。
- **"她朝我走来"（她主动的位移）→ 绝不推镜，走 4.7**：机位锁死、背景钉死、只有她变大，读起来才是"她朝我过来"。一旦推镜，就变成"我走向她"，语义反转。
- 判断口诀：**谁在走，谁就是位移主体；一个镜头只允许一个位移主体。** 我走＝镜头动；她走＝镜头不动、她动。情绪映射表（下表）只服务"我的情绪"，**不服务她的位移**。

**默认映射表（仅"我"的情绪反应，逐字可用；她的位移走 4.7）**
| 剧本层"我"的情绪反应 | 镜头运动 | 英文落法 |
|---|---|---|
| 想靠近／在意／被吸引（**我**主动） | **推进** | `The camera pushes in gently toward her, easing to a steady stop.` |
| 远离／目送／抽离／失落（**我**主动退开） | **拉远** | `The camera pulls back slowly, widening the frame around her.` |
| 否认／摇头／动摇／迟疑 | **左右轻晃** | `The camera sways gently from side to side in a slow, restrained motion.` |
| 同意／点头／认可／会心 | **上下轻点** | `The camera dips and rises once in a small nod-like motion.` |
| 注意到／注意力转移 | **焦点切换** | `The focus lowers to the table, then lifts to her eyes.` |
| 凝视／专属锁定 | **定机** | `The camera holds steady, centered on her.` |
| **她朝我走来／她走开（"她"主动）** | **不走本表 → 4.7 锁机** | `The camera is locked off on a tripod... Only she advances toward the lens...` |

**运动分寸（防糊铁律）**
- **单一动作（默认）**：一个镜头只做一种机位运动（推/拉/摇/点/定 选一），幅度 微小、克制、慢，结尾 `easing to a steady stop`；禁复合运动（推＋环绕＋升降**同时叠加**）。
- **剧情指定的串接机位（2026-12-12 例外，硬性）**：默认仍是一镜一动作；但**当剧情明确要求一个镜头内先后完成两段机位动作**（如"以她为中心环绕→镜头下降仰视＝我坐下看她"）时，允许**串接**，不算违规复合运动。串接四条件缺一不可：① **显式串行**——前一段必须 `After the arc has come fully to rest` / `once the ... has stopped` 明确收尾后，后一段才开始，两段绝不同时（叠加仍禁）；② **每段各写一次缓停**，主语永远 `the camera`；③ **位移主体唯一**——全程只有镜头动，`same size in every frame`／`distance staying unchanged` 护栏照写（环绕时也一样，防拉远）；④ **只有一个位移来源**——两段都是镜头动、她不动（她是环绕中心、位置与大小恒定），不得同时让她位移。轨迹写到提示词里，不写"我"的身体／`seated`／`sit down`——"坐下"一律转译成机位视高下降＋tilt up（S13「我=镜头」，脚本层零"我"）。**串接靠剧情契约成立，不靠情绪映射表**——它不属于 4.6 情绪映射表的"我的反应"，而是用户明确指定的调度，因此不套"单一动作"扣分；审计时按本节四要素判，不按"复合运动"扣分。**失败兜底**：H3 若只执行其中一段（实测常见于环绕/下降二选一），拆成相邻两镜（镜a 环绕＋镜b 下降仰视），后一镜按 4.4 首帧站定零出场位移处理。
- **晃动只给"动摇/否认"用**：且必须是 `gently`／`restrained`／`once` 的小幅，禁 `shaky cam`／`handheld shake`／`whip pan` 大幅词（会触发五官漂移、画面糊）。
- **主语永远是镜头**：`the camera`／`the frame`／`the focus`，不是"我"也不是她的身体。

**与"她自己动"的区分（v1.4 强化）**：上表只转译**"我"的反应＝镜头动**。若剧本是**她自己在做纵深位移**（她朝镜头走来、她走开），走 4.7 特例规则。**严禁把"她朝我走来"写成"缓慢 push-in＋背景钉死"**——这两句互相矛盾：push-in 是镜头位移，必然带来背景视差/外扩；背景钉死只属于锁机。她走来只能是"锁机＋她变大"（她主动），我走向她才是"推镜＋背景视差"（我主动），语义相反，不可互替。

### 4.7 她自己的纵深位移：参考系锁定（v1.3 降级为特例，硬性）
**触发范围收窄**：本节只管"**她自己**在做纵深位移"（她朝镜头走来／走近／走开，命中"走来／走近／靠近／走向我／approach／walk toward"）。"我"的反应已由 4.6 的镜头运动承担，**不要**再把她的位移写成"我推进"糊弄过去——她主动走来和我主动靠近是两种情绪。

**莉莉"倒退走来"的真实根因**：脚本同时下了两个打架的命令——"她朝我走"（她应变大）＋隐含"机位后退跟"（她大小不变）。H3 两个都照做，只能拖背景和稀泥。**修法不是抽象地"锁机位"，而是位移主体唯一：一个镜头只让一个东西动，镜头里所有运动描述都服从这一个选择。**

**"她朝我走来 ≠ 缓慢 push-in"专项（v1.4）**：另一个高频错法是把"她朝我走来"翻成"缓慢 push-in，背景钉死"——但 push-in＝镜头向她移动＝**我走向她**，与背景钉死互斥（推镜必带背景视差/外扩）。写"她走来"时只能用 4.7 的四要素（机位锁死＋背景钉死＋只给她位移＋朝向不翻），**画面上她变大而背景一动不动，才是她在走向固定的"我"**。要表达"我也朝她靠近"必须另起一镜、明确写成推镜，不能塞进同一镜。

**她走向镜头时的四要素（命中即查，缺一扣分）**
| 要素 | 正向写法（逐字可用，禁词表内不写 no/not） |
|---|---|
| ① 机位锁死 | `The camera is locked off on a tripod at a fixed eye-level position, framing the street without any dolly, truck, retreat or drift.` |
| ② 背景钉死 | `The storefronts, lamp posts, road markings and parked cars stay fixed in their positions in the frame throughout the shot.` |
| ③ 只给她位移 | `Only she advances toward the lens, her figure growing steadily larger, her feet landing one after another on the same fixed pavement.` |
| ④ 朝向不翻 | `Her face and body remain oriented toward the lens for the entire approach.` |

**内联 S4 机位规则**（S13 不挂 S4，必须自带）：三脚架锁定（locked-off）＝构图/焦距/地平线首尾不变，**仅人物在画框内运动**；一个镜头一个主运动＋写明速度，禁复合运动（推＋环绕＋升降）。对应 S4 翻车条目"人物一动镜头跟着飘 → 写明三脚架锁定、背景静止、仅人物在画框内运动"。**例外**：剧情明确指定的两段机位串接（见 4.6「剧情指定的串接机位」）不按此条判违规，但须满足其四条件。

**三档兜底（正面走来仍飘时依次降级，无单一默认）**
1. **斜向走来**：`she walks along the street on a slight diagonal toward the fixed lens`——斜切给视差线索，H3 最容易算对。
2. **走近→停住→抬头**：切两步，走到定点停稳再抬眼看镜头，牺牲流动感换稳定。
3. **人不动、镜头极缓推近**：`she stands still and the camera pushes in almost imperceptibly`——纵深位移全交给镜头（此时已转回 4.6 的"我推进"），最稳但失去"她主动走来"的闯入感。

**音频辅助**：`footsteps growing steadily closer in volume, approaching from a distance`——由远及近的脚步声是独立纵深线索。

**位移主体唯一性铁律（通用，取代旧 4.7 四档表）**
- 一个镜头只有一个位移来源：要么镜头动（4.6 情绪化机位），要么她动（本节），不能混。
- **写"她变大／approaching"就绝不写机位后退**；写"镜头跟随恒定距离"就绝不写"她变大"。两个位移主体一起写必崩。
- "跟拍／陪她走"这类双位移写法**列为高风险、默认不用**——需要时用 `The camera keeps a constant distance in front of her, matching her pace; she stays the same apparent size while the storefronts slide past behind her.` 并把相对关系写死。**"我=镜头"体系下不必再纠结"视点主人在不在画内"——跟拍的风险只来自位移主体是否唯一，与"我"出不出镜无关。**

### 4.8 微表情/动作渐变时序：拒绝"一秒完成"（2026-12-14 用户实测，硬性）

**现象**：用户实测 H3 把脸红、笑容浮现、眼神躲闪这类变化在约 1 秒内切完——"应该是慌乱表情保持 2–3 秒，然后面部逐渐变红，结果一秒就红透了"。这不是模型做不到，是提示词把"完成态"当成起点喂给了它。本节所有规则适用于**一切非位移的情绪/面色/微表情/小动作变化**（脸红、僵住、笑容浮出、眼神飘开、肩膀缩、手抬起捂脸等）；位移仍走 4.6/4.7。

**三个压缩源（写前逐一排查，命中即改）**

| 压缩源 | 典型错写 | 为什么会被压缩 | 修法 |
|---|---|---|---|
| ① **完成态前置** | `subject_definitions` 写 `the least direct gaze makes her freeze, flush pink to the very tips of her pointed elf ears`；`summary` 写 `cracks into a full flush`；`soundscape` 写 `the flush still burning` | H3 把角色定义/摘要里的状态词当成**角色固有属性**，首帧就渲染出来，detailed_description 里再写渐变也没用 | 角色定义只保留**易感倾向**（`her composure is brittle under a direct look`），具体完成态**只在 detailed_description 的渐变段出现**一次；summary 只写"变化正在开始"，soundscape 不描写颜色 |
| ② **瞬间动词** | `the color floods` / `turns pink` / `snaps` / `cracks into` / `bursts into` / `both hands fly up` / `eyes dart away` | 这些是"切换完成"语义，H3 直接渲成跳变帧 | 全部换成过程动词（见 4.8.2 替换表），只描述正在发生的第一丝与扩散路径 |
| ③ **中间帧缺失** | 只写起点（慌乱）＋终点（红透），没有路径 | H3 没有可走的中间状态，只能一帧插值到位 | 用**空间扩散路径**代替时间数字，逐区推进（见 4.8.1） |

**4.8.1 核心技巧：用空间路径替代时间数字（本节第一铁律）**
H3 对 `over three seconds` / `slowly` 这类抽象时长词不敏感，但对"**先从这里开始、再到那里、最后到那里**"的逐区推进极敏感。把"逐渐变红"写成可见的空间旅程，时间感自然长出来：
`a faint pink begins to gather at the center of her cheeks → spreads outward across the cheekbones → reaches the rims of her pale pink glasses → arrives last at the very tips of her pointed elf ears → settles and holds`
四级路径 ≈ 2–3 秒的渐进感。**每级之间用 `then` / `before` / `last` 显式串接，不要写在同一句里并列罗列**（并列会被渲成"同时全红"）。

**4.8.2 渐变三段式（hold → onset → spread & settle）——缺一段即扣分**
任何一个情绪/微表情变化，detailed_description 内必须依次写足三段，主语是她、镜头保持定机：

| 段 | 占镜比例 | 功能 | 逐字可用模板 |
|---|---|---|---|
| ① **保持段 hold** | 前 35–45% | 先给"尚未变化的慌乱态"，全段静止不动，给可见静态锚 | `For the opening stretch she holds a flustered stillness, lips parted, eyes wide and fixed on the lens, her complexion still at its natural pale tone.` |
| ② **起段 onset** | 中 25–35% | 变化**开始**，只出现第一丝，位置限定在一个小区域 | `Only then does the faintest pink begin to gather at the center of her cheeks, small and tentative.` |
| ③ **扩散＋落定 spread & settle** | 后 30–40% | 从起点逐区向外扩散，到峰值后停住不褪 | `The warmth spreads outward little by little, across the cheekbones, up to the rims of her glasses, and last to the tips of her pointed elf ears, deepening slowly until it settles and holds there.` |

- **保持段必须静态且可看**：眼睛/嘴/肩给可见特征，但全段不动；写 `holds ... still`／`remains at its natural pale tone`，**不在这一段写任何变化**。这是用户要的"慌乱保持 2–3 秒"。
- **起段只给第一丝**：`the faintest`／`barely visible`／`begins to gather`，绝不写 `floods`／`turns pink`。
- **落定要停住**：`settles and holds`／`stays at its peak`／`does not fade`，让峰值留住（莉莉人设要求红晕不立刻退）。

**4.8.3 瞬间动词 → 渐进动词替换表（写提示词时照此改写）**

| 禁（瞬间/完成态，不要写进提示词） | 用（过程态，逐字可写） |
|---|---|
| `the color floods` / `turns pink` / `goes red` / `flushes` / `crimson` | `the faintest pink begins to gather` / `a slow warmth creeps up` / `color deepens little by little` |
| `snaps` / `cracks into` / `bursts into` / `breaks into a smile` | `the smile surfaces slowly` / `a small smile works its way out` / `the corners lift little by little` |
| `her eyes dart away` | `her gaze slips away slowly, then returns in a small hesitant flick` |
| `both hands fly up to cover her face` | `one hand drifts up to cover her own mouth, slowly, and the other follows after` |
| `her shoulders draw in` | `her shoulders fold in gradually` |
| `freezes for half a beat` | `holds perfectly still for a long, suspended beat` |
| `the color climbs to her ears` | `the warmth reaches her ear tips last, after her cheeks and glasses` |

> ⚠️ 此表是**给写提示词的人**看的：按 4.3 总纲，禁词不能写成 `no floods`／`never snaps` 塞进提示词（否定＝反向强调），只需在正文里改用右列写法、左列零出现。

**4.8.4 时长预算与拆镜（硬性）**
- 一个完整渐变（hold＋onset＋spread＋settle）**至少 6 秒**；3–4 秒镜只够渲染一个阶段。
- 莉莉破防原设计"冻结→爆红→乱躲→娇羞"四级压一镜必被压缩。**拆镜优于提速**：① 保持＋起段镜（5–6s，定机，只到"第一丝粉"）；② 扩散＋落定＋娇羞镜（6–8s，定机，红晕逐级爬到耳尖并留住）。两镜之间台词不重复（4.4 台词去重闸门）。
- **台词落在 hold 段或 settle 段**，绝不落在渐变进行中——口型动作会抢走 H3 的渲染预算，渐变被压回一秒。
- 渐变镜必须**定机**（`The camera holds completely steady, centered on her face,`），镜头一动 H3 把变化归因给机位运动，微表情被压缩（与 4.6 定机映射一致）。
- `overall_soundscape` 只写气息/环境音，不描述颜色或情绪变化，避免完成态语义从音频段二次进入。

**D5 扣分**：完成态前置到 `subject_definitions`/`summary`/soundscape 扣 3–5 分；缺 hold/onset/spread 任一段扣 2–3 分；出现瞬间动词扣 2–3 分；完整渐变压进 <6 秒镜扣 2 分；渐变镜有机位运动扣 2 分。

### 4.9 场景可渲染性：H3 读不懂的场景一律降级（2026-12-14 用户实测，硬性）

**现象**：夜店/酒吧题材实测整段素材不可用——H3 读不懂 `night club`，渲成霓虹闪烁的抽象空间；读不懂复杂人群/灯效，背景乱涌甚至冒出第二个她。用户结论"无法理解夜店，改成酒吧"。**场景翻车是整镜不可用级，比机位/表情偏差严重，出稿前必须先过场景关。**

**核心口径**：场景只写 **H3 画得出、单镜头能稳定复现的死物**——哑光墙＋单一暖光源＋一个具体地点名词＋画外人群声。任何"氛围先于几何"的场景词（夜店/舞池/livehouse/霓虹街）降级为等价的可画死物场景。

**H3 场景词表（写脚本/审计首选）**

| 可渲染（正向写，直接用） | 不可渲染（换说法） |
|---|---|
| `bar` — 昏暗暖光＋门框＋暖色溢出 | `night club`／`club`／`livehouse`／`舞池` → 换 `bar`＋门框＋`warm amber light spilling through the doorway` |
| `a small round table`／`cloth banquette`／`matte wall`／`doorway` | `crowded dance floor`／`neon signage`／`strobe lights`／`LED screen` → 删，改 `indistinct conversation beyond frame`／`soft clink of cups` |
| `soft diffused daylight`（窗光，不写玻璃本身） | 玻璃幕墙／水面倒影／镜面／金属高反射 → 改哑光材质（4.3） |
| `warm amber light`／`warm 2700K fill`（单一暖源） | 彩色射灯／频闪／多色切换／逆光剪影 → 删，单一暖色温 |

**场景四锚（每镜 detailed_description 必写齐，缺一扣分）**
1. **地点名词**：具体可画（`a bar just past the door`／`a quiet street`／`a small café`），禁抽象氛围词当场景（`a lively nightspot`）。
2. **哑光材质**：`matte walls and a cloth banquette only`——一次性把镜面/玻璃/高反射挡在画外（与 4.3 一致）。
3. **单一光源**：一镜一个色温（`warm amber`／`warm 2700K fill`），不写频闪/多色/霓虹招牌；光源交代靠溢出（`warm light spilling through the doorway`）不靠可见灯具。
4. **画外人群**：其他客人只作声音（`indistinct conversation beyond frame`／`an occasional soft clink of cups`），画内不进第二人形（与 4.4 单实例一致）。

**场景—动作耦合（两条硬约束）**
- **家具静止**：椅子/凳子/杯子零位移，不写后移、拉开、拖动、滑动（H3 会脑补第二人操作家具→冒出新手/比例失调，S14 闸门通用）。"被等待"靠静态死物（折好的餐巾、桌面留白），不靠家具动作。
- **背景钉死**：场景描述与位移层联动——她纵深位移时机位锁死＋背景钉死（4.7）；纯横向平移时背景 `distance unchanged`（4.4 形态 B）；**禁把场景写成"跟着她动"**（会生成倒退感/双女主）。

**跨镜场景一致**：同一场戏的墙材质/家具/光色/门框位置跨镜复用同一组锚句；分镜总表每镜写清场景，禁无交代的"街边↔室内""白天↔夜晚""吧台↔卡座"跳变。

**D5 扣分**：场景词在不可渲染表（`night club` 等）扣 3–5 分（整镜不可用级）；缺场景四锚任一项扣 1–2 分；画内出现镜面/霓虹/可读招牌/第二人形扣 2–4 分；家具写位移或背景跟着动扣 2–4 分；跨镜场景无交代跳变扣 2 分。

**4.9.1 场景词对 ≠ 场景身份像（2026-12-14 用户纠正，硬性）**
用户实测：脚本写 `bar` 没问题、输出也没跑偏，但 H3 只给"晚上的一家普通店／霓虹室内灯光的店"——**场景身份立不住**。`night club` 渲成普通店、`bar` 渲成霓虹灯店，根因可能是模型没训练该场景（能力极限），也可能是脚本没给具体硬锚点（可修）。两者必须分开判，禁把"场景不像"一律甩给脚本：

| | **A 模型能力极限**（场景身份渲不出） | **B 脚本描述不足**（可修） |
|---|---|---|
| 信号 | 换 3 轮说法仍只出通用夜场符号（霓虹＋空墙＋暖光）；场景词低频/复合（night club／livehouse／居酒屋）；硬锚点渲不出 | 脚本只写抽象氛围（`a dim place`／`nightlife vibe`）或只写 matte wall／banquette，**单一镜里零硬锚点** |
| 判别实验 | 写 `a wooden bar counter with bottle shelves and high stools` 单跑一镜——渲不出吧台＝A；渲得出但原脚本没写＝B | 同左 |
| 处理 | 场景身份交给**画外声音＋她的行为＋台词**交代（杯盏声／人声嗡鸣＋推门倚吧台＋"姐姐带你见见世面"），画面只求不违和；或换可渲染场景。**记入评审卡能力极限栏，不扣脚本分** | 场景名词保留，单一镜补 ≥2 个可画硬锚点＋画外场所音，扣脚本分重写 |

**场景身份两判法**：① 抽帧盲测——遮掉台词只看画面，观众能否报出场所名（认成"一家店/室内"＝身份不成立）；② 硬锚点计数——吧台／酒架／高脚凳／杯盏／门框／卡座，单镜 ≥2 个可辨才算身份立住。H3 对酒吧/夜店只会给"夜晚＋霓虹＋室内"通用符号，给不出锁定场所的硬锚点，**这是已知能力边界，不是脚本错误**。

**出稿自检接入**：见 §9 场景审计项；跑片后抽帧审计模板（`output/审计记录/_模板_抽帧审计.md` §②）按两层查——I 身份判定（不成立）→ II 根因二分（A 记能力极限不扣分／B 改脚本扣分）→ III 合规 6 项。

### 4.10 身材比例闸门：参考图体型必须逐字写实（2026-12-15 第 12 轮复核，硬性）

**目标体型（用户 2026-12-15 明确重申）：九头身、正常超模体型。不要 Q 版、不要幼态。** 莉莉女仆装参考图 `wuwa_style_00077_.png` 的**脸/头（不含发量）约占身高 1/9**，躯干修长、腿长、肩窄、整体高挑成熟；头发蓬松会让头部视觉显大，但**面部本身很小**，这是分辨"九头身"与"Q 版幼态"的关键。身材锚句必须把九头身**逐字写实**进 `<Subject 1>`，不能靠参考图暗示（H3 视频里文字锚点会压过图像引导）。

**第 12–13 轮实测教训（硬性写入）**：`v2final` 写了 `nine-heads-tall`／`one ninth`／`never childlike` 却仍渲成 Q 版幼态；`v3final` 加 `no oversized head, no childlike baby face, no chibi proportions` 仍不理想——**否定词是无效甚至反噬写法**（见 §4.11）。第 13 轮 2 秒探针三组对照证明：① **单次**正向锚句（A_nineheads：写死 `one ninth`＋`fashion-model`）出图最成熟修长；② 强超模先验不写数字（B_runway）接近 A、略次之；③ **锚句重复两遍（C_double）反而最幼态**——重复即稀释，禁止。故现行写法：角色定义写一次九头身正向锚句，`[Shot N]` detailed_description 内写**一次**同向锚句，全片逐字一致；**不写 `never childlike`／`no chibi` 等否定词，改用正向成熟词**。

**当日已废的两个错误极端（禁止再犯）**：
- ❌ **极端沙漏词**：`Hourglass figure`／`exceptionally large/heavy/full breasts`／`wide rounded hips`／`extremely full shapely thighs` → Shot46 渲成胸胯夸张（用户判"身材比例错误"）。
- ❌ **弱化＋1/7**：`well-proportioned`／`modest`／`balanced`／`head about one seventh of the standing height` → 1/7 是矮化 → 渲成**偏幼态**。**此路已废，禁用 1/7 与 balanced/modest 弱化口径。**

**硬性写法（`<Subject 1>` 身材段，全片逐字一致）**：
- 九头身超模正向锚句（第 13 轮探针 A 组优选，**零否定**）：`A tall slender nine-heads-tall fashion-model figure, a small head about one ninth of her standing height, long elegant legs, a long refined torso, narrow waist, flat abdomen, slim hips, modest womanly bust and natural feminine curves, mature womanly proportions, the same body proportions as the reference image`（末句仅在有四视图时写；**已删 `never childlike`**，成熟靠 `mature womanly proportions`＋`refined` 正向表达）。
- **关键三要素**：① 头小 `small head about one ninth`（九头身，非 1/7）；② 修长 `long elegant legs`＋`long refined torso`＋`slender`＋`tall`；③ 成熟 `mature womanly proportions`（正向）。胸胯只写 `modest womanly bust`／`slim hips`，不写夸张。
- **逐镜正文单次身份锚句（2026-12-15 用户定稿；2026-12-16 第 16–17 轮更新为极简口径＋服装逐项写实）**：**每一镜**的 `[Shot N]` detailed_description **正文开头必须带一句"基本身份锚句"**，把**身份＋体型＋着装**用一个句子一次锚定。**体型句保持极简正向**（用户 2026-12-16 定稿："简化成 23 岁身材丰满，超模身高的女仆，穿着白色女仆装"）：`Lili, a 23-year-old full-figured adult maid of supermodel height`——第 15–16 轮实测：**删掉 `nine-heads-tall`／`one ninth`／`never childlike` 那套长锚句后 Q 版幼态彻底消失**，极简正向身份句反而渲出成熟高挑体型；长锚句＋数字词＋否定词是幼态诱因（旧 v4final 口径作废）。
- **服装必须按四视图逐项写实（2026-12-16 第 17 轮用户反馈"多个镜头服装和人设四视图不符"，硬性）**：只写 `white maid outfit` 太弱，H3 会自由发挥成低胸爆乳款／包裹长裙款／露脐变体，与参考图不符。必须把四视图 `wuwa_style_00077_.png` 的款式**逐件正向写死**：`an off-shoulder white lace-trimmed puff-sleeve top with a black ribbon bow at the bust, a short white ruffled apron with garter straps, black lace-topped thigh-high stockings, a black choker with a small gold bell pendant and a white lace ruffled maid headband`。三处同款同句：`<Subject 1>`、`[Shot N]` 正文身份锚句、`retention_analysis` 的 `<Subject 1>` 行。全片逐字一致；换装只改这一句服装段。
- 服装逐镜审计必查：露肩泡泡袖＋黑蕾丝边＋胸前黑蝴蝶结／白色短围裙＋吊带／黑色蕾丝口过膝袜／黑颈圈金铃铛／白色蕾丝女仆头饰——缺件或渲成低胸爆乳、包裹长裙、白袜款即判服装不符❌、按上述服装句改词重跑。
- **禁用**：`one seventh`／`balanced torso`／`petite`／`childlike` 正面化／把超模腿长误当"失衡"去弱化／一切 `no XXX`／`never XXX` 否定（§4.11）；也禁极端沙漏夸张词。
- 比例是**逐镜审计必查项**：抽帧看 ① 头身比（面部≈1/9，Q 版大头＝❌）② 修长度（短躯干＋粗腿＝❌）③ 幼态（圆脸娃娃感／大头小身＝❌）④ 胸胯夸张度。任一 ❌ 判该镜不通过、按正向锚句改词重跑。
- 身材锚句全片各镜必须**逐字一致**（角色一致性），换装/换场只改服装与场景层，身材段不动。
- **属脚本可修项，不是能力极限**——体型是角色一致性核心，渲成 Q 版幼态即判不通过、改词重跑。

### 4.11 提示词零否定写法闸门（2026-12-15 用户裁定，硬性；优先级高于既往所有 `no XXX` 写法）

**铁律：H3 提示词不接受否定写法。全篇六段（含 subject_definitions／summary／detailed_description／soundscape／music）禁 `no`／`never`／`not`／`without`／`avoid` 等否定词。**

**根因**：否定词会把被否定的概念引进画面——写 `no plaques` 反而渲出牌匾、写 `chest-and-up`＋`never a close-up of the chest` 反而招来胸口特写、写 `no chibi proportions` 仍渲幼态。H3 对 "不要 X" 的语义编码弱，X 本身作为显著名词被激活。用户明确裁定：**改写成正向描述，不写"不要什么"，只写"要什么"。**

**正向替代对照表（写提示词时逐条自查）**：

| 旧否定写法（禁） | 正向替代（用） |
|---|---|
| `no passerby, no customer, no human figure` | `she is the only person in the frame`／`the frame holds only her and the plain wall` |
| `no signs, no lettering, no readable text` | `plain unmarked surfaces`／`blank matte wall panels` |
| `no hand or arm enters the frame` | `the frame contains only her and the [scene] — a clean static composition` |
| `no dolly, no truck, no push-in, no retreat` | `the camera holds one fixed position at a steady level`／`the camera moves only sideways at a constant distance` |
| `never looks into the camera` | `her eyes stay on [specific target]`（4.3 视线落点正向句，既有规则） |
| `no oversized head, no chibi proportions` | `a small head about one ninth of her height, mature womanly proportions`（4.10 A 组锚） |
| `never childlike` | `mature womanly proportions, refined elegant features` |
| `no music` | `complete musical silence`／`purely natural ambience carries the track` |
| `no forward or backward step` | `she stays at one spot on the pavement` |

**例外（唯一）**：4.3 既有"视线落点正向句"规则本就是正向；4.5「我=镜头」的零 I/my 是**提示词层不提**，不是写否定句，兼容。角色档案 `negative prompt` 段是 ComfyUI 图像节点的独立字段，不属于 H3 六段式提示词，不受此闸门约束。

**出稿自检**：提交前用 `h3_body_probe.py` 的 `find_negatives()` 或等价扫描过一遍六段正文，命中 `no/never/not/without/avoid` 即改写成正向，**零命中才能提交**。审计模板 §③ 归因里若发现否定词触发翻车，归【脚本层】，按上表改写重跑。

**验证来源**：2026-12-15 第 13 轮 2 秒探针（`output/审计记录/体型探针/第13轮_纯正向体型探针测试.md`）——三组纯正向提示词零否定词，画面干净，A 组九头身达标。

## 五、H3 输出规范（六段式 ＋ 宁宁五拍）

### 5.1 输出结构（逐镜独立交付，对齐熙云）
1. **开头代码块外**：1–3 行路由说明（本 skill 已命中）＋本集**变量层五项**（场景主题/痛点/情绪钩子/参与模式/载体组合）＋引擎核（情绪钩子＝认知重估命题一句话）＋**全片分镜总表**（镜号／拍／时长／戏核一句）。
2. **逐镜独立代码块**：每个镜头一个独立 ` ```txt ` 代码块，六段完整、正文英文、台词中文原样保留；**单镜预算 3–10 秒、1 个情绪落点、1 个主动作、静止或单一运镜轨迹**。每镜代码块外写送图清单＋`(S1)` 音频槽＋`戏核`／`设计` 两行导演注释。
3. **全部镜头出完后**，文末附一次【评审卡】（见第六节），不是每镜一张。

### 5.2 六段写法要点
**subject_definitions**
- `<Picture 1>` 若用户提供宁宁形象图：角色设计图/立绘**只在 `<Subject 1>` 内引用**，绝不单独建行与 retention 行（防首帧大脸鬼影）——除非它真是某镜的首帧锚点。
- `<Subject 1>`：按第 1.4 节新形象锚点写全——暖栗棕长卷发＋樱花粉发梢渐变＋脸侧碎发、蓝紫大眼、温柔心形脸、纤细体型、**右侧刘海双条细长银发卡**、白短袖水手服（海军领＋双道浅蓝滚边）＋浅蓝领巾蝴蝶结＋浅蓝百褶裙＋白色及膝袜＋象牙白平底鞋；**无戒指**；写明 23 岁普通上班族气质、学院风只是穿搭非学生身份。角色自身左右 `anatomical left/right`（发卡在她的右侧刘海）。
- 画风 `<Subject N>`：**用 2.5D 插件原文**（见 5.3），不要鸣潮 3D SDF 插件。
- **"我"即镜头、脚本层零"我"（v1.3 硬性）**：`subject_definitions` 里**绝不定义视角者**——不写 `a young adult male`／`masculine hand`／`male forearm`／`the first-person viewpoint holder`／`the viewer` 等任何视点主人实体。主体只有宁宁 `<Subject 1>`＋画风 `<Subject 2>`，无第三主体。"我"只以镜头运动存在，剧本里的反应按 4.6 映射表转译。
- `<Audio 1>` 仅当用户提供配音参考且角色说话时定义，绑定 `<Subject 1> (S1)`。
- **单镜她不出画时（牵引拍）**：本镜**不建角色 `<Subject>`**，只写画风 `<Subject 1>`；不写 `<Subject 1> (S1) says` 台词行、不写 "her voice off-frame" 等任何人物指代，台词整体顺延到发现拍。角色定义在发现拍才出现，避免 H3 按名字把人渲染出来。

**summary**
- 前缀 `[reference generation]`（有音频参考加 `+ audio reference`）。写**本镜时长（3–10s）**、竖屏/横屏、POV 第一人称、本镜所属拍与情绪落点、场景主题、参与模式。只用已定义标签。全片总时长与五拍链写在开头代码块外的分镜总表，不写进单镜的 summary。

**retention_analysis**
- 官方枚举：`fully_preserved / partially_preserved / attribute_transfer / weak_reference`（音频用 `reference / fully_copy / partially_copy / weak_reference`）。本段严禁 `(S1)` 等说话人 ID。
- **只保留宁宁 `<Subject 1>` 与画风 `<Subject 2>` 两行；"我"即镜头，不写任何视角者 retention 行（v1.3）。**

**detailed_description**
- 段首先写 1–2 句 2.5D 画风与 2700K 暖光定调，再写 `[Shot 1]`——**每镜代码块内只有一个 `[Shot 1]`**，因为是逐镜独立交付。
- 单镜内部用自然播放顺序叙事，**不写硬秒数分段**（时间戳仅用于多镜切点，逐镜交付下不使用）。切镜靠分镜总表编号，不靠 `At MM:SS.mmm`。
- **五拍通过分镜总表映射到镜头**：牵引（纯镜头所见＋视线落点＋环境音，脚本层零"我"）→ 发现（双向发现＋反应句＋2–3s 软化＋物理转折锚点）→ 接住（她进入应对＋首次焦点切换）→ 抬升（焦点落她频率增加＋2–3 签名细节＋≤2 句点睛台词；"我"的被抬高转译为镜头缓推近）→ 专属（焦点锁定＋签名/修复锚点＋定格／目送缓拉远）。每拍的"我"反应按 4.6 映射表写成镜头运动。一拍可拆 1–2 镜，每镜独立成块。
- **微表情/动作渐变走 4.8（2026-12-14 硬性）**：凡脸红/僵住/笑容浮出/眼神躲闪/手抬起等情绪变化，detailed_description 内按 hold→onset→spread&settle 三段写足、用空间扩散路径替代时间数字、完成态只在本段出现一次；角色定义/summary/soundscape 只写易感倾向或变化起点，禁提前写出完成态。
- 台词格式：`<Subject 1> (S1) says, <d>[Chinese] 台词原文</d>`（熙云 V4 写法，同行写、仅保留基础标点）；画外音仅两人以上场景用。
- **画面内文字一律不交给 H3 生成**（4.3）：不写屏幕消息、角标、招牌、菜单字、便签字迹、水印。信息改由动作＋环境音＋summary 交代＋中文台词承载；`<d>[...]</d>` 台词属声音层，不受此限。
- 对话与单点动作同步音效只留在 detailed_description。

**overall_soundscape**
- 写贯穿全片的环境底噪与持续物理声（环境音先进画面后进）；对话与单点音效不在此写。

**non_diegetic_music**
- 宁宁项目默认**无背景音乐**：`Complete musical silence throughout; purely natural diegetic room acoustics, subtle Foley, and clean character dialogue carry the entire audio track.` 用户明确要 BGM 才写乐器/速度/节奏。

### 5.3 2.5D 画风插件原文（放入最后一个 `<Subject N>`）
```
<Subject N> is a 2.5D semi-three-dimensional anime rendering style — clean cel-shaded color blocks and hand-drawn line quality combined with soft volumetric shading, gentle subsurface scattering on the cheeks and ear rims, layered hair highlights, and controlled specular on the eyes; clearly not photorealistic 3D and not flat 2D. Neutral soft key light with a warm 2700K fill, clean separation of light and shadow, no heavy bloom, no overexposure, no heavy fog. A gentle, slightly sleepy, quietly observing demeanor with warmth and underlying clarity.
```

## 六、评审体系（宁宁适配 D1–D6）

沿用 router 的六维 100 分框架，但维度内涵按宁宁体系调整：**D1 路由15 / D2 格式20 / D3 标签15 / D4 一致20 / D5 镜头15 / D6 音频15**。宁宁专属扣分点嵌入各维度：

| 维度 | 宁宁专属检查 |
|---|---|
| D1 路由15 | 走本 skill 而非 10 秒文戏/4–10 秒短片；变量层五项填全；情绪钩子未与近两集重复 |
| D2 格式20 | 逐镜独立代码块、一镜一块；每块六段齐全顺序正确、单镜 3–10s、块内只有一个 `[Shot 1]`；开头有分镜总表 |
| D3 标签15 | Picture 作用域（设计图不单独建行）；retention 官方枚举；S 绑定一致 |
| D4 一致20 | **新形象锚点齐全（栗棕粉梢长卷发/蓝紫眼/右侧双条银发卡/白水手服＋浅蓝百褶裙＋白及膝袜/无戒指）**；固定小动作与道具；记忆锚点回响；旧全粉发/低马尾/雾蓝眼/米色针织/银戒零出现；奇幻元素已排除；2.5D 非纯 3D；**脚本层零"我"——无视角者 `<Subject>`、无任何"我"的身体/位置描述、提示词里无 `I`/`my`/`the viewer`（4.5），出现即扣分** |
| D5 镜头15 | **视线落点正向句（4.3，2026-12-12 实测）：她"不看镜头"必须用 `her eyes stay on ...` 视线落点正向句，禁 `never looks into the camera`／`never turns toward the lens` 否定句，出现否定式即扣 2–4 分——否定暗示把"看镜头"带进画面（用户实测练球镜生成正脸对镜微笑）**；**取景距离全镜一致（4.4，2026-12-12 实测）：同镜不得既写"她在球网对面/远景"（across the net / on the far half）又写"看清服装细节"（read clearly at medium distance），冲突即 H3 折中成"前景特写＋背景第二个她"＝双女主，出现即扣 3–5 分；横移/推拉镜统一写 `held at a steady medium distance showing her from head to feet`**；**连续镜台词去重（4.4）：相邻两镜禁用同一句台词／同一开头，出现即扣 2–3 分——H3 会把上一镜台词状态带到本镜说两遍**；**连续镜零出场位移（4.4 双女主闸门）：后一镜她应"已在某处"时必须首帧站定、距/大小全程不变，禁 `steps into view`／`advances into the glow`／`walks in`／`steps close`（含 summary/soundscape），出现即扣 3–5 分——H3 会把上一镜行走状态与本镜出场叠加成两个她**；**牵引拍先判形态（4.4）**：形态 A（她未入画）必须零角色指代——无 `Lili is not in frame`／`voice from beside the frame`／`no figure of her` 等点名或画外方位句、无 `(S1)` 画外音、无角色 `<Subject>`（只留画风），出现即扣 3–5 分；形态 B（用户要一起走／并肩／边走边发现）则她本就在画中，按 A 扣分属误判——改查四要素（2026-12-11 晚二次实测版）：纯横向平移 `lateral truck` 无前后推拉＋背景横向掠过且 `distance staying unchanged`／`no enlargement or shrinking`＋她 `clean side profile` 走路时不看镜头＋只转头无纵深位移，缺一扣 3–5 分（H3 会把"纵深同行"脑补成她面对镜头走＋镜头后退，背景放大＝倒退感）；牵引纯镜头所见无第三人称自描写；得知反应是反应句非诊断句；首次回头在接住拍（焦点切换非转身）；结尾不拍行为结果；**两层分离先判对（4.6/4.7 v1.4）：剧情是"我"的情绪→推/拉/摇/点，是"她"的位移→锁机让她动；把"她朝我走来"写成 push-in、或把"我想靠近"写成锁机，均为语义反转，扣分**；**"我"的反应按 4.6 映射（想靠近=推/远离=拉/否认=左右晃/同意=上下点），镜头运动单一、克制、缓停、主语为 the camera**；**剧情指定串接机位（4.6 例外）：剧情明确要求一镜内先后两段机位（环绕→下降仰视等）时，不按"复合运动"扣分，改查四要素（显式 After 分隔／各段缓停／位移主体唯一＋same size／主语 camera 且"坐下"写成机位下降而非 seated），缺一扣 3–5 分**；**她自己纵深位移（4.7）必查：机位锁死＋背景钉死＋只给她位移＋朝向不翻四要素齐全，位移主体唯一、无"她变大＋机位后退"混写、无"push-in＋背景钉死"自相矛盾，背景跟着动/人物倒退即扣分**；**无镜面/高反射面、无画面内可读文字（4.3）、无第二个宁宁或背景人形（4.4）、脚本层零"我"无身体入画（4.5），有则扣分**；**微表情/动作渐变（4.8，2026-12-14 实测）：凡脸红/僵住/笑容浮出/眼神躲闪/手抬起等情绪变化，完成态前置到 subject_definitions／summary／soundscape 扣 3–5 分；缺 hold→onset→spread&settle 任一段扣 2–3 分；出现 floods／turns pink／snaps／bursts into／fly up／dart away 等瞬间动词扣 2–3 分；完整渐变压进 <6 秒镜扣 2 分；渐变镜有机位运动扣 2 分；用空间扩散路径（颧骨→镜框→耳尖）逐区推进且落定停住为满分写法**；**场景可渲染性（4.9，2026-12-14 用户实测）：场景词落在不可渲染表（`night club`／`club`／`livehouse`／`舞池`）扣 3–5 分（整镜不可用级，换 `bar`＋门框＋暖色溢出）；缺场景四锚（地点名词/哑光材质/单一暖光源/画外人群）任一项扣 1–2 分；画内出现镜面/霓虹/可读招牌/第二人形扣 2–4 分；家具写位移或背景跟着动扣 2–4 分；跨镜场景无交代跳变扣 2 分；**身份归因二分（4.9.1）：场景身份"不像酒吧/夜店"若判 A（H3 只出霓虹空壳、换 3 轮说法仍渲不出硬锚点）＝模型能力极限，记入评审卡能力极限栏、不扣脚本分，走画外声音＋她的行为＋台词交代场所；判 B（脚本零硬锚点、只写抽象氛围）才扣脚本分并补 ≥2 个可画硬锚点；禁把"场景不像"一律甩给脚本**；六项场景审计见抽帧模板 §②**；**身材比例不符九头身目标（4.10，2026-12-15 第 12 轮复核）：`<Subject 1>` 缺 `nine-heads-tall`／`small head about one ninth`／`long elegant legs`／`long refined torso`／`mature womanly proportions, never childlike` 任一关键锚，或写 1/7 弱化、极端沙漏词，扣 3–5 分；`[Shot N]` detailed_description 未二次锚定九头身、渲成 Q 版幼态（大头/圆眼/软脸/短躯干）扣 3–5 分（第 12 轮实测：只写角色定义不够）；全片各镜身材锚句不一致扣 2 分。属脚本可修项** |
| D6 音频15 | 纯正向无禁词；禁用句式未出现（"你怎么了""我理解你""你在我这儿不用"等）；无 BGM 违规；环境音先行 |

评审卡格式与 router 一致：总分＋档位＋六维明细＋主要扣分＋能力极限＋可优化幅度（量化到维度）。**信息不全（如无宁宁形象图、无配音参考）时 D4/D6 必扣并写进能力极限，不虚高。**

## 七、翻车避坑（9 条被推翻规则，别再用）

| # | 旧规则（禁） | 现行规则 |
|---|---|---|
| 1 | 得知反应"必须无台词" | 区分反应句（可说）/诊断句（禁） |
| 2 | 牵引"她先靠近建立被注视"、第三人称写"我蜷着"、把"我"当有身体的人来写 | 纯镜头所见＋视线落点＋环境音，脚本层零"我"，"我"=镜头、反应转译成机位，她在余光 |
| 3 | 第二拍"看见"＝单向识别情绪 | "发现"＝双向＋合理第一反应＋快速软化 |
| 4 | "看到邋遢＝同理"（纠正） | 同理≠纠正；帮助须征询式 |
| 5 | 矛盾轴"解决 vs 逃避" | "站你对面 vs 站你旁边"，只做情绪充能 |
| 6 | 变量层"台词三句" | "情绪载体组合"（共同参与>身体动作>环境氛围>台词） |
| 7 | "签名动作每集必现"是唯一锚点 | 签名锚点（每集可现）＋修复锚点（高风险场景触发）两类分工 |
| 8 | 年龄 24 岁 | **23 岁本科毕业一年** |
| 9 | 身份"灵活多变适合各题材" | 固定内核＋可变外壳分层 |

**其他高频翻车**：**相邻两镜用同一句台词／同一开头 → H3 把上一镜台词带到本镜说两遍（2026-12-11 晚实测），一句话只在一镜说完整、下镜接新信息（4.4）**；**相邻镜都让她位移 → H3 叠加出两个她（一个还在走、一个从门里出来；2026-12-11 晚实测），后一镜须首帧站定零出场位移，禁 steps into view／advances into the glow／walks in（4.4）**；**牵引拍点名"她不在画"或写"她的画外音来自镜头旁"→ H3 把她实体化，镜头一前进她就倒退到门边（4.4/4.7，2026-12-11 实测）**；**形态 B 用纵深同行 `walks forward alongside` → H3 生成"她面对镜头走＋背景参照物放大＝倒退感"（2026-12-11 晚二次实测）；必须改纯横向平移 lateral truck＋背景 `distance unchanged`／`no enlargement`＋她 `clean side profile` 走路时不看镜头（4.4）**；纯 3D 画风误用；把宁宁写成妈系/长辈或奇幻学院生；便签写成"体谅你没钱"；结尾拍用户真的改变了行为；抬升拍连用同一句式；画面出现"我"的脸/镜子/倒影；**背景写"一个身影/她在中景"导致 H3 生成两个宁宁（4.4）**；**同镜既写"她在球网对面/远景"又写"read clearly at medium distance 看清服装"→ H3 折中成前景特写＋背景第二个她（4.4 取景距离全镜一致，2026-12-12 实测）**；**写 `never looks into the camera`／`never turns toward the lens` 想让她不看镜头 → 反而生成正脸对镜微笑，改用视线落点正向句 `her eyes stay on ...`（4.3，2026-12-12 实测）**；**脚本里出现"我"的身体/视角者实体（手/袖口/前臂/first-person viewer）导致断肢、身份混淆、多女主（4.5，v1.3 起"我=镜头"）**；**把"我"的走近/摇头/点头写成人物动作而非镜头推/摇/点，H3 去构建不存在的视点主人（4.6）**；**把"她朝我走来"翻成"缓慢 push-in＋背景钉死"——push-in 是"我走向她"、与背景钉死互斥，语义反转成我追她而非她来找我（4.6/4.7 v1.4）**；**"她朝镜头走来"没锁机位与背景，导致街景跟着前移、人物倒退着走（4.7）**；**同一镜既写"她变大"又写"机位后退跟拍"，两个位移主体打架致背景乱涌（4.7）**；**镜头晃动写成 shaky cam/whip pan 大幅词致五官漂移画面糊（4.6）**；**微表情一秒完成（2026-12-14 用户实测）：`the color floods`／`turns pink`／`cracks into a full flush`＋`freezes for half a beat`＝约 1 秒跳变，没有用户要的"慌乱保持 2–3 秒再逐渐变红"——三源：完成态前置到角色定义/摘要（首帧就渲）、瞬间动词、中间帧缺失；改为完成态只在 detailed_description 出现一次＋hold→onset→spread&settle 三段式＋空间扩散路径（颧骨→镜框→耳尖）逐区推进＋定机＋≥6 秒或拆镜（4.8）**；**场景读不懂（2026-12-14 用户实测）：`night club`／`club`／`livehouse`／`舞池`／霓虹频闪／复杂人群 → H3 渲成霓虹闪烁的抽象空间、背景乱涌、冒出第二个她，整段不可用；换 `bar`＋门框＋暖色溢出＋哑光墙＋画外人声杯盏，场景四锚写齐（4.9）；家具位移/背景跟着动同样致场景崩**；**把"场景不像"一律判脚本错（2026-12-14 纠正）：脚本写 `bar` 也没跑偏，但 H3 只渲出霓虹空壳/普通店，场景身份立不住——先做 A/B 二分（4.9.1 / 抽帧模板 §② II），判 A 记能力极限不扣分、走画外声音＋行为＋台词交代，判 B 才补硬锚点扣脚本分**；**身材比例渲成 Q 版幼态（2026-12-15 第 12 轮实测，用户重申目标＝九头身正常超模）：镜1 v2final 角色定义已写 `nine-heads-tall`／`one ninth`／`never childlike`，一采仍渲出大头、圆眼、软脸、短 compact 躯干——仅靠角色定义压不过 H3 动漫幼态先验；上一轮误判"九头身达标"属认知错误（把腿细当九头身证据），已作废。正解＝角色定义九头身锚句＋`[Shot N]` detailed_description 内二次锚定 `a tall slender nine-heads-tall figure, small face about one ninth of her height, no oversized head, no childlike baby face, no chibi proportions`，全片逐字一致，逐镜审计查面部头身比(≈1/9)/修长度/幼态/胸胯（4.10）；另两极端仍禁：极端沙漏词（Shot46 胸胯夸张）、弱化＋1/7（矮化幼态）**；BGM 混入。

## 八、合规提醒
- "非真人"提示：按平台要求做，但**在后期叠加，不写进 H3 提示词的画面**（H3 渲染中文小字易乱码，见 4.3）；连续在线 2 小时弹窗同理走平台侧。
- 不做擦边路线——目标群体核心需求是被理解，不是刺激。

## 九、出稿前自检清单
- [ ] 走对体系：POV 40–60s 五拍，非 10 秒文戏、非 4–10 秒短片。
- [ ] 变量层五项填全；情绪钩子未与近两集重复；抬升拍句式族已查登记栏。
- [ ] 2.5D 画风插件原文入位，无鸣潮纯 3D SDF 词，奇幻元素已排除。
- [ ] **新形象锚点齐全**（栗棕粉梢长卷发/蓝紫眼/右侧双条银发卡/白水手服＋浅蓝百褶裙＋白及膝袜/无戒指）；旧全粉发/低马尾/雾蓝眼/米色针织/银戒零出现；固定小动作与道具到位；有记忆锚点回响。
- [ ] 牵引纯第一人称；得知反应为反应句；首次回头在接住拍；结尾不拍行为结果。
- [ ] **"我"=镜头、脚本层零"我"**（4.5）：subject_definitions 无视角者定义、retention 无视角者行、detailed_description 无 `I`/`my`/`the viewer`、无任何"我"的身体（手/袖口/前臂/指尖）；剧情靠镜头运动＋视线落点转移＋她的动作推动；接触镜只写她那一侧。
- [ ] 诊断句/禁用句式零出现；情绪载体以动作/氛围为主，台词 ≤2 句点睛。
- [ ] 六段齐全、标签一致、retention 枚举合法、单镜 ≤10s、无 BGM 违规。
- [ ] **镜面与画面文字零出现**（4.3）：无玻璃/倒影/高反射面，无屏幕消息/角标/招牌/便签字迹/水印；信息走动作＋环境音＋台词；"非真人"标注后期叠加。
- [ ] **连续镜台词去重**（4.4）：逐镜列出每个 `<d>...</d>` 开头，相邻镜不得同句／同开头（含近义变体），一句话只在一镜说完整，下镜接新信息。
- [ ] **连续镜零出场位移**（4.4，后一镜她应"已在某处"时必查）：首帧即站定、距离与大小全程不变；禁 `steps into view`／`advances into`／`walks in`／`steps close`（summary/soundscape 同步删）；正向句 `no one walking, no one arriving, no one coming out`；防双女主。
- [ ] **视线落点正向句**（4.3，2026-12-12 实测）：凡"她不看镜头"的镜头，逐镜确认写的是 `her eyes stay on ...` 正向句，全文无 `never looks into the camera`／`never turns toward the lens`／`does not look at the camera`；有 `constant smile` 的镜必须同时给注意力落点。
- [ ] **静态不看镜头拍用侧脸锚**（4.3，2026-12-12 第9轮实测）：牵引/发现等**静态停住**的拍，先判有无持续动作——无动作则必须侧脸 `turned clearly to [side] into a near-profile view`＋落点移到横向侧向道具（非怀里）＋朝向句**放段首**＋`from the opening frame ... hold to the last` 贯穿锚＋察觉只靠指尖/浅笑（禁 presence/head inclines）；有持续动作（如走下台阶）落点句够用。正反例见第9轮审计。**快动作叠加时（第10轮）：急停 skid-stop 若朝镜头方向会压过侧脸锚渲成正脸——把急停位移改成"沿侧脸方向的横向急停" `moving only along that same sideward direction, she checks her steps into a skid-stop`，侧脸锚加 `and through every frame`，可保住侧脸。**
- [ ] **递物后紧接镜零"我的手"**（4.5，2026-12-12 第10轮实测）：上一镜递花/递物后，下一镜（破防/专属）全文无 `having offered`、`held between them`、`toward her lips`、`extends toward` 等"我接物"暗示；道具改写成 `held in her own arms against her own chest the entire time`，画内只有她与环境；**禁** `nothing enters the frame from outside` 否定句。有画外"我的手"握物即不通过。
- [ ] **破防娇羞有物理动作锚**（4.5，2026-12-12 第10轮实测）：仅写 `freezes`／`color rises`／`eyes dart away` 抽象情绪会被甜笑盖过渲不出破防——必须有具体物理动作 `one of her own hands rises to cover her own mouth`＋`smile slips out between her own fingers`（手掩嘴笑）或 `peeks over the top of her own bouquet`；道具由她另一只手臂抱持，避免抢手断肢。
- [ ] **取景距离全镜一致**（4.4，2026-12-12 实测）：逐镜确认只用一个取景距离——不得同镜既出现 `across the net`／`on the far half`／`in the distance` 又出现 `read clearly ... at medium distance`；横移/推拉镜写 `held at a steady medium distance showing her from head to feet`，summary＋detailed_description＋retention 距离一致。
- [ ] **首帧取景（降级为可接受）**（4.4，2026-12-12 第6轮定稿／用户裁定乙）：**首帧半身/特写不再是否决项、不为此重跑**——只要 ① 视线正确（不看镜头的镜 `her eyes stay on ...`、无直视）② 单角色唯一 ③ 服装锚点齐全 ④ 中段全身中景稳定，四项全过即判通过；正向句仍必写（修视线用）：summary 无 `opening beat (牵引)` 伪标签、**全文无 `no opening close-up` / `no face close-up` 否定句**（会把特写概念招进来并诱发直视），用 `already [doing X], seen whole from head to feet at a steady medium distance, her eyes lowered to [object]`，detailed_description 用 `holds one fixed medium distance from the first frame to the last: Lili is seen whole from head to feet`（全身＋视线同句）；首帧即使半身也接受。
- [ ] **单角色唯一性**（4.4）：**牵引拍先判形态**——形态 A（她未入画）零角色指代（不点名、不写画外方位、不建角色 `<Subject>`、无 `(S1)` 台词）；形态 B（一起走／并肩／边走边）她本就入画，改查纯横向平移 `lateral truck` 无纵深推拉＋背景横向掠过且 `distance unchanged`／`no enlargement`＋她 `clean side profile` 走路时不看镜头＋只转头无纵深位移四要素；不写她的人形；每镜有 exactly-one-instance 约束；背景只有死物，无第二人形；有宁宁出镜的镜才建 `<Subject>`。
- [ ] **机位两层先判对**（4.6/4.7 v1.4）：先分清这一拍"谁在走"——"我"的情绪→情绪映射表；"她朝我走来"→锁机让她动，**绝不写 push-in**；无"push-in＋背景钉死"自相矛盾。
- [ ] **情绪化机位**（4.6，每镜默认）：先定"我"这一拍的反应，按映射表选镜头运动——想靠近=推进/远离=拉远/否认=左右轻晃/同意=上下轻点/注意=焦点切换/凝视=定机；单一动作、幅度克制、缓停收尾；无 shaky cam/whip pan 大幅词。
- [ ] **剧情指定串接机位**（4.6 例外，命中环绕/弧线/下降仰视等用户明确要求的连续机位时改查此条，不按"禁复合运动"扣分）：四要素齐全——① 用 `After ... has come fully to rest` 显式分隔两段、同帧只一段在动；② 每段各自缓停 `easing to a steady stop`；③ 位移主体唯一（只有镜头动、她不动）＋ `same size in every frame` 锚句；④ 主语永远是 the camera、"坐下"写成机位 `lowers... tilts upward` 而非 seated/身体。缺一按 D5 扣 3–5 分（此处扣分因违背串接契约，非因"复合运动"）；H3 只执行一段时拆两镜重试。
- [ ] **她的纵深位移**（4.7，命中走来/走近即查）：机位锁死＋背景钉死＋只给她位移＋朝向不翻四要素齐全；有脚步声由远及近作纵深线索；正面走来仍飘时按三档兜底降级。
- [ ] **位移主体唯一**（4.7）：每镜只有 1 个位移来源（镜头动或她动，不混写）；无"她变大＋机位后退"混写；跟拍列为高风险默认不用，用时写死恒定距离＋她大小不变。
- [ ] **微表情渐变（4.8，2026-12-14 实测）：凡非位移的情绪/面色/小动作变化（脸红/僵住/笑容浮出/眼神躲/肩膀缩/手抬起），逐镜查三源——① 完成态零前置：`subject_definitions`／`summary`／soundscape 不写 `flush pink to the tips`／`cracks into a full flush`／`flush still burning`，具体完成态只在 detailed_description 渐变段出现一次；② 瞬间动词零出现：`floods`／`turns pink`／`snaps`／`cracks into`／`bursts into`／`fly up`／`dart away`／`half a beat` 全换成 `begins to gather`／`creeps up`／`deepens little by little`／`slips away slowly`／`drifts up`／`suspended beat`（禁写成否定句）；③ 中间帧有路径：hold（慌乱静态保持，脸色 natural pale tone）→ onset（第一丝粉，只在 cheeks center）→ spread & settle（cheekbones→glasses rims→ear tips 逐级＋`settles and holds`），级间用 then/last 串接不并列；**完整渐变镜 ≥6s、定机、台词只在 hold 或 settle 段、soundscape 不描写颜色**。
- [ ] **场景可渲染性（4.9，2026-12-14 实测，逐镜查六项）**：① S1 场景名词在可渲染表——`bar` 可、`night club`／`club`／`livehouse`／`舞池` 不可（换 `bar`＋门框＋`warm amber light spilling through the doorway`），禁抽象氛围词当场景；② S2 布景只有画得出的死物——哑光墙／布艺卡座／门框／暖光，镜面／玻璃倒影／可读招牌／霓虹灯牌／LED 屏／频闪零出现，复杂人群不进画；③ S3 一镜一个暖色温（`warm amber`／`warm 2700K fill`），无多色切换/频闪；④ S4 跨镜场景一致——墙材质／家具／光色／门框位置复用同一组锚句，禁无交代的街边↔室内/昼夜/吧台↔卡座跳变；⑤ S5 其他客人只在画外作声音（`indistinct conversation beyond frame`／`soft clink of cups`），画内无第二人形；⑥ S6 家具静止（不后移/拉开/拖动/滑动）、背景钉死（她纵深位移锁机＋背景钉死，横移 `distance unchanged`，禁场景跟着动）——静态帧查不出的标 ⚠️ 补运动描述；任一 ❌ 该镜场景判不通过，S1/S2 ❌ 优先重出该镜。
- [ ] **场景身份 vs 场景词分开判（4.9.1，2026-12-14 纠正）**：`bar` 写对了≠画面认得出是酒吧——抽帧盲测（遮台词能否报出场所名）＋硬锚点计数（吧台/酒架/高脚凳/杯盏/门框/卡座，单镜 ≥2 个可辨）；身份 ❌ 时强制 A/B 二分——判 A（H3 换 3 轮说法仍只出霓虹空壳/普通店、硬锚点渲不出）记入能力极限栏、**不扣脚本分**，改走画外声音＋她推门倚吧台的行为＋台词交代场所；判 B（脚本只写抽象氛围、零硬锚点）才补 ≥2 个硬锚点并扣脚本分；禁把"场景不像"一律甩锅脚本。
- [ ] **身材比例闸门（4.10，2026-12-15 第 12 轮复核）：目标＝九头身正常超模（用户重申，禁 Q 版幼态），逐镜查 `<Subject 1>` 身材段——① 九头身锚句齐全：`a tall slender nine-heads-tall fashion-model figure, small head about one ninth of the standing height, long elegant legs, long refined torso, narrow waist, slim hips, modest womanly bust, mature womanly proportions, never childlike`（有四视图加 `the same body proportions as the reference image`）；② 两个错误极端零出现：极端沙漏词（`Hourglass figure`／`wide rounded hips`／`long slender legs`／`exceptionally large/heavy/full breasts`）与 1/7 弱化词（`one seventh`／`balanced torso`／`petite`）；③ **`[Shot N]` detailed_description 内二次锚定九头身（第 12 轮实测：仅角色定义不够，仍渲 Q 版）**：`a tall slender nine-heads-tall figure, small face about one ninth of her height, no oversized head, no childlike baby face, no chibi proportions`；④ 全片各镜身材锚句逐字一致；⑤ 抽帧看面部头身比(≈1/9)/躯干腿修长度/幼态(圆脸大头 short torso)/胸胯夸张度，不符即判不通过改词重跑。此项属脚本可修，不记能力极限。**
- [ ] 评审卡六维打全，扣分具体，能力极限与可优化幅度已量化。

## 十、跑片—审计逐镜闭环（2026-12-15 用户裁定，硬性流程）

> **禁止"全批跑完再统一审计"**，也**禁止"全片一采都过完再统一补二采"**。正确设计是逐镜闭环、**一采通过即当场跑二采**：一个镜头从一采到二采成片全部完成，才算这一镜闭环结束、才进下一镜。审计必须 AI 看图（语义判断无法脚本化），纯无人值守不可行。

**逐镜闭环（每镜循环一次，一采→审计→二采一气呵成）**：
1. **跑一采**：`h3_run.py <该镜可贴.txt> --seconds N --stage new_draft`（首镜/独立场景 `new_draft`，同场景接续 `continue_draft`）。一采草稿＝唯一审计源，二采不参与审计。
2. **逐帧审计**：拼 contact sheet → AI 逐镜看图，按抽帧模板（`output/审计记录/_模板_抽帧审计.md`）判定，逐项列 ✅/❌/⚠️。
3. **通过判定**（见下）：通过 → **立即进第 4 步跑二采（不暂停、不另行询问、不等其它镜）**；不通过 → 按 §③ 归因改词重跑该镜（`--stage new_draft` 重出）或用 `--delete-clip` 删段回退，**回到第 1 步重跑同一镜**，不得带着未通过镜前进。
4. **当场跑二采（该镜闭环的必要收尾，非可选步骤）**：一采通过判定后，立刻用**该镜通过那一版的草稿 clip_id** 跑 `h3_run.py --stage refine --refine-clip <clip_id> --timeout 900` 补二采成片。**二采是"通过"动作的一部分，必须在本镜就地完成**——二采跑成功（成片落盘）才判该镜闭环完成、镜号 +1 回到第 1 步；二采失败也要重试到成片，不得跳过或拖到全片末尾统一补。**逐镜闭环完成 = 该镜一采通过 + 该镜二采成片，缺一不可。**
   - clip_id 定位：按 clip_id 时间戳取该镜**最后一次通过重跑**生成的 Shot（例：镜1 经 v2/v3/v4 三轮，通过的是 v4 对应的 Shot46），不要用最早的草稿 ID。
   - `--stage refine` 会把 `6108.mode` 改成"接续前段"、填 `refine_clip`，这是正确的"仅跑二采"档；二采成片抽帧落 `h3_audit/rN`，审计仍只看一采。

**通过判定口径（"可修必过＋极限记卡"，2026-12-15 用户裁定）**：
- **脚本可修项 → 必须改到过才算通过**：焦点落点（4.8/4.4）、读数招牌文字（4.3）、取景距离漂移（4.4）、"她"身体入画断肢（4.5）、连续镜双女主（4.4）、台词重复（4.4）、手臂入画（4.5，加正向句后须肉眼消失）、服装锚点缺失。任一项 ❌ → 该镜判不通过，重跑。
- **首帧取景**：沿用第 6 轮降级口径，半身/特写不作否决；只看 ① 视线正确 ② 单角色唯一 ③ 服装锚点齐全 ④ 中段全身中景稳定，四项全过即通过。
- **模型能力极限项 → 记评审卡、不阻塞通过**：破防渐变的 H3 执行力（§4.8 三段式写全仍 f1 满格）、场景身份"像不像"（§4.9.1 判 A）、不可渲染材质的残余。前提是提示词已按规则写全（完成态零前置＋hold 正向句＋空间扩散路径）；若提示词本身缺项仍属可修，须先补齐。
- **⚠️ 静态帧看不出的项**（推拉/横移/背景是否跟着动/动作连续性）：标 ⚠️ 请用户补一句运动描述或看动态视频确认，不据静态帧判 ❌、也不据静态帧判通过。
- **能力极限记卡格式**：评审卡「能力极限」栏写明 `该镜 [项] 属 H3 能力极限，提示词已写全（列关键句），优化幅度 +N，本轮判通过`。

**闭环记录**：每镜迭代次数、每轮改了什么、最终通过/记卡结论，写进 `output/审计记录/第N轮_闭环审计.md` 的逐镜表；未通过镜不得标通过，不得跳镜。

## 参考
- `references/ningning-newlook-reference.jpg` / `ningning-newlook-full.png` — 第 21 轮用户新形象图（三视图＋全身立绘），外观锚点的图像依据
- `references/ningning-character-profile.md` — 定稿档案（21 轮，自包含，含 §2.1 新形象定稿、§12 形象提示词、§12.1 ComfyUI 提示词、§9.1 五场景完整镜头、§3.4 句式轮换登记栏）
- `references/ningning-handover-derivation.md` — 推导脉络、9 条被推翻规则、接手行动路径
- `references/lili-character-profile.md` — **莉莉角色档案（2026-12-11 新增）**：宁宁的"外观皮肤"变体，性格/内核/五拍/交付/评审全部继承宁宁，本档案只定义外观层（成年女性精灵：铂金银白及大腿长直发＋黑细发箍＋尖精灵耳＋粉镜＋黑几何耳环＋冰蓝罗纹针织＋下胸衣弧带＋高叉连体衣＋亮黑过膝靴）与四处覆写（表情覆写为甜妹浅笑、身材细节照写覆盖"不做擦边路线"、发卡锚点迁移为发箍＋尖耳、甜妹底色上叠加"小恶魔"调味层——萌点为虚张声势→一戳就破→破防娇羞（日系小悪魔×天然），言语不沉稳、傻瓜美女感，落在标记性镜映与第 5 标签"专属"框架内，见该档案 §3.5）。用户点名"莉莉"→ 命中 S13，读本档案取外观与小恶魔调味层、读宁宁档案取性格与框架，二者拼合，**不新建 skill、不另立体系**。无四视图参考图，外观纯文字锁，D3/D4 必扣。点名**"莉莉（白裙）/白裙莉莉/image.jpg 那套/原图莉莉"**→ 仍命中 S13，读该档案 **§2B** 取白裙形象层（银白高马尾＋宽黑发箍＋金框圆镜＋黑四瓣花耳坠＋黑 choker＋淡紫粉瞳＋白色单肩连衣裙＋腰链＋百褶短裙＋白色过膝袜＋白低跟玛丽珍鞋）；§2B 同时存有 ComfyUI 四视图出图提示词。**注意：「莉莉（运动）/运动莉莉」变体已于 2026-12-12 第 7 轮作废**——若用户这么说，先提醒并确认是否改走白裙形象，勿再套旧运动装提示词。
