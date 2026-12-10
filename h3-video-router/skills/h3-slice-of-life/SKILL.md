---
name: h3-slice-of-life
description: End-to-end MiniMax H3 workflow for directing and writing concise six-section prompts for anime-style slice-of-life / comedy multi-shot short films, with match cuts, POV scenes, dry voice binding and zero-BGM audio.
---

# MiniMax H3 日常短剧全流程创作指南 V1（通用实战版）

面向**多镜头二次元日常/喜剧短片**的交互式通用制作流程（不绑定具体角色、剧情或画幅）：`首轮收集素材与需求` → `定空间光向与简版分镜` → `逐镜交付六段式提示词` → `实测按表速修` → `空镜转场与片尾收束`。

> **硬性执行铁律**：
> 1. **一键复制**：每镜完整六段英文提示词独立放进单个 ` ```txt ... ``` ` 代码块；送图建议、音频槽说明、导演注释（`戏核` + `设计`）与下一步引导一律放代码块外。
> 2. **先看图后写词，绝不盲写**：每写一镜前先实际查看对应角色/服装参考图，提取真实发型、头饰、服饰与虹膜/瞳孔特征；额头声痕、面部花纹、胸口印记**零文字留白**，完全交由 `<Picture N>` 静默继承。
> 3. **高信噪比精简**：完整保留角色外观锚点、画风渲染插件与核心光学/动作因果，彻底砍掉跨段复读与空洞堆词。
> 4. **纯正向与禁词红线**：
>    - 锐度：严禁 `35mm film grain` / `film texture`；改用旗舰 3D 锐度微材质词。
>    - 皮肤/光影：严禁 `cel-3D` / `cel-shaped` / `cel-edged` / `shaded` / `PBR/SSS skin`。
>    - 嘴部：严禁 `lips` / `lip tint` / `lower-lip` / `highlight speck` / `gasp` / `open wide`；统一纯 2D 精巧口型。
>    - 眼部：严禁 `jewel` / `multi-layered` / `blazing` / `sparkling` / `widened` / `wide-eyed` / `round eyes` / `blinks brightly`；仅在 `<Subject N>` 写 1 句 `compact` 眼眶锁与客观瞳色纹样。
>    - 否定词：全篇英文严禁 `no`、`not`、`without`、`avoid`、`never`、`free of`、`rather than`、`excluding`（`stop` 等正向停稳词除外）。
>    - 音频段必填：视频严禁写 `N/A`；不需要 BGM 时用纯正向静默句（见第四章）。

---

## 一、接入协议与首轮必发回复

收到本 Skill 后，AI 必须先简短确认并按以下 5 项向用户收集需求，**等用户回复后再开工**：

> 已读完《MiniMax H3 日常短剧全流程创作指南 V1》。我可以根据你的素材与脑洞，帮你完成从空间定调、分镜拆解到逐镜一键复制提示词与实测纠偏的全流程制作。
>
> 请发我以下信息即可开始：
> 1. **角色与服装参考图**（四视图/换装图均可，有几套发几套或告知目录路径）；
> 2. **故事梗概与氛围**（想拍什么剧情、偏日常甜宠/搞笑整活/温情，以及大结局画面）；
> 3. **视角与画幅**（第一人称 POV / 第三人称双人 / 混搭；横屏 `16:9`、竖屏 `9:16` 或不限定）；
> 4. **配音与 BGM 偏好**（角色配音音色分配；是否全程**关闭背景音乐**方便后期统一配乐）；
> 5. **推进方式**：直接由我出完整分镜表你来改，还是你逐镜口述场景动作由我落地提示词？

---

## 二、五步通用制作流程

1. **审图定锚（全片不跳戏的前提）**
   - 一次性浏览所有角色与换装参考图，记录每个角色的固定外观锚点与换装差异（如高马尾 vs 半扎发、鞋靴袜子细节）。
   - **锁死全片统一世界光向**：优先对齐角色四视图自身的默认受光方向（通常为 **`upper image-right` 画面右上侧主光**），相邻室内镜头一律保持同一窗光方向与冷暖 GI 补光，防止切镜后光向左右乱跳。
   - **锁死空间坐标**：明确主要地标（如门、窗、床、走廊），确保多镜头推进空间自洽。
