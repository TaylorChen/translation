# 更新日志

所有重要的项目变更都将记录在此文件中。

格式基于 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/)，
并且本项目遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [Unreleased]

### 计划添加
- 支持更多 AI 模型（Claude、Gemini）
- 批量文件翻译
- 翻译术语库
- 用户系统和权限管理

## [0.1.0] - 2025-12-17

### 新增
- 🎉 项目初始版本
- ✨ 支持 PDF、Word、Markdown、网页 URL 翻译
- 🤖 集成智谱 GLM-4、DeepSeek、通义千问、OpenAI GPT
- 📝 富文本格式保留（粗体、斜体、链接、图片等）
- ⚡ 流式翻译实时输出
- 👀 双视图模式（原始视图 + 段落视图）
- 🎯 源译高亮联动
- 🔄 单段落重新翻译
- 🎨 模型优先级配置
- 💾 翻译记忆缓存
- 📜 翻译历史记录
- 🌐 多语言支持（中/英/日/韩/法/德/西/俄/阿/葡）
- 📤 导出翻译结果
- ⚙️ 设置页面（API 密钥配置）

### 技术栈
- **前端**: Next.js 14 + TypeScript + TailwindCSS
- **后端**: FastAPI + SQLAlchemy
- **数据库**: SQLite（可切换 MySQL）
- **AI SDK**: OpenAI、智谱 AI、阿里云 Dashscope

### 开发工具
- 文档解析：python-docx, pymupdf, pdfplumber
- 网页抓取：BeautifulSoup, httpx, Playwright
- 前端组件：react-markdown, @tanstack/react-query
- 状态管理：Zustand

---

## 版本说明

- **[Unreleased]**: 未发布的开发中功能
- **[0.1.0]**: 首个公开版本

[Unreleased]: https://github.com/TaylorChen/translation/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/TaylorChen/translation/releases/tag/v0.1.0
