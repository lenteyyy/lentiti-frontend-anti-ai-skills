# 冷踢踢独家前端去AISkills

先检查现有界面，再根据实际问题复用成熟组件、整理信息层级和完善交互。适用于 Codex 与 Antigravity。

套件提供一个综合技能和 19 个开源库适配技能，整合已有 UI 巡检十项规则、十种底部导航参考和四类拖拽规则。每个库都有对应的官方仓库、固定提交及接入注意事项。

## 安装

需要 Python 3.9 或更新版本。解压后在本目录运行。

```bash
python3 install.py
```

默认把 20 个技能分别安装到 Codex 的 ~/.codex/skills 与 Antigravity 的 ~/.gemini/config/skills，并下载 19 个固定版本源码到本目录 source-cache。技能通过本地链接读取源码，安装后保留本目录与源码缓存的位置。

```bash
python3 install.py --target codex
python3 install.py --target antigravity
python3 install.py --cache /path/to/persistent/source-cache
```

源码已存在时可以使用 --offline 核对并安装。已安装的同版本技能可重复运行，发现已有技能包含其他编辑时报告具体位置。安装过程下载源码并安装技能，实际业务项目在使用时按技术栈接入所需运行时依赖。

## 使用

Codex 中调用综合技能。

```text
$lentiti-frontend-anti-ai 检查当前项目的现有界面，记录可复现问题，再修复确认的问题，完成后验证关键流程。
```

Antigravity 中可以在新对话调用 /lentiti-frontend-anti-ai。单独接入某个库时，可选 lentiti-sonner、lentiti-dnd-kit 等对应技能。

## 内容与来源

组件包括 Sonner、cmdk、Input OTP、NumberFlow、Embla Carousel、dnd kit、DayPicker、React Dropzone、TanStack Table 和 Floating UI。动效参考包括 interior、React Rewards、SpinKit、lucide-animated、Meteocons、Micron、Magic UI、SmoothUI 和 tailwindcss-motion。

具体接入方式、版本差异和适用场景见 [组件目录](skills/lentiti-frontend-anti-ai/references/libraries.md)。

底部导航涵盖伸缩标签、浮岛让位、弹线落点、磨砂透镜、翻面选中、环轨居中、抽屉书签、聚光追踪、双岛开合和墨滴相连。原帖的可见内容未给出对应 GitHub 地址，此部分记录了经视频核对的交互参考。

拖拽参考涵盖跨列移动、抬起强调、原槽占位和外部插入，保留演示参数及适用条件。完整摘要与原帖出处见 [来源说明](skills/lentiti-frontend-anti-ai/references/sources.md)。

## 许可与发行

冷踢踢的整理、技能和安装脚本采用 MIT 许可。第三方项目保留各自作者和许可证，版权归属见 [第三方说明](THIRD_PARTY_NOTICES.md)。

公开压缩包包含技能、摘要、安装脚本和版本清单。安装时从官方仓库获取源码。lucide-animated 的 README 对教程及演示另有再分发限制，因此第三方源码缓存留在本地，使用时进一步核对具体文件的许可。

安装路径参考 [Codex 技能文档](https://developers.openai.com/codex/skills/) 和 [Antigravity 技能文档](https://antigravity.google/docs/skills/)。