2. **定简版分镜或按镜直出**
   - 若用户只有一个大致点子：先输出精简分镜表（镜号 / 时长 / 出场图 / 景别与戏核 / 台词），用户确认后再逐镜出词。
   - 若用户习惯逐镜口述导演意图：严格尊重用户的场景、景别、情绪与台词原意，先帮用户优化动作因果与节奏，再交付单镜提示词。
3. **逐镜交付标准**
   - 代码块外写清：**送图清单与裁图建议** + **音频槽绑定** + **建议时长/画幅** + **`戏核` / `设计` 两行导演注释**。
   - 代码块内输出完整六段式英文 `txt`，单镜头严格遵循**单镜预算（3–10 秒、1 个情绪落点、1 个主动作、1 个可见事件、静止或单一运镜轨迹）**。
4. **实测反馈秒修闭环**
   - 用户跑完单镜反馈问题（大脸鬼影、角度不对、动作慢、推镜、声音对不上等）时，直接对照第六章《实战翻车速查表》精准定位根因，只改病根、保留已跑稳的部分。
5. **转场与收尾**
   - 用**无人物时间流逝空镜**承接大段重复戏份（如早→午太阳位移配画外碎碎念），用**极缓上升晴空空镜**留出大面积负空间供后期叠标题字幕收官。

---

## 三、五大高频短剧镜头实战配方

### 1. 静止微表情 / 对话近景（`5–7s`）
- `85mm` 锁定三脚架（`completely locked-off and stationary`），不强塞大幅挥手；
- 情绪变化靠眉梢弧度、半透刘海下眼神聚焦、轻微颊红与肩部动作传达，绝不用大眼词拉扯五官；
- 相邻接戏镜头在开头写清**可见承接状态**（姿态、手位、不变的主光方向）。

### 2. 强喜剧节奏动作匹配切镜（Match Cut，`6–7s`）
- **先给预兆顿拍，再爆发切镜**：`[Shot 1]` 留足 `1.5–2.4s` 走完 `静止 → 愣住顿拍 → 惊觉反应 → 蓄力起势`，绝不无预兆突然动作；
- **治愈慢动作**：明确写 `crisp real-time everyday anime comedy pacing with brisk movement speed`，删光爆发段里的 `slowly / gently / softly / drifting` 等慢词，把核心爆发动作压缩进 `0.6–0.8s` 一气呵成。

### 3. 第一人称门口换装秀 & 3 秒快剪蒙太奇（`3s / 5–7s`）
- **1.72m 成年人平视铁锁（彻底杜绝低角度“猫视角”）**：
  - 使用 **`35mm` 标准人眼焦段**（慎用 28mm 广角拍整门+大片地板），物距锁在 **`2.0–2.4m`**；
  - 写明：`Camera height stays strictly at a standing adult's 1.72-meter eye level angled horizontally level and 3 degrees gently downward—horizon line high along the upper third of the door frame just above <Subject 1>'s forehead height, while the door handle sits naturally low in the lower half of the frame.`
- **原地框中框防乱走 + 防自动推镜**：
  - 角色留在门框门槛处原地展示，不向镜头走近；
  - 固定全身镜开头强锁 `fixed constant 35mm focal length, fixed constant 2.4-meter distance, constant subject scale`，**删光手碰脸/双颊近景/角膜反光/close-mic 等特写诱因词**。
- **3 秒快剪节奏配方**：`0.0s–0.5s` 门直接弹开闪现 → `0.5s–2.1s` 半秒亮姿 + 一秒接地气吐槽摇头 → `2.1s–3.0s` 转身甩门咔哒关紧。
- **防四视图首帧大脸鬼影**：跑远距全身/开门镜时，提示用户**裁掉四视图最左侧超大胸像、仅送右侧三张全身视图**，并在 `[Shot 1]` 首句先定大空间建筑比例。

