# AI-drama

宁宁（许晚宁）AI 短剧项目资料库。

## 内容

- `许晚宁_角色档案.md` — 角色完整设定档案（性格、外貌、动作锚点、剧情约束）
- `交接文档_推导脉络与接续指引.md` — 人设推导脉络与后续创作接续指引
- `h3-video-router/` — MiniMax H3 提示词分流导演专家包（1 个 agent + 13 个 skill）

## h3-video-router 目录

- `README.md` — 专家包说明
- `.codebuddy-plugin/plugin.json` — 插件清单
- `agents/h3-video-router.md` — 专家 agent 定义
- `skills/` — 13 个专项 skill，其中 `h3-mime-memory`（默剧·怀旧影像）为宁宁项目专用

安装：将 `h3-video-router/` 放到 WorkBuddy 专家目录 `plugins/marketplaces/my-experts/plugins/` 下并注册。
