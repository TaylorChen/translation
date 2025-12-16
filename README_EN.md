<div align="center">

# 🌐 AI Translation Platform

<p align="center">
  <strong>A modern AI-powered translation platform</strong><br>
  Support for multi-format document and web page translation with streaming output and rich text format preservation
</p>

<p align="center">
  <a href="#✨-features">Features</a> •
  <a href="#🚀-quick-start">Quick Start</a> •
  <a href="#📖-usage">Usage</a> •
  <a href="#🛠-tech-stack">Tech Stack</a> •
  <a href="#🤝-contributing">Contributing</a> •
  <a href="#📄-license">License</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-blue.svg" alt="Python Version">
  <img src="https://img.shields.io/badge/Next.js-16.0-black.svg" alt="Next.js Version">
  <img src="https://img.shields.io/badge/FastAPI-0.104+-green.svg" alt="FastAPI Version">
  <img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License">
  <img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="PRs Welcome">
</p>

> 📖 **[中文文档](README.md)** | **English Documentation**

</div>

---

## ✨ Features

### 📄 Multi-Format Support
- **Document Translation** - PDF, Word (.docx), Markdown (.md)
- **Web Translation** - Direct URL input for web page translation
- **Text Translation** - Paste text directly for translation

### 🤖 Multiple AI Models
- **Zhipu AI** - GLM-4 series models
- **DeepSeek** - Cost-effective translation
- **Qwen** - Alibaba Cloud Qwen series
- **OpenAI** - GPT-4/GPT-3.5
- **Moonshot** - Kimi AI support

### 🎨 Smart Format Preservation
- ✅ **Markdown Rich Text** - Preserve bold, italic, links, images
- ✅ **Paragraph Structure** - Maintain original paragraph hierarchy
- ✅ **Code Blocks** - Keep code formatting untranslated
- ✅ **Lists and Tables** - Maintain original structure

### ⚡ Advanced Features
- **Streaming Translation** 🌊 - Real-time progress display
- **Dual View Mode** 👀 - Original view + paragraph alignment view
- **Source-Translation Linking** 🎯 - Click source to highlight translation
- **Single Paragraph Retranslation** 🔄 - Hover to show retranslate button
- **Model Switching** 🔀 - Select and configure models directly from UI
- **Translation Memory** 💾 - Auto-cache for efficiency
- **History Records** 📜 - View and export translation history
- **Batch Export** 📤 - Export as Markdown/TXT

### 🌍 Multi-Language Support
Chinese • English • Japanese • Korean • French • German • Spanish • Russian • Arabic • Portuguese

---

## 🚀 Quick Start

### Prerequisites

- **Python** 3.9 or higher
- **Node.js** 18 or higher
- **npm** or **pnpm**

### Installation

#### 1️⃣ Clone the Repository

```bash
git clone https://github.com/TaylorChen/translation.git
cd translation
```

#### 2️⃣ Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# macOS/Linux:
source .venv/bin/activate
# Windows:
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

#### 3️⃣ Frontend Setup

```bash
cd ../frontend

# Install dependencies
npm install
# or use pnpm
pnpm install
```

#### 4️⃣ Configure Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit the `.env` file with your API keys:

```env
# AI Provider API Keys (configure at least one)
ZHIPU_API_KEY=your_zhipu_api_key_here
DEEPSEEK_API_KEY=your_deepseek_api_key_here
QWEN_API_KEY=your_qwen_api_key_here
OPENAI_API_KEY=your_openai_api_key_here

# Database (SQLite by default)
DATABASE_URL=sqlite:///./data/translation.db

# File Storage
UPLOAD_DIR=./data/uploads
EXPORT_DIR=./data/exports
MAX_FILE_SIZE=52428800

# Server Configuration
HOST=0.0.0.0
PORT=8000
DEBUG=true
```

#### 5️⃣ Start Services

**Terminal 1 - Start Backend:**

```bash
cd backend
source .venv/bin/activate  # Windows: .venv\Scripts\activate
uvicorn app.main:app --reload --port 8000
```

**Terminal 2 - Start Frontend:**

```bash
cd frontend
npm run dev
```

#### 6️⃣ Access Application

- **Frontend UI**: http://localhost:3000
- **API Documentation**: http://localhost:8000/docs
- **Alternative API Docs**: http://localhost:8000/redoc

---

## 📖 Usage

### Basic Workflow

1. **Upload or Input Content**
   - Drag and drop files to upload area
   - Or click to select PDF, Word, Markdown files
   - Or enter a web page URL

2. **Configure Translation Options**
   - Select target language (default: English)
   - Select AI model (default: auto-select by priority)
   - Configure model priority in settings page

3. **Start Translation**
   - Click "Start Translation" button
   - View translation progress in real-time
   - Streaming output, no waiting needed

4. **View Results**
   - **Original View**: 100% Markdown format restoration
   - **Paragraph View**: Source and translation aligned display
   - Click source paragraph to highlight corresponding translation

5. **Edit and Retranslate**
   - Hover over paragraphs
   - Click refresh icon to retranslate that paragraph
   - Choose different models for retranslation

6. **Save and Export**
   - Translations auto-saved to history
   - View all translations in history page
   - Export as Markdown or plain text

---

## 🛠 Tech Stack

### Frontend
- **Framework**: Next.js 16 (App Router)
- **Language**: TypeScript
- **Styling**: TailwindCSS 4
- **State Management**: Zustand
- **Data Fetching**: TanStack Query (React Query)
- **Markdown**: react-markdown + remark-gfm
- **Icons**: Lucide React

### Backend
- **Framework**: FastAPI
- **ORM**: SQLAlchemy 2.0
- **Database**: SQLite (supports MySQL)
- **Cache**: Redis (optional)
- **Async**: asyncio + aiosqlite

### Document Parsing
- **PDF**: pymupdf, pdfplumber
- **Word**: python-docx
- **Web**: BeautifulSoup4, Playwright

### AI Integration
- OpenAI SDK
- Zhipu AI SDK (zhipuai)
- Alibaba Cloud Dashscope (Qwen)
- Custom DeepSeek adapter

---

## 🤝 Contributing

We welcome all forms of contribution!

### Ways to Contribute

- 🐛 **Report Bugs** - Submit detailed issues
- ✨ **Suggest Features** - Share your ideas
- 📝 **Improve Documentation** - Fix errors or add examples
- 💻 **Submit Code** - Fix bugs or add new features

### Getting Started

1. Fork this repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'feat: Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines.

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- [FastAPI](https://fastapi.tiangolo.com/) - Modern Python web framework
- [Next.js](https://nextjs.org/) - React full-stack framework
- [OpenAI](https://openai.com/) - GPT models
- [Zhipu AI](https://www.zhipuai.cn/) - GLM models
- [DeepSeek](https://www.deepseek.com/) - DeepSeek models
- [Alibaba Cloud](https://www.aliyun.com/) - Qwen models

---

<div align="center">

**[⬆ Back to Top](#-ai-translation-platform)**

Made with ❤️ by AI Translation Team

</div>