### 4. 第一人称前景单手交互镜（如举手机拍照/递物，`5–6s`）
- 不必为单只前景手额外上传第二张人物参考图（减轻模型压力）；
- **短袖手臂防画成长袖**：严禁在 `hand` 旁写 `sleeve / cuff edge`，直接正向写 `a bare-wristed first-person right hand and bare lower forearm (clean natural bare skin from fingers smoothly across the wrist down the bare forearm)`。

### 5. 无人物纯风景空镜（城市延时 / 片尾字幕上升镜，`4–10s`）
- **严禁上传任何人物参考图**（不定义 `<Picture N>`），只保留环境画风 `<Subject 1>`；
- **时间流逝喜剧延时**：`24mm` 绝对锁定三脚架，明确太阳在天空中的可见轨迹与建筑影子同步缩短；若叠多段画外独白，用**句内急促快语速 + 组间 `0.35s` 干脆顿拍 + 一扬一抑情绪反差**；
- **片尾字幕空镜**：`24mm` 单一极缓垂直上升（`slow, gentle vertical crane-up`）+ `eases smoothly to a steady stop`，把地平线压在下三分之一，上三分之二铺满干净天空负空间。

---

## 四、音频、音色一致性与零 BGM 铁律

1. **单人说话永远用 `<Audio 1>` + `(S1)`**：本镜只要只有 1 个角色说话，无论平时排几号，一律绑定 `<Audio 1>` 与 `(S1)`；严禁跳过 `<Audio 1>` 直接写 `<Audio 2>`，否则模型找不到参考音频会随机捏陌生声音。
2. **双人同镜防串音顺位锁**：双人同时发声时按 `<Audio 1> (S1)`、`<Audio 2> (S2)` 分别绑定；若剧情需要 `S2` 先说台词，在 `0.0s–0.4s` 给 `S1` 垫一声极轻自然呼吸，确保声轨顺位稳守 `S1 → S2 → S1`。
3. **干声直出保音色，音效留给后期**：
   - 明确锚定 `strictly preserving <Audio N>'s exact natural, steady vocal timbre and pitch`；
   - 删去过度夸张的语气词（如 `teasingly / playful / mischievous`）以及会糊掉参考音色的“隔门闷声/重混响”声场描写，生成干净清晰的平实原声，隔门 EQ 效果交由后期剪辑添加。
4. **纯正向关闭背景音乐（后期统一配乐首选）**：
   ```txt
   non_diegetic_music:
   Complete musical silence throughout; purely natural diegetic room acoustics, subtle Foley, and clear character dialogue carry the entire audio track.
   ```

---

## 五、六段式标准骨架与通用画风插件

### 通用视频画风插件（写实冷暖 GI × 鸣潮级 3D 二次元，放入最后一个 `<Subject N>`）
```txt
<Subject N> is a fusion of photorealistic real-world lighting and flagship Wuthering Waves-style 3D anime game character rendering: clean stylized anime facial planes, minimalist 2D nose and pure 2D anime mouth line with a whisper-faint feathered skin sheen beneath, exact compact eye size and relaxed eyelid contour inherited from <Picture 1> with clear bright inner iris light, semi-translucent hair-over-brow bangs, segmented anisotropic hair highlight ribbons, ultra-fine colored micro-linework, rich global-illumination ambient bounce fill keeping both cheeks luminously cohesive with a subtle warm peachy-coral glow along soft shadow falloffs, physical ambient occlusion, crisp metallic and translucent crystal specular refraction, backlit rim translucency with airy peak bloom, and ultra-clean flagship 3D clarity.
```
*(双人出镜时把 `from <Picture 1>` 改为 `from <Picture 1> and <Picture 2>`；无人物纯风景空镜时删去面部/发丝句，仅保留 `photorealistic real-world global-illumination daylight and flagship Wuthering Waves-style 3D anime architectural world rendering` 与锐度光学项。)*

