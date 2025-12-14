# AI 翻译平台

一个现代化的 AI 翻译平台，支持多格式文档和网页翻译，提供流式输出和富文本格式保留。

## ✨ 功能特性

- **多格式支持** - PDF、Word、Markdown、网页 URL
- **多模型支持** - 智谱 GLM-4、DeepSeek、通义千问、OpenAI GPT
- **富文本保留** - 使用 Markdown 保留粗体、斜体、链接、图片等格式
- **流式翻译** - 实时显示翻译进度
- **双视图模式** - 原始视图 100% 还原 + 段落视图对齐翻译
- **源译高亮** - 点击源段落高亮对应翻译
- **重新翻译** - 悬停显示按钮，支持单段落重新翻译
- **模型选择** - 界面直接选择翻译模型
- **翻译记忆** - 自动缓存翻译结果

## 🛠 技术栈

| 层级 | 技术 |
|------|------|
| 前端 | Next.js 14 + TypeScript + ReactMarkdown |
| 后端 | Python FastAPI |
| 数据库 | SQLite (可切换 MySQL) |
| AI | 智谱、DeepSeek、通义千问、OpenAI |

## 🚀 快速开始

### 1. 克隆项目

```bash
git clone <repository-url>
cd translation
```

### 2. 安装依赖

```bash
# 后端
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 前端
cd ../frontend
npm install
```

### 3. 配置环境变量

```bash
cp .env.example .env
```

编辑 `.env` 文件，填入 AI API Keys：

```env
ZHIPU_API_KEY=your_zhipu_api_key
DEEPSEEK_API_KEY=your_deepseek_api_key
QWEN_API_KEY=your_qwen_api_key
OPENAI_API_KEY=your_openai_api_key
```

### 4. 启动服务

```bash
# 终端 1 - 启动后端
cd backend
source .venv/bin/activate
uvicorn app.main:app --reload --port 8000

# 终端 2 - 启动前端
cd frontend
npm run dev
```

访问 http://localhost:3000

## 📁 项目结构

```
translation/
├── frontend/                 # Next.js 前端
│   ├── src/
│   │   ├── app/             # 页面
│   │   ├── components/      # 组件
│   │   └── ...
│   └── package.json
├── backend/                  # FastAPI 后端
│   ├── app/
│   │   ├── api/             # API 路由
│   │   ├── models/          # 数据模型
│   │   ├── parsers/         # 文件解析器
│   │   └── services/        # 业务逻辑
│   └── requirements.txt
└── README.md
```

## 📖 使用说明

1. **上传文件或输入 URL** - 支持 PDF、Word、网页链接
2. **选择翻译语言** - 支持中/英/日/韩
3. **选择翻译模型** - 可选择智谱、DeepSeek 等
4. **开始翻译** - 实时查看翻译进度
5. **查看双视图** - 原始视图和段落视图切换
6. **重新翻译** - 悬停在翻译段落上点击刷新按钮

## 📝 API 文档

启动后端后访问：http://localhost:8000/docs

## 📄 License

MIT License
