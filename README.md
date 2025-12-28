# Windows 自动关机工具 (v2.3)

一个基于 PySide6 构建的现代化、直观的 Windows 自动关机小工具。

## 核心功能

- **两种预约模式**：
    - **倒计时关机**：支持按分钟或小时设定倒计时。
    - **指定日期时间**：支持跨日期预约，精确到秒（HH:mm:ss）。
- **实时校验与预览**：
    - 自动检测设定时间是否合法，过期时间将实时预警并禁用执行。
    - 执行前可实时预览“预计关机精确时刻”。
- **现代化 UI**：
    - **8px 圆角设计**：采用 Windows 原生蓝配色与现代圆润风格。
    - **段落式调节按钮**：大面积点击区域，操作极其顺滑，不依赖细小图标。
    - **自适应布局**：垂直表单展示，清晰直观。
- **任务状态实时反馈**：显示倒计时剩余时间及最终执行的具体时刻。

## 快速开始

### 环境要求
- Windows 系统
- Python 3.12+ (推荐)
- uv (推荐的包管理工具)

### 运行方式
1. 安装依赖：
   ```powershell
   uv sync
   ```
2. 启动程序：
   ```powershell
   uv run python main.py
   ```

### 编译可执行文件
通过 PyInstaller 编译为单文件 exe：
```powershell
uv run pyinstaller --onefile --windowed --name WindowsAutoShutdown main.py
```

## 开发规范
遵循本项目 [task/base.md] 中的编码规范，确保代码可维护性与语义化。

## 许可证
MIT License