### 六段式模板
```txt
subject_definitions:
<Picture 1>: 1 line defining reference role and reframing target (omit for pure scenic shots).
<Subject 1>: Tight visual anchors from actual image ONLY (hair, ornaments, outfit, shoes + 1 calm factual compact-eye & iris sentence; omit tacet marks).
<Subject 2>: Paste Style Plugin verbatim (or Character 2 first, then Style Plugin as <Subject 3>).
<Audio 1>: (only when dialogue/voice active) <Audio 1> is the voice-timbre reference for <Subject 1> (S1), strictly preserving its natural vocal timbre while speaking "[中文台词原文]".

summary:
1 tight sentence stating duration, aspect ratio (if specified), framing, core action/dialogue, and audio/silence mode.

retention_analysis:
1 brief line per defined label stating preserved scope (zero cross-section bloat).

detailed_description:
[Shot 1] Framing/lens/camera-height & static-or-single-move lock, flagship 3D clarity phrase, real-time speed anchor, unified warm-cool GI lighting direction, followed by crisp timeline beats ending cleanly at a steady stop.

overall_soundscape:
Grounded diegetic room/environment tone, key Foley synced to timestamps, and clean direct Chinese dialogue.

non_diegetic_music:
Complete musical silence throughout... (or concise instruments, BPM, and mood if user requests BGM).
```

---

## 六、短剧实战翻车速查表（全实测坑点）

| 现象 | 病根定位 | 一键修法 |
|---|---|---|
| **开门/空镜开头莫名闪现一张大脸** | 四视图左侧大胸像占权太高 + 首帧空镜无主体 + 首段误写 `corneal reflections / both cheeks / POV` | **裁掉四视图左侧大胸像只送右侧三张全身图**；首句先锁 `2.4m` 远距空间比例并删光开头眼脸特写词 |
| **第一人称视角低得像“猫视角”** | 用 `28mm` 广角硬框门楣+大片前景地板，把机位压到贴地仰拍 | 换 `35mm` 标准焦段，锁死 `1.72m` 成人眼高微俯 3°、地平线在门上三分之一、门把手落画面下半部 |
| **静态固定镜头中途莫名推成大特写** | 切了 `50mm` 中景或写了“手指贴脸/双颊腮红/close-mic”引诱模型自动推近 | 锁回 `fixed constant 35mm` 与 `2.4m` 固定物距，彻底删除手触脸部与双颊细节词，改用全身肢体表演 |
| **喜剧动作变慢动作 / 突兀没节奏感** | 爆发动作拆太长 + 堆了 `gently / softly / smoothly / drifting`；起势前缺顿拍预兆 | 写明 `crisp real-time comedy speed`，爆发前留足 `1.5–2s` 愣住惊觉预兆，再把主爆发压缩进 `0.7s` 内 |
| **切镜后光照方向左右反转** | 未统一全片世界窗光方向，或与四视图右上受光先验冲突 | 全片室内镜头统一锁定同一受光方向（首选 `upper image-right` 暖主光 + 左侧 GI 补光与冷轮廓光） |
| **单人说话配音音色完全陌生** | 单音频槽却跳号写了 `<Audio 2>`，导致模型无视槽 1 参考音频 | 单人发声一律统一改为 `<Audio 1>` + `(S1)` |
| **同一角色前后镜音色漂移** | 堆砌了 `playful / teasing` 等夸张情绪词，或让 AI 直接模拟“隔门闷声”糊掉音色 | 改用 `strictly preserving exact natural steady vocal timbre` 干声直出，隔门音效留给后期 EQ |
| **短袖角色前景伸手被画成长袖** | 在 `hand` 旁写了 `short-sleeve cuff edge`，模型把袖口画到手腕上 | 彻底删掉手部附近的 `sleeve / cuff`，正向写 `bare-wristed right hand and bare lower forearm` |
| **纯风景空镜里凭空冒出人物** | 误传了人物 `<Picture 1>` 或在画面描述里提到了角色外观 | 纯风景空镜**严禁传人物图**，不建人物标签，仅留画风 `<Subject 1>` 与可选画外音 `<Audio 1>` |
