# 已核对的组件与动效仓库

先看当前项目依赖，再按交互需求选择一个合适的库。具体版本与许可证见同目录 repositories.lock.json，源码可从主技能 assets/source-cache 读取。

| 需求 | 项目 | 技术栈 | 接入方式 |
| --- | --- | --- | --- |
| 轻量消息通知 | [Sonner](https://github.com/emilkowalski/sonner) | React | 安装 sonner |
| 命令搜索面板 | [cmdk](https://github.com/dip/cmdk) | React | 安装 cmdk |
| 一次性验证码输入 | [Input OTP](https://github.com/guilhermerodz/input-otp) | React | 安装 input-otp |
| 数字变化过渡 | [NumberFlow](https://github.com/barvian/number-flow) | React、Vue、Svelte、原生 JS | 安装 @number-flow/react |
| 轮播与滑动 | [Embla Carousel](https://github.com/davidjerleke/embla-carousel) | React、Vue、Svelte、原生 JS | 安装 embla-carousel-react |
| 拖拽与排序 | [dnd kit](https://github.com/clauderic/dnd-kit) | React、Vue、Svelte、Solid、原生 JS | 安装 @dnd-kit/react |
| 日历和日期选择 | [DayPicker](https://github.com/gpbl/react-day-picker) | React | 安装 react-day-picker |
| 文件选择与拖入 | [React Dropzone](https://github.com/react-dropzone/react-dropzone) | React | 安装 react-dropzone |
| 高级数据表格 | [TanStack Table](https://github.com/TanStack/table) | React、Vue、Svelte、Solid、原生 JS | 安装 @tanstack/react-table |
| 浮层定位与交互 | [Floating UI](https://github.com/floating-ui/floating-ui) | React、Vue、原生 JS | 安装 @floating-ui/react |
| 点击后的微交互 | [interior](https://github.com/ddoemonn/interior) | React、Motion | 按需读取并集成源码或注册表组件 |
| 完成动作的奖励反馈 | [React Rewards](https://github.com/thedevelobear/react-rewards) | React | 安装 react-rewards |
| 加载指示器 | [SpinKit](https://github.com/tobiasahlin/SpinKit) | CSS、HTML | 安装 spinkit |
| 动态图标 | [lucide-animated](https://github.com/pqoqubbw/icons) | React、Motion | 按需读取并集成源码或注册表组件 |
| 天气图标 | [Meteocons](https://github.com/basmilius/meteocons) | SVG、Lottie | 安装 @meteocons/svg |
| DOM 微交互 | [Micron](https://github.com/webkul/micron) | CSS、JavaScript | 安装 webkul-micron |
| 动效组件 | [Magic UI](https://github.com/magicuidesign/magicui) | React、Tailwind CSS、Motion | 按需读取并集成源码或注册表组件 |
| 带状态过渡的组件 | [SmoothUI](https://github.com/educlopez/smoothui) | React、Tailwind CSS、Motion、shadcn | 按需读取并集成源码或注册表组件 |
| 工具类动画 | [tailwindcss-motion](https://github.com/romboHQ/tailwindcss-motion) | Tailwind CSS | 安装 tailwindcss-motion |

## 集成时的差异

### Sonner

挂载一个 Toaster。成功、失败、异步状态使用明确文案，重要错误提供可继续处理的入口。

### cmdk

处理搜索空态、快捷键、焦点进入与返回。区分页面导航和应用内命令。

### Input OTP

核对粘贴、自动填充、无障碍名称和重发流程，保留密码管理器兼容行为。

### NumberFlow

依框架选择官方适配包。货币、正负号、位数和本地化分隔符要稳定，读屏输出实际数值。

### Embla Carousel

依框架选择适配包。验证首尾、拖动阈值、键盘控制，自动播放时提供暂停。

### dnd kit

当前主分支采用 @dnd-kit/react 和 @dnd-kit/dom 等分层包。已有项目若使用 @dnd-kit/core 和 @dnd-kit/sortable，按已装版本的文档维护，核对 API 后再迁移。

### DayPicker

验证区域语言、键盘、禁用日期、范围选择、时区及样式入口。

### React Dropzone

该库管理文件选择与拖入事件。上传传输、进度、失败重试接入项目已有服务。保留点击选文件的入口。

### TanStack Table

Headless 表格逻辑按框架选择包。区分客户端和服务端分页、排序、过滤，沿用现有表格视觉。

### Floating UI

依框架选择 @floating-ui/react、@floating-ui/vue 或 @floating-ui/dom。定位与焦点、Escape、触屏关闭分别验证。

### interior

官方采用 components/interior 内单文件复制。先看 DESIGN.md 和组件依赖，复用 headless hook。可按需接入官方文档列出的 MCP。

### React Rewards

仅在有意义的完成节点触发一次，提供减少动态效果的静态完成反馈，避免遮挡操作。

### SpinKit

可安装包或按需提取 CSS。固定容器尺寸，添加加载语义并处理减少动态效果。

### lucide-animated

按官方文档选择单个图标，沿用线宽和尺寸。README 对教程及演示的再分发有限制，复用时核对具体文件许可。

### Meteocons

按当前仓库选择 @meteocons/svg、@meteocons/svg-static 或 @meteocons/lottie。核对打包器资源 URL 与静态降级。

### Micron

同时核对样式和脚本入口，按需加载。项目较早，先验证现代构建兼容性及减少动态效果。

### Magic UI

先读仓库 skills/magic-ui/SKILL.md 或官方组件文档，再通过注册表选择确实需要的组件，核对依赖和许可证。

### SmoothUI

使用官方 @smoothui 注册表或读取源码后手动集成所需组件。核对别名、依赖、受控状态和 CSS。

### tailwindcss-motion

先核对项目 Tailwind 主版本和插件入口，再使用有限的动效类，验证减少动态效果和构建产物。
