# 贡献指南

感谢您对 AI 翻译平台的关注！我们欢迎任何形式的贡献。

## 如何贡献

### 报告 Bug

如果您发现了 bug，请通过 GitHub Issues 提交，并包含以下信息：

- **问题描述** - 清晰简洁地描述问题
- **复现步骤** - 详细的复现步骤
- **预期行为** - 您期望发生什么
- **实际行为** - 实际发生了什么
- **环境信息** - 操作系统、Python 版本、Node.js 版本等
- **截图** - 如果适用，添加截图帮助说明问题

### 提交功能请求

如果您有新功能的想法：

1. 先检查 Issues 是否已有类似建议
2. 创建新的 Issue，详细描述功能需求
3. 说明为什么这个功能对项目有价值
4. 如果可能，提供使用场景示例

### 提交代码

#### 开发流程

1. **Fork 项目**
   ```bash
   # Fork 后克隆到本地
   git clone https://github.com/TaylorChen/translation.git
   cd translation
   ```

2. **创建分支**
   ```bash
   git checkout -b feature/your-feature-name
   # 或
   git checkout -b fix/your-bug-fix
   ```

3. **设置开发环境**
   ```bash
   # 后端
   cd backend
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   
   # 前端
   cd ../frontend
   npm install
   ```

4. **进行开发**
   - 编写代码
   - 添加/更新测试
   - 确保代码风格一致
   - 更新文档（如有必要）

5. **提交代码**
   ```bash
   git add .
   git commit -m "feat: 添加新功能描述"
   # 或
   git commit -m "fix: 修复某个问题"
   ```

6. **推送到 GitHub**
   ```bash
   git push origin feature/your-feature-name
   ```

7. **创建 Pull Request**
   - 在 GitHub 上创建 PR
   - 填写 PR 模板
   - 等待代码审查

#### Commit 规范

我们使用 [Conventional Commits](https://www.conventionalcommits.org/) 规范：

- `feat:` 新功能
- `fix:` Bug 修复
- `docs:` 文档更新
- `style:` 代码格式（不影响功能）
- `refactor:` 重构（既不是新功能也不是 bug 修复）
- `perf:` 性能优化
- `test:` 添加测试
- `chore:` 构建过程或辅助工具的变动

示例：
```
feat: 添加 Claude AI 模型支持
fix: 修复 PDF 解析中文乱码问题
docs: 更新 README 安装说明
```

#### 代码规范

**Python (后端)**
- 遵循 PEP 8 规范
- 使用类型注解
- 添加文档字符串
- 函数和类命名使用描述性名称

**TypeScript (前端)**
- 使用 ESLint 配置
- 组件使用 TypeScript
- 遵循 React 最佳实践
- 使用有意义的变量名

#### 测试

- 为新功能添加单元测试
- 确保所有测试通过
- 保持测试覆盖率

### 改进文档

文档改进同样重要：

- 修正拼写或语法错误
- 添加示例
- 改进说明清晰度
- 翻译文档

## 开发指南

### 项目结构

```
translation/
├── frontend/          # Next.js 前端
│   ├── src/
│   │   ├── app/      # 页面路由
│   │   ├── components/ # React 组件
│   │   └── lib/      # 工具函数
├── backend/           # FastAPI 后端
│   ├── app/
│   │   ├── api/      # API 路由
│   │   ├── models/   # 数据模型
│   │   ├── parsers/  # 文件解析器
│   │   └── services/ # 业务逻辑
└── data/             # 数据目录
```

### 添加新的 AI 模型

1. 在 `backend/app/services/translation/providers/` 创建新的提供商文件
2. 继承 `BaseTranslationProvider` 类
3. 实现 `translate_stream()` 方法
4. 在 `__init__.py` 中注册提供商
5. 更新配置文件

### 添加新的文件格式支持

1. 在 `backend/app/parsers/` 创建新的解析器
2. 实现解析逻辑，返回标准格式
3. 在 API 路由中添加格式支持
4. 更新前端文件接受类型

## 行为准则

请查看 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

## 许可证

提交代码即表示您同意您的贡献使用 MIT 许可证。

## 问题？

如有疑问，欢迎通过以下方式联系：

- 创建 GitHub Issue
- 参与 Discussions

感谢您的贡献！🎉
