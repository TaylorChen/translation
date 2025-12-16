<div align="center">

# 🌐 AI 翻译平台

<p align="center">
  <strong>一个现代化的 AI 驱动翻译平台</strong><br>
  支持多格式文档和网页翻译，提供流式输出和富文本格式保留
</p>

<p align="center">
  <a href="#✨-功能特性">功能特性</a> •
  <a href="#🚀-快速开始">快速开始</a> •
  <a href="#📖-使用说明">使用说明</a> •
  <a href="#🛠-技术栈">技术栈</a> •
  <a href="#🤝-贡献">贡献</a> •
  <a href="#📄-许可证">许可证</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-blue.svg" alt="Python Version">
  <img src="https://img.shields.io/badge/Next.js-16.0-black.svg" alt="Next.js Version">
  <img src="https://img.shields.io/badge/FastAPI-0.104+-green.svg" alt="FastAPI Version">
  <img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License">
  <img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="PRs Welcome">
</p>

> 🌏 **中文文档** | **[English Documentation](README_EN.md)**

</div>

---

## ✨ 功能特性

### 📄 多格式支持
- **文档翻译** - PDF、Word (.docx)、Markdown (.md)
- **网页翻译** - 支持输入 URL 直接翻译网页内容
- **文本翻译** - 直接粘贴文本进行翻译

### 🤖 多 AI 模型
- **智谱 AI** - GLM-4 系列模型
- **DeepSeek** - 高性价比翻译
- **通义千问** - 阿里云 Qwen 系列
- **OpenAI** - GPT-4/GPT-3.5
- **Moonshot** - Kimi AI 支持

### 🎨 智能格式保留
- ✅ **Markdown 富文本** - 保留粗体、斜体、链接、图片
- ✅ **段落结构** - 保持原文段落层次
- ✅ **代码块** - 保留代码格式不翻译
- ✅ **列表和表格** - 维持原有结构

### ⚡ 高级功能
- **流式翻译** 🌊 - 实时显示翻译进度，无需等待
- **双视图模式** 👀 - 原始视图 + 段落对齐视图
- **源译联动** 🎯 - 点击源文本高亮对应翻译
- **单段重译** 🔄 - 悬停显示重译按钮
- **模型切换** 🔀 - 界面直接选择和配置模型
- **翻译记忆** 💾 - 自动缓存，提高效率
- **历史记录** 📜 - 查看和导出历史翻译
- **批量导出** 📤 - 支持导出为 Markdown/TXT

### 🌍 多语言支持
中文 • 英文 • 日文 • 韩文 • 法文 • 德文 • 西班牙文 • 俄文 • 阿拉伯文 • 葡萄牙文

---

## 🛠 技术栈

### 前端
- **框架**: Next.js 16 (App Router)
- **语言**: TypeScript
- **样式**: TailwindCSS 4
- **状态管理**: Zustand
- **数据请求**: TanStack Query (React Query)
- **Markdown**: react-markdown + remark-gfm
- **图标**: Lucide React

### 后端
- **框架**: FastAPI
- **ORM**: SQLAlchemy 2.0
- **数据库**: SQLite (支持 MySQL)
- **缓存**: Redis (可选)
- **异步**: asyncio + aiosqlite

### 文档解析
- **PDF**: pymupdf, pdfplumber
- **Word**: python-docx
- **网页**: BeautifulSoup4, Playwright

### AI 集成
- OpenAI SDK
- 智谱 AI SDK (zhipuai)
- 阿里云 Dashscope (通义千问)
- 自定义 DeepSeek 适配器

---

## 🚀 快速开始

### 环境要求

- **Python** 3.9 或更高版本
- **Node.js** 18 或更高版本
- **npm** 或 **pnpm**

### 安装步骤

#### 1️⃣ 克隆项目

```bash
git clone https://github.com/TaylorChen/translation.git
cd translation
```

#### 2️⃣ 后端设置

```bash
cd backend

# 创建虚拟环境
python -m venv .venv

# 激活虚拟环境
# macOS/Linux:
source .venv/bin/activate
# Windows:
.venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt
```

#### 3️⃣ 前端设置

```bash
cd ../frontend

# 安装依赖
npm install
# 或使用 pnpm
pnpm install
```

#### 4️⃣ 配置环境变量

在项目根目录创建 `.env` 文件：

```bash
cp .env.example .env
```

编辑 `.env` 文件，填入您的 API Keys：

