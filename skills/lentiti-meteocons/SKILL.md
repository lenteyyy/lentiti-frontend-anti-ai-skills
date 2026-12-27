---
name: lentiti-meteocons
description: 使用 Meteocons 处理天气图标。先核对项目技术栈与现有依赖，再按需接入官方组件。
---

# Meteocons 接入

打开当前项目，检查依赖、框架和已有实现，明确实际要解决的交互问题。

按当前仓库选择 @meteocons/svg、@meteocons/svg-static 或 @meteocons/lottie。核对打包器资源 URL 与静态降级。

官方仓库为 https://github.com/basmilius/meteocons，已核对源码版本为 70dfb1d6e30dc9e791cfb0e4c5b5e5e60e972aa0。本技能 assets/source 指向已安装的固定版本源码，先读取 README 及与任务直接相关的实现。若本地来源缺失，从官方仓库读取同一提交并说明验证范围。

按项目的包管理器选择匹配版本，保留版权和许可证。结合现有视觉语言调整组件，验证键盘操作、窄屏、加载与失败状态，以及减少动态效果设置。记录实际改动和验证结果。
