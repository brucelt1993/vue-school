# Docker 部署指南

本文档说明如何使用Docker部署数学练习生成器项目。

## 前置要求

- Docker (>= 20.10)
- Docker Compose (>= 2.0)
- Nginx/Caddy 等 Web 服务器（生产环境）

## 架构说明

本项目采用前后端分离架构：

```
用户请求
  ↓
Nginx/Caddy (你自己配置)
  ├─ 静态文件 → frontend/dist/
  └─ /api/* → http://backend:8000/api/
       ↓
Backend (Docker容器:8000)
  └─ SQLite数据库
```

**前端**：构建后生成静态文件在 `frontend/dist/` 目录
**后端**：运行在Docker容器中，端口8000

## 快速开始

### 1. 准备环境变量

复制环境变量模板：
```bash
cp .env.example .env
```

编辑 `.env` 文件，配置以下内容：
```bash
# 必填：生产环境请务必修改SECRET_KEY
SECRET_KEY=your-very-secret-key-here

# 可选：配置OpenAI API（用于AI助教功能）
OPENAI_API_KEY=sk-xxx
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-4o-mini
```

**生成安全的SECRET_KEY**：
```bash
openssl rand -hex 32
```

### 2. 启动后端服务

```bash
# 启动后端容器
docker-compose up -d backend

# 查看后端日志
docker-compose logs -f backend
```

### 3. 初始化数据库

首次启动需要初始化数据库：
```bash
# 进入后端容器
docker exec -it vue-school-backend bash

# 运行数据库初始化脚本
uv run python init_db.py

# 退出容器
exit
```

### 4. 构建前端静态文件

**方式一：使用Docker构建**
```bash
# 构建前端容器（会自动生成dist目录）
docker-compose up -d frontend

# dist目录会自动挂载到 frontend/dist/
```

**方式二：本地构建**
```bash
cd frontend
npm install
npm run build
# 静态文件生成在 frontend/dist/
```

### 5. 配置Web服务器

**Nginx配置示例** (`nginx.conf`):
```nginx
server {
    listen 80;
    server_name your-domain.com;

    # 前端静态文件
    root /path/to/vue-school/frontend/dist;
    index index.html;

    # SPA路由支持
    location / {
        try_files $uri $uri/ /index.html;
    }

    # API代理到后端
    location /api/ {
        proxy_pass http://localhost:8000/api/;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # 静态资源缓存
    location ~* \.(js|css|png|jpg|jpeg|gif|ico|svg|woff|woff2|ttf|eot)$ {
        expires 1y;
        add_header Cache-Control "public, immutable";
    }
}
```

**Caddy配置示例** (`Caddyfile`):
```caddy
your-domain.com {
    root * /path/to/vue-school/frontend/dist

    # SPA路由
    try_files {path} {path}/ /index.html

    # API代理
    handle /api/* {
        reverse_proxy localhost:8000
    }

    # 静态文件
    file_server

    # 静态资源缓存
    @static {
        path *.js *.css *.png *.jpg *.jpeg *.gif *.ico *.svg *.woff *.woff2 *.ttf *.eot
    }
    header @static Cache-Control "public, max-age=31536000, immutable"
}
```

### 6. 启动Web服务器

**Nginx**:
```bash
# 测试配置
sudo nginx -t

# 重启nginx
sudo systemctl restart nginx
```

**Caddy**:
```bash
# 启动caddy
sudo systemctl restart caddy
```

### 7. 访问应用

- **前端**: http://your-domain.com
- **后端API文档**: http://your-domain.com/api/v1/docs (通过nginx代理)
- **后端健康检查**: http://localhost:8000/health (直接访问)

## 常用命令

### 后端容器管理

```bash
# 启动后端
docker-compose up -d backend

# 停止后端
docker-compose stop backend

# 重启后端
docker-compose restart backend

# 查看日志
docker-compose logs -f backend

# 进入容器
docker exec -it vue-school-backend bash
```

### 前端构建

```bash
# Docker方式构建
docker-compose up -d frontend

# 本地方式构建
cd frontend && npm run build
```

### 查看服务状态

```bash
# 查看所有服务
docker-compose ps

# 查看后端日志
docker-compose logs -f backend

# 查看前端构建日志
docker-compose logs -f frontend
```

## 端口配置

默认端口：
- 后端API: `8000`
- 前端预览: `3000` (可选，仅用于测试)

修改后端端口：
```yaml
# docker-compose.yml
services:
  backend:
    ports:
      - "9000:8000"  # 改为9000端口
```

## 数据持久化

数据库文件保存在 `backend/data/mathdb.db`，容器删除后数据不会丢失。

**备份数据库**：
```bash
docker cp vue-school-backend:/app/data/mathdb.db ./backup/mathdb_$(date +%Y%m%d).db
```

**恢复数据库**：
```bash
docker cp ./backup/mathdb_20251010.db vue-school-backend:/app/data/mathdb.db
docker-compose restart backend
```

