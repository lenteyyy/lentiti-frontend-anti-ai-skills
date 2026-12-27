---
name: lentiti-interior
description: 使用 interior 处理点击后的微交互。先核对项目技术栈与现有依赖，再按需接入官方组件。
---

# interior 接入

打开当前项目，检查依赖、框架和已有实现，明确实际要解决的交互问题。

官方采用 components/interior 内单文件复制。先看 DESIGN.md 和组件依赖，复用 headless hook。可按需接入官方文档列出的 MCP。

官方仓库为 https://github.com/ddoemonn/interior，已核对源码版本为 a353ed1cf512c928e5c6fa724b3a0d42e5c332b0。本技能 assets/source 指向已安装的固定版本源码，先读取 README 及与任务直接相关的实现。若本地来源缺失，从官方仓库读取同一提交并说明验证范围。

按项目的包管理器选择匹配版本，保留版权和许可证。结合现有视觉语言调整组件，验证键盘操作、窄屏、加载与失败状态，以及减少动态效果设置。记录实际改动和验证结果。
