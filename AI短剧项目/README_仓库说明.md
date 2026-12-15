# AI-drama

AI 短剧项目资料库（第一人称 POV 情感陪伴短剧，角色内核抽象版）。

## 内容

- `角色档案_内核抽象版.md` — 角色内核抽象模板 v5（人格内核＋§1.6 表现形态［A 真诚直球型／B 嘴硬小恶魔型，同一内核按剧情适配］／动作设计／互动引擎／台词设计／场景适配接口；不含姓名与社会身份设定）
- `角色档案_历史归档.md` — 旧版完整角色档案（历史留档，不执行）
- `形象档案.md` — 形象层档案（可替换外观层：外观/穿搭/画风/生图提示词 + 四视图锚定口径；不含人物名与身份设定）
- `交接文档_推导脉络与接续指引.md` — 早期推导交接（历史留档；含旧姓名/身份设定，不再作为执行口径）
- `h3-video-router/` — MiniMax H3 提示词分流导演专家包（1 个 agent + 14 个 skill）

## h3-video-router 目录

- `README.md` — 专家包说明
- `.codebuddy-plugin/plugin.json` — 插件清单
- `agents/h3-video-router.md` — 专家 agent 定义
- `skills/` — 14 个专项 skill，其中 `h3-ningning-pov`（POV 情感陪伴，角色内核抽象版）与 `h3-mime-memory`（默剧·怀旧影像）为项目定制

安装：将 `h3-video-router/` 放到 WorkBuddy 专家目录 `plugins/marketplaces/my-experts/plugins/` 下并注册。
