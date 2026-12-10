---
name: h3-style-outfit
description: Write MiniMax H3 six-section prompts for art-style conversion and outfit replacement on an existing character four-view, covering style locking and fit rules. Do not use for new four-views, poses or story videos.
---

# MiniMax H3 画风转换与换装

独立 skill，全部规则在本文件。只有两个功能：把已有四视图转成目标画风；保持当前画风替换服装。默认编写提示词；用户明确要求实际生成时才调用相应工具。写完提示词不等于已生成，不把未提供的生成结果当作已看到的定稿。

## 一、接入与判断

- 先看实际图片，不凭角色名猜设计，不沿用上一角色的姓名、体型、服装或配色。
- 已有四视图且说明了转画风或换装目标时直接执行，不追加“是否开始”的确认。
- 图文冲突时，以用户明确提出的修改要求为准。只处理本次需求，改完仍给完整六段。
- 未要求修改的身份、设计和画风继续沿用；合理补全的细节不说成用户已确认的设定。

### 底图约定

单张纯白横向画布，从左到右为：**胸部以上正面特写、全身正面、90° 侧面、全身背面**。三张全身图等比例、头脚对齐，近似正交投影，沿用已确定的侧面方向。不加边框、标签、色卡或额外视图；长发自然遮挡背面，不为展示衣服剪短或挪开发型。

### 问答结构

| 情况 | 处理 |
|---|---|
| 有四视图，未说明目标 | 问：本次是要转换画风，还是保持画风换装？ |
| 说“换个画风”但没给目标 | 用下方 A/B 问句，等待回复 |
| 换装只说“我要换装” | 请用户提供服装图或语言描述，目标明确后再出稿 |
| 换装缺角色底图 | 补充索取角色四视图；不把服装模特当作待换装角色 |
| 只有单张参考图 | 说明四视图更适合作为底图；用户坚持时按要求处理并提示布局限制 |
| 明确要求同时改画风和换装 | 按新画风执行换装，两套规则合并，只出一份提示词 |
| 已确认手绘目标但底图仍是 3D | 可据此编写转换与换装要求，不声称看过未提供的手绘结果，不强制重跑前序流程 |
| 用户选择 B 手绘日漫 | 不再追问画风细节，直接套用下方预设原文，出完整六段 |

选项字母按最近一次展示的选项解释：A = 用户自述目标画风或指定作品风格；B = 内置简洁手绘日漫风。

## 二、画风转换

使用用户实际提供的四视图作为底图，保留身份、体型、服装、固有色和布局，只改变绘制与明暗方式。

目标已明确时直接按要求编写；只说“换个画风”而未说明目标时，询问并等待回复：

> 你希望转换成哪种画风？A. 自己描述目标画风，也可以指定作品风格；B. 使用 skill 中的简洁手绘日漫风。

- 两条路径都要写清：保留哪些设计、替换成什么绘制方式、四个视图如何统一。只写风格名或 “anime style” 不够具体。
- 用户要求保持原图画风时，由 AI 分析线条粗细与收笔、脸与眼睛画法、发束分组、底色层数、阴影形状、材质与高光，写成具体描述，不只写“保持原画风”；模糊和压缩噪点不作为画风保留。
- 指定其他作品画风（如“还原原神画风”）时，由 AI 自行编写目标画法。
- 预设只在用户选择 B 或明确要求该画风时启用；启用后直接引用下方原文，不重新发明风格句。角色所属作品、图片风格分类和文件标题都不构成触发条件。

### 预设：简洁手绘日漫（仅 B）

目标是普通日本电视动画角色设定稿（settei），不是精致商业插画；其他画风不套用以下限制。

| 部位 | 画法 |
|---|---|
| 线条 | 中性深色细线，少量压力变化、收笔和自然不规则；减少内部线，不加纸纹、噪点或乱线 |
| 底色与阴影 | 每种固有色一层底色，最多一档稀疏硬边阴影；大部分表面保持完整底色，只用阴影解释必要遮挡 |
| 脸与皮肤 | 平涂、小块腮红；鼻子用点或短线，去掉鼻部独立阴影斑，以及脸、胸、四肢的喷枪体积 |
| 眼睛 | 简单虹膜色块、上方一块深色、至多一个小高光；减少睫毛、多层反射和宝石分面 |
| 头发 | 大组发束与少量交叠线；去掉整条白色高光带、反光碎片和每束独立阴影，保留发色分区 |
| 衣物与配件 | 少量褶线和遮挡阴影；金属、宝石用平面色块，简化细节但保留识别结构 |

“压平”是替换明暗结构，不是降低对比度、覆盖灰色或模糊原图。渐变发色可保留必要色彩过渡，不保留照明渐变。保持固有色的色相、饱和度关系和中性黑白，不默认加棕线、复古或粉彩滤镜。若结果仍过于精致，优先减少发光带、虹膜细节、阴影碎块和表面描绘，不继续叠加“高质量、精致”等词。

### 预设 B 的可直接引用画风原文

选择 B 时按以下原文写入提示词，画风句子不改写，不扩写成长篇“禁止 3D”清单。只按底图替换角色、服装和布局部分。

**1. detailed_description 开头（静态四视图）**

```txt
A hand-drawn 2D Japanese television anime character sheet. Economical, slightly irregular outlines, broad flat colors, and sparse hard-edged cel shadows. Simple flat iris color blocks with minimal eye highlights, large grouped hair locks without white highlight bands, few necessary clothing folds. No glossy 3D rendering, no airbrushed skin, no volumetric lighting.
```

**2. Subject 3 定义**

