# AI-drama

AI 短剧项目资料库（第一人称 POV 情感陪伴短剧，角色内核抽象版）。

## 内容

- `角色档案_内核抽象版.md` — 角色内核抽象模板 v5.10（人格内核／§1.6 表现形态：A 真诚直球型・B 嘴硬小恶魔型／动作设计／互动引擎／台词设计／场景适配接口；不含姓名与社会身份设定）
- `形象档案.md` — 形象层档案（可替换外观层：外观／穿搭／画风／生图提示词＋四视图锚定口径）
- `台词范式_整合版.md` — 台词范式（形态层／内容层／回应层／执行层＋语速横切；A/B 形态裁剪表）
- H3 生产规范（2026-12-16 起）：
  - `H3镜头提示词_官方规范与当前写法差异清单.md` — 官方六段式规范 vs 本地/旧写法差异、最小锚点集
  - `H3跨镜人物一致性_审计项与修正闭环.md` — 镜头1 基准定标、7 大类审计（A1–A7）、AI 自主归因改词闭环（S0–S5）
  - `H3测试镜_形象锚点验证_v1.md` — 单镜验证 prompt（四项锚点）
  - `ComfyUI工作流联动_规范与流程.md` — ComfyUI 联动契约、命名规范、落地顺序
- `h3-video-router/` — MiniMax H3 提示词分流导演专家包（1 个 agent + 14 个 skill）

## h3-video-router 目录

- `README.md` — 专家包说明
- `.codebuddy-plugin/plugin.json` — 插件清单
- `agents/h3-video-router.md` — 专家 agent 定义
- `skills/` — 14 个专项 skill，其中 `h3-ningning-pov`（POV 情感陪伴，角色内核抽象版）与 `h3-mime-memory`（默剧·怀旧影像）为项目定制

安装：将 `h3-video-router/` 放到 WorkBuddy 专家目录 `plugins/marketplaces/my-experts/plugins/` 下并注册。