```env
# AI Provider API Keys (至少配置一个)
ZHIPU_API_KEY=your_zhipu_api_key_here
DEEPSEEK_API_KEY=your_deepseek_api_key_here
QWEN_API_KEY=your_qwen_api_key_here
OPENAI_API_KEY=your_openai_api_key_here

# 数据库 (默认使用 SQLite)
DATABASE_URL=mysql+aiomysql://user:pass@127.0.0.1:3306/translation

# 文件存储
UPLOAD_DIR=./data/uploads
EXPORT_DIR=./data/exports
MAX_FILE_SIZE=52428800

# 服务器配置
HOST=0.0.0.0
PORT=8000
DEBUG=true
```

#### 5️⃣ 启动服务

**终端 1 - 启动后端：**

```bash
cd backend
source .venv/bin/activate  # Windows: .venv\Scripts\activate
uvicorn app.main:app --reload --port 8000
```

**终端 2 - 启动前端：**

```bash
cd frontend
npm run dev
```

#### 6️⃣ 访问应用

- **前端界面**: http://localhost:3000
- **API 文档**: http://localhost:8000/docs
- **API 替代文档**: http://localhost:8000/redoc

---

## 📁 项目结构

```
translation/
├── frontend/                    # Next.js 前端应用
│   ├── src/
│   │   ├── app/                # App Router 页面
│   │   │   ├── page.tsx        # 首页 - 翻译界面
│   │   │   ├── history/        # 历史记录页
│   │   │   └── settings/       # 设置页
│   │   ├── components/         # React 组件
│   │   │   ├── TranslationForm.tsx
│   │   │   ├── ResultViewer.tsx
│   │   │   └── ...
│   │   └── lib/                # 工具函数
│   ├── public/                 # 静态资源
│   └── package.json
│
├── backend/                     # FastAPI 后端服务
│   ├── app/
│   │   ├── main.py             # 应用入口
│   │   ├── api/                # API 路由
│   │   │   ├── translation.py  # 翻译接口
│   │   │   └── history.py      # 历史接口
│   │   ├── core/               # 核心配置
│   │   │   ├── config.py       # 配置管理
│   │   │   └── database.py     # 数据库连接
│   │   ├── models/             # 数据模型
│   │   │   ├── translation.py  # 翻译记录模型
│   │   │   └── segment.py      # 段落模型
│   │   ├── parsers/            # 文件解析器
│   │   │   ├── pdf_parser.py
│   │   │   ├── docx_parser.py
│   │   │   ├── markdown_parser.py
│   │   │   └── web_parser.py
│   │   └── services/           # 业务逻辑
│   │       └── translation/
│   │           ├── service.py  # 翻译服务
│   │           └── providers/  # AI 提供商
│   │               ├── openai.py
│   │               ├── zhipu.py
│   │               ├── deepseek.py
│   │               └── qwen.py
│   └── requirements.txt
│
├── data/                        # 数据目录
│   ├── uploads/                # 上传文件
│   ├── exports/                # 导出文件
│   └── translation.db          # SQLite 数据库
│
├── .env.example                # 环境变量模板
├── .gitignore                  # Git 忽略文件
├── LICENSE                     # MIT 许可证
├── README.md                   # 项目文档
├── CONTRIBUTING.md             # 贡献指南
├── CODE_OF_CONDUCT.md          # 行为准则
├── SECURITY.md                 # 安全政策
└── CHANGELOG.md                # 更新日志
```

---

## 📖 使用说明

### 基本流程

1. **上传或输入内容**
   - 拖拽文件到上传区域
   - 或点击选择 PDF、Word、Markdown 文件
   - 或输入网页 URL

2. **配置翻译选项**
   - 选择目标语言（默认：英文）
   - 选择 AI 模型（默认：按优先级自动选择）
   - 可在设置页配置模型优先级

3. **开始翻译**
   - 点击"开始翻译"按钮
   - 实时查看翻译进度
   - 流式输出，无需等待

4. **查看结果**
   - **原始视图**: 100% 还原 Markdown 格式
   - **段落视图**: 源文本和译文对齐显示
   - 点击源段落可高亮对应翻译

5. **编辑和重译**
   - 鼠标悬停在段落上
   - 点击刷新图标重新翻译该段
   - 可选择不同模型重译

6. **保存和导出**
   - 翻译自动保存到历史记录
   - 在历史页面查看所有翻译
   - 导出为 Markdown 或纯文本

### 高级功能

#### 模型优先级配置

在设置页面配置模型优先级：

