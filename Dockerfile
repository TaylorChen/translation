# 开发部署配置（可选）
# 本文件为未来 Docker 部署预留
# 实际部署前请根据需要调整配置

FROM python:3.11-slim as backend

WORKDIR /app/backend

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# 安装 Python 依赖
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 复制后端代码
COPY backend/ .

# 前端构建阶段
FROM node:18-alpine as frontend

WORKDIR /app/frontend

COPY frontend/package*.json ./
RUN npm ci

COPY frontend/ .
RUN npm run build

# 生产环境
FROM python:3.11-slim

WORKDIR /app

# 复制后端
COPY --from=backend /app/backend ./backend
COPY --from=backend /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages

# 复制前端构建产物
COPY --from=frontend /app/frontend/.next ./frontend/.next
COPY --from=frontend /app/frontend/public ./frontend/public
COPY --from=frontend /app/frontend/package*.json ./frontend/

# 创建数据目录
RUN mkdir -p data/uploads data/exports

# 暴露端口
EXPOSE 8000 3000

# 启动命令（需要进一步配置）
# CMD ["uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
