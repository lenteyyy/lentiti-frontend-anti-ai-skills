# 动效与微交互

让运动对应一个明确事件，例如提交进入等待、数字变化、卡片改变位置或任务完成。先为不同状态预留空间，快速连续点击时延续当前过渡，核对取消、失焦与组件卸载后的状态。

数字变化可选 NumberFlow。关键完成节点可选 React Rewards。等待状态可从 SpinKit 选一个合适的指示器。图标需要表达状态变化时再选 lucide-animated，天气场景选 Meteocons。DOM 微交互可评估 Micron，Tailwind 项目可核对 tailwindcss-motion 的版本支持。

interior 适合点击后的短暂反馈，优先检查其 headless hook 和已有组件。Magic UI 与 SmoothUI 提供按需接入的动效组件。根据当前任务挑选，统一时长、缓动和视觉强度。

动效可被中断，并能在 prefers-reduced-motion 下静态呈现相同信息。优先使用 transform 和 opacity，涉及布局变化时验证实际成本。保留状态文字、焦点与可访问名称，让键盘、触屏和读屏能完成同一任务。

拖拽参考里的零回弹、固定角度、380ms 等参数来自演示。把它们作为可调起点，通过实际卡片尺寸、距离和设备交互验证。复制依赖前核对包版本及官方接口。