## 生产环境部署

### 1. HTTPS配置

**Nginx + Let's Encrypt**:
```bash
# 安装certbot
sudo apt-get install certbot python3-certbot-nginx

# 获取证书
sudo certbot --nginx -d your-domain.com

# 自动续期
sudo certbot renew --dry-run
```

**Caddy自动HTTPS**:
```caddy
# Caddy会自动申请和续期证书
your-domain.com {
    # ...配置...
}
```

### 2. 环境变量安全

```bash
# 使用独立的生产环境配置
cp .env.example .env.production
vim .env.production

# 启动时指定环境文件
docker-compose --env-file .env.production up -d
```

### 3. 资源限制

```yaml
# docker-compose.yml
services:
  backend:
    deploy:
      resources:
        limits:
          cpus: '1'
          memory: 1G
        reservations:
          cpus: '0.5'
          memory: 512M
```

### 4. 日志管理

```yaml
# docker-compose.yml
services:
  backend:
    logging:
      driver: "json-file"
      options:
        max-size: "10m"
        max-file: "3"
```

### 5. 健康检查

```bash
# 检查后端服务
curl http://localhost:8000/health
# 返回: {"status": "ok"}

# 配置监控告警
watch -n 60 'curl -f http://localhost:8000/health || echo "Backend down!"'
```

## 故障排查

### 前端访问404

检查Web服务器配置：
1. 确认root路径指向 `frontend/dist/`
2. 确认配置了 `try_files $uri $uri/ /index.html`

### API请求失败

检查nginx代理配置：
```nginx
location /api/ {
    proxy_pass http://localhost:8000/api/;  # 确保端口正确
}
```

### 后端数据库错误

检查数据目录权限：
```bash
chmod -R 755 backend/data
```

### 容器启动失败

查看详细日志：
```bash
docker-compose logs backend
```

## 更新部署

```bash
# 1. 拉取最新代码
git pull

# 2. 重新构建前端
cd frontend && npm run build

# 3. 重启后端
docker-compose restart backend

# 4. 重启Web服务器
sudo systemctl restart nginx  # 或 caddy
```

## 完整部署示例

### 使用Nginx（推荐）

```bash
# 1. 启动后端
docker-compose up -d backend

# 2. 初始化数据库
docker exec -it vue-school-backend bash
uv run python init_db.py
exit

# 3. 构建前端
cd frontend
npm install
npm run build

# 4. 配置nginx
sudo vim /etc/nginx/sites-available/vue-school
# 粘贴上面的nginx配置示例

# 5. 启用配置
sudo ln -s /etc/nginx/sites-available/vue-school /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx

# 6. 访问应用
curl http://your-domain.com
```

### 使用Caddy

```bash
# 1. 启动后端
docker-compose up -d backend

# 2. 初始化数据库
docker exec -it vue-school-backend bash
uv run python init_db.py
exit

# 3. 构建前端
cd frontend
npm install
npm run build

# 4. 配置Caddy
sudo vim /etc/caddy/Caddyfile
# 粘贴上面的Caddy配置示例

# 5. 重启Caddy
sudo systemctl restart caddy

# 6. 访问应用（自动HTTPS）
curl https://your-domain.com
```

## 性能优化

### Nginx优化

```nginx
# gzip压缩
gzip on;
gzip_vary on;
gzip_min_length 1024;
gzip_types text/plain text/css application/json application/javascript text/xml;

# 连接优化
keepalive_timeout 65;
keepalive_requests 100;

# 缓存配置
open_file_cache max=1000 inactive=20s;
open_file_cache_valid 30s;
```

### 后端优化

```yaml
# docker-compose.yml
services:
  backend:
    environment:
      - WORKERS=4  # 增加worker数量
    deploy:
      resources:
        limits:
          cpus: '2'
          memory: 2G
```

## 监控

### 简单监控脚本

```bash
#!/bin/bash
# monitor.sh

while true; do
    # 检查后端
    if ! curl -f http://localhost:8000/health >/dev/null 2>&1; then
        echo "[$(date)] Backend is down!" | tee -a monitor.log
        # 可以添加告警通知
    fi

    # 检查前端
    if ! curl -f http://localhost >/dev/null 2>&1; then
        echo "[$(date)] Frontend is down!" | tee -a monitor.log
    fi

    sleep 60
done
```

### Docker健康检查

```yaml
# docker-compose.yml
services:
  backend:
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3
```

## 参考配置文件

项目提供了nginx配置示例：`frontend/nginx.conf.example`

根据实际情况修改：
- `server_name`: 你的域名
- `root`: 前端dist目录的绝对路径
- `proxy_pass`: 后端API地址

## 技术栈

- **后端**: Python 3.13 + FastAPI + SQLite
- **前端**: Vue 3 + TypeScript + Vite
- **容器**: Docker + Docker Compose
- **Web服务器**: Nginx/Caddy (自行配置)
- **包管理**: uv (Python), npm (Node.js)
