# 桌宠扩展（DSH 桌宠）

基于现成插件 **dsh-pet-remielle-desktop v1.4.2** 的 DSH 桌面桌宠。只替换了桌宠形象与动作素材，没有修改插件代码。

## 当前状态

- 插件已安装到 DSH `desktop` profile 并生效。
- 桌宠是一个 Windows 透明、无边框、置顶的独立窗口。
- 单击桌宠打开聊天卡片；聊天会创建/继续真实的 DSH 智能体会话，所以会话、工具调用和模型仍由 DSH 负责。
- 「我」提供的 `source/character-base.jpg` 已改成短发形象；默认形象（蕾米埃尔）已被用户宠物包覆盖。
- 聊天人格、模型、工具权限仍沿用 DSH 设置，没有改成 `AI短剧项目/` 里的角色设定。

## 目录

| 路径 | 内容 |
| --- | --- |
| `source/character-base.jpg` | 用户提供的原始形象（1184×1760）。 |
| `source/character-short.jpg` | 改完短发、保留原背景的完整图。 |
| `source/character-short-transparent.png` | 去背景、补齐腿部的全分辨率透明立绘。 |
| `pet_pack/remielle/` | 可直接交付给插件使用的人物包：`pet.json` + 六组动画 WebP + 预览。 |
| `preview/pet-preview.png` | 最终桌宠静态预览。 |
| `preview/before-after.png` | 原图 / 短发版对比。 |
| `preview/desktop-pet-window.png` | 实际桌宠窗口截图（验证用）。 |
| `scripts/` | 从原图生成该人物包的脚本。 |

## 形象修改内容

- 去掉原图的低位侧马尾和长发侧发，剪成齐下巴短发（bob）。
- 用 LaMa inpainting 修复了被头发遮住的颈部、领口和肩部区域。
- 去掉米色背景，重建透明底；补回上衣/裙子下方被最初 GrabCut 误删的大腿区域。
- 为插件生成 6 个状态循环动画：`idle` / `thinking` / `tool` / `review` / `waiting` / `done`。
- 动画素材为透明 WebP，帧尺寸 480×896；`pet.json` 声明布局尺寸 `cell: [360, 672]`。

## 安装位置与尺寸

人物包安装到：

```text
%USERPROFILE%\.dsh\desktop-pet\pets\remielle\
  pet.json
  anims\idle.webp
  anims\thinking.webp
  anims\tool.webp
  anims\review.webp
  anims\waiting.webp
  anims\done.webp
```

插件配置的 `petId` 是 `remielle`；用户目录里的同名人物会覆盖插件包内自带的演示形象。当前 DSH 之前保存了 0.5 倍缩放（`%USERPROFILE%\.dsh\desktop-pet\ui.json`），所以 `cell: [360, 672]` 在桌面上的实际显示约为 **180×336 像素**（外加窗口底部的透明点击死区）。桌宠右上角的 `− / +` 可以继续调整缩放，也可在不用时收起。

> 如果以后重装或升级插件，人物包在用户目录中不会丢。重启 DSH 后即可恢复使用；也可在插件管理里关闭/重新启用 `dsh-pet-remielle-desktop` 触发重新加载。

## 使用方式

- 单击桌宠：打开/关闭聊天卡片。
- 拖动桌宠：移动位置（位置与缩放会记住）。
- 右上角按钮：缩放 / 收起；右键菜单可退出本次桌宠。
- 在 DSH 会话里发 `/pet on`：把桌宠叫回来。
- 任务完成后，桌宠状态会切换为 `done` 等动画；当前选中会话的 DSH 行为仍由 DSH 自己控制。

## 复现生成流程

依赖：Python 3.12、`numpy`、`Pillow`、`opencv-python-headless`（或 contrib 版）、`onnxruntime`。脚本里的蒙版坐标按本图 1184×1760 写的，换图需要重新调阈值/坐标。

```powershell
# 1) 下载 LaMa int8 ONNX 模型（约 59MB；使用镜像）
python scripts\download_parallel.py `
  https://hf-mirror.com/g-ronimo/lama/resolve/main/lama_512_int8.onnx `
  scripts\lama_512_int8.onnx 16

# 2) 初始人物抠图（作为 GrabCut 的种子）
python scripts\make_initial_cutout.py source\character-base.jpg scratch\base-cutout.png

# 3) 生成头发移除蒙版（500 = 齐下巴裁切高度）
python scripts\make_short_hair_mask.py source\character-base.jpg scratch\hair-mask.png 500

# 4) LaMa 修复颈部/领口/肩部
python scripts\inpaint_lama.py `
  source\character-base.jpg scratch\hair-mask.png `
  scripts\lama_512_int8.onnx scratch\short-hair.jpg

# 5) 重新抠图（含透明背景 & 大腿修复）
python scripts\make_cutout.py `
  scratch\short-hair.jpg scratch\base-cutout.png scratch\hair-mask.png `
  scratch\character-short-transparent.png

# 6) 生成桌面宠物包
python scripts\build_pet_pack.py scratch\character-short-transparent.png pet_pack\remielle
```

`build_pet_pack.py` 的 WebP 编码参数较慢（会跑几分钟），生成后把 `pet_pack\remielle\` 复制到 `%USERPROFILE%\.dsh\desktop-pet\pets\remielle\`，再重启 DSH 或重新启用插件即可。

## 插件信息

- 插件名：`dsh-pet-remielle-desktop`（v1.4.2）
- 源码：<https://github.com/Cyrus0719/dsh-pet-remielle>
- 说明：Windows 透明置顶桌宠；通过 DSH 的真实会话聊天，支持聊天卡片、图片输入、窗口拖动与缩放。
- 本次只替换了 `assets/pets/remielle` 在用户目录下的外观和动画；插件自带演示素材非商业同人素材，实际运行使用的是本目录的 `pet_pack/remielle/`。