1. 进入"设置"页面
2. 配置各个 AI 模型的 API Key
3. 拖拽调整模型优先级
4. 系统将按优先级自动选择可用模型

#### 翻译记忆

系统自动缓存翻译结果：
- 相同内容无需重复请求 API
- 节省成本和时间
- 可在数据库中查看缓存

#### API 集成

通过 REST API 使用翻译服务：

```bash
# 翻译文本
curl -X POST "http://localhost:8000/api/translate" \
  -H "Content-Type: application/json" \
  -d '{
    "content": "Hello, World!",
    "target_language": "zh",
    "provider": "deepseek"
  }'

# 上传文件翻译
curl -X POST "http://localhost:8000/api/translate/file" \
  -F "file=@document.pdf" \
  -F "target_language=zh"
```

完整 API 文档：http://localhost:8000/docs

---

## 🎯 路线图

### 近期计划 (v0.2)
- [ ] 支持更多 AI 模型（Claude、Gemini）
- [ ] 批量文件翻译
- [ ] 翻译质量评估
- [ ] 导出为多种格式 (PDF, DOCX)

### 中期计划 (v0.3)
- [ ] 翻译术语库
- [ ] 自定义翻译提示词
- [ ] 并行翻译模式
- [ ] Docker 部署支持

### 长期计划 (v1.0)
- [ ] 用户系统和权限管理
- [ ] 团队协作功能
- [ ] 翻译记忆库共享
- [ ] 插件系统

查看 [CHANGELOG.md](CHANGELOG.md) 了解版本历史。

---

## 🔧 故障排除

### 常见问题

**Q: 后端启动失败？**
```bash
# 检查 Python 版本
python --version  # 需要 3.9+

# 重新安装依赖
pip install -r requirements.txt --force-reinstall
```

**Q: 前端无法连接后端？**
- 确认后端在 8000 端口运行
- 检查前端 API 配置（通常在 `lib/config.ts`）
- 查看浏览器控制台错误信息

**Q: PDF 解析失败？**
- 确保安装了 `pymupdf` 和 `pdfplumber`
- 某些加密 PDF 可能无法解析
- 尝试使用其他格式（如转换为 Word）

**Q: AI 翻译无响应？**
- 检查 API Key 是否正确配置
- 验证网络连接和 API 可用性
- 查看后端日志 (`uvicorn` 输出)

**Q: 模型选择无效？**
- 确认对应的 API Key 已配置
- 检查模型名称是否正确
- 查看设置页面的模型状态

### 获取帮助

- 📖 查看 [API 文档](http://localhost:8000/docs)
- 🐛 提交 [Issue](https://github.com/TaylorChen/translation/issues)
- 💬 参与 [Discussions](https://github.com/TaylorChen/translation/discussions)

---

## 🤝 贡献

我们欢迎所有形式的贡献！

### 贡献方式

- 🐛 **报告 Bug** - 提交详细的 Issue
- ✨ **提出功能** - 分享您的想法
- 📝 **改进文档** - 修正错误或添加示例
- 💻 **提交代码** - 修复 Bug 或添加新功能

### 开始贡献

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'feat: Add AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

详细指南请查看 [CONTRIBUTING.md](CONTRIBUTING.md)。

### 贡献者

感谢所有贡献者！

<!-- 
<a href="https://github.com/TaylorChen/translation/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=TaylorChen/translation" />
</a>
-->

---

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

### 第三方许可

本项目使用了以下开源软件：
- FastAPI (MIT)
- Next.js (MIT)
- OpenAI SDK (Apache 2.0)
- 其他依赖见 `requirements.txt` 和 `package.json`

---

## 🙏 致谢

- [FastAPI](https://fastapi.tiangolo.com/) - 现代化的 Python Web 框架
- [Next.js](https://nextjs.org/) - React 全栈框架
- [OpenAI](https://openai.com/) - GPT 模型
- [智谱AI](https://www.zhipuai.cn/) - GLM 模型
- [DeepSeek](https://www.deepseek.com/) - DeepSeek 模型
- [阿里云](https://www.aliyun.com/) - 通义千问

---

## 📮 联系方式

- **Issues**: [GitHub Issues](https://github.com/TaylorChen/translation/issues)
- **Discussions**: [GitHub Discussions](https://github.com/TaylorChen/translation/discussions)

---

<div align="center">

**[⬆ 回到顶部](#-ai-翻译平台)**

Made with ❤️ by AI Translation Team

</div>