```txt
<Subject 3> is the hand-drawn 2D Japanese television anime style: economical, slightly irregular outlines, broad flat colors, sparse hard-edged cel shadows, and softly hand-painted backgrounds.
```

**3. 特写补充（仅特写需要时加这一句）**

```txt
Keep the character outlines clean and fine, including in close-ups; use delicate facial, hair, and eye lines without thick black contour strokes or heavy eyeliner, while keeping the eyes and expressions clear.
```

**4. 剧情镜头版本（同一套画风用于后续视频时沿用）**

```txt
A hand-drawn 2D Japanese television anime scene. Economical, slightly irregular outlines, broad flat colors, and sparse hard-edged cel shadows. Gentle compositing softness creates a slightly imperfect animated finish while keeping the eyes and expression readable. The background is softly hand-painted. No glossy 3D rendering, elaborate eye reflections, or airbrushed skin.
```

预设原文直接进代码块，不把“预设”“原文”等字样写进正式提示词。

## 三、保持画风换装

以当前角色四视图为图1。

| 用户提供的内容 | 处理方式 |
|---|---|
| 服装参考图 | 自行分析款式、剪裁、层次、配饰、鞋袜和固有色，无需用户复述图中内容 |
| 纯文字描述 | 据此完整定义服装，无需补交服装图，也不创建 Picture 2 |
| 图文结合 | 参考图提供基础设计，文字指定调整内容 |
| 只说“我要换装” | 请用户提供服装图或语言描述，等待目标明确后再出稿 |

### 来源与画风锁定

图1 提供人物身份、自然体型、布局与当前画风；服装图只提供设计和固有色，排除模特的体型、比例、姿态、布局、阴影、光泽与纹理。纯文字模式同样只替换指定服装。

可定义 Picture 1 为编辑画布，Subject 1 为身份与体型，Subject 2 为目标服装设计，Subject 3 为画风。Picture 1 用 partially_preserved，身份与画风用 fully_preserved，服装设计用 attribute_transfer；各标签范围不包含待替换的旧衣或待纠正的姿态。

在 summary、retention_analysis 和 detailed_description 中一致说明：**新衣沿用当前角色的线条、脸部画法、细节密度、底色、阴影及材质表现，不迁移服装图的渲染。** 仅写 “transfer clothing only” 或 “anime style” 不够具体。

### 合身与同步替换

- 服装适配图1的肩、胸腰臀、躯干和腿长，不借用服装模特体型。领口、腰线、袖长、裙长随身体位置调整，保留正常松量，不用胸杯、束腰或胸下重阴影重新塑形。
- 必要时可调整肩、骨盆、脊柱与脚踝以恢复自然平衡，不随意重塑体型，避免挺胸、塌腰、翘臀。
- 换低跟或平底鞋时，重设踝角与脚掌、后跟落地关系，去掉原高跟鞋几何和站姿；允许自然高度变化，不拉长小腿补偿。目标为 JK 乐福鞋时，写清圆头、低鞋面、横向便士鞋带、薄而近水平的鞋底与约 1–2 cm 低宽跟，侧背面同步。
- 鞋袜类型、袜口和露肤范围按目标一致执行，不混用裤袜、过膝袜、中筒袜，也不默认黑裤袜。
- 四个视图同步换装，特写领口和领饰也更新；清除应替换的旧衣、手套、腿饰和鞋，保留身份范围内的发饰与露肤标记。
- 保留纯白设定图背景、视图顺序与对齐关系，不加边框、标签、色卡或额外视图，不引入剧情场景。

## 四、六段输出

素材与需求齐全后，每份正式提示词使用一个独立的 **txt 围栏代码块**，六段完整放在同一块内。正文英文，用户台词和画面文字保留原文；修改时重给完整版本。

以下仅为结构示意，正式出稿须填写实际内容：

```txt
subject_definitions:
Define the character and each actual reference role, with narrowly scoped labels for identity, body, clothing design and style.

summary:
Describe one static four-view character sheet in the target art style, stating whether the drawing method is being converted, the clothing replaced, or both.

retention_analysis:
Give the retention mode for every defined label and state explicitly that preserved linework, shading and material handling come from the character sheet, not from the clothing reference.

detailed_description:
Establish the target drawing style first, then use a single [Shot 1] to describe the entire four-view canvas, including layout, pose, the new or converted garments, collar details in the close-up, background and view-to-view consistency.

overall_soundscape:
N/A

non_diegetic_music:
N/A
```

静态提示词填满前四段，不写时长、运镜、连续动作或对白，两个声音段均为 `N/A`。接收确认、画风分析、选项、编号约定和后续引导放在代码块外，与提示词分开。

## 五、阶段结束后的引导

正式代码块后留一空行，再按本次阶段补一句简短的指引；用户已指定下一步时直接处理。

- 完成画风转换：已生成画风转换提示词。若需要更改服装，可给我参考图，也可语言描述。
- 完成换装：已生成换装提示词，如需调整请告诉我；要同时调整画风也直接说明。

## 六、出稿前核对

- 当前是转换画风、换装，还是两者合并；画风预设是否只在明确要求时启用
- 选择 B 时是否直接套用预设原文，而不是自行改写或加长风格描述
- 是否只替换绘制方式或服装，身份、体型、固有色、布局是否保留
- 换装是否混入服装模特的体型、姿态、阴影或光泽
- 每个标签是否有对应的 retention 行，三处画风声明是否一致
- 鞋袜、踝角、四视图与特写是否同步，旧衣与旧鞋是否清除
- 六段是否完整，说明是否全部在代码块外
