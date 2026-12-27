---
name: lentiti-dnd-kit
description: 使用 dnd kit 处理拖拽与排序。先核对项目技术栈与现有依赖，再按需接入官方组件。
---

# dnd kit 接入

打开当前项目，检查依赖、框架和已有实现，明确实际要解决的交互问题。

当前主分支采用 @dnd-kit/react 和 @dnd-kit/dom 等分层包。已有项目若使用 @dnd-kit/core 和 @dnd-kit/sortable，按已装版本的文档维护，核对 API 后再迁移。

官方仓库为 https://github.com/clauderic/dnd-kit，已核对源码版本为 5fb553acf8c1b76812db82f595290903ebd56508。本技能 assets/source 指向已安装的固定版本源码，先读取 README 及与任务直接相关的实现。若本地来源缺失，从官方仓库读取同一提交并说明验证范围。

按项目的包管理器选择匹配版本，保留版权和许可证。结合现有视觉语言调整组件，验证键盘操作、窄屏、加载与失败状态，以及减少动态效果设置。记录实际改动和验证结果。
