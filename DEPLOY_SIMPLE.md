# 一键部署指南（个人使用版）

> 这是简化版的 Docker 部署方案，适合个人测试和开发使用。

## 🚀 快速开始

### 方式一：使用部署脚本（推荐）

```bash
# 赋予脚本执行权限
chmod +x deploy.sh

# 运行部署脚本
./deploy.sh
```

### 方式二：手动部署

```bash
# 1. 创建环境变量文件（首次部署）
cp .env.example .env

# 2. 构建并启动所有服务
docker compose up -d --build

# 3. 查看服务状态
docker compose ps
```

## 📍 访问地址

部署成功后，可以通过以下地址访问：

- **前端应用**: http://localhost:3000
- **后端 API 文档**: http://localhost:8000/docs
- **后端健康检查**: http://localhost:8000/health

如果在远程服务器上部署，请将 `localhost` 替换为服务器 IP 地址。

## 🔧 常用命令

### 查看服务日志
```bash
# 查看所有服务日志
docker compose logs -f

# 只查看后端日志
docker compose logs -f backend

# 只查看前端日志
docker compose logs -f frontend
```

### 管理服务
```bash
# 停止服务
docker compose down

# 重启服务
docker compose restart

# 重启单个服务
docker compose restart backend
docker compose restart frontend
```

### 清理和重建
```bash
# 停止并删除所有容器
docker compose down

# 完全重建（删除旧镜像）
docker compose down --rmi all
docker compose up -d --build
```

## ⚙️ 环境变量配置

编辑 `.env` 文件来配置应用：

```bash
# 安全密钥（生产环境请务必修改！）
SECRET_KEY=your-secret-key-here

# OpenAI API 配置（可选，用于 AI 助教功能）
OPENAI_API_KEY=sk-xxx
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-4o-mini
```

**生成安全的 SECRET_KEY**：
```bash
openssl rand -hex 32
```

## 🔥 防火墙配置

如果在服务器上部署，需要开放端口：

### Ubuntu/Debian (ufw)
```bash
sudo ufw allow 3000/tcp
sudo ufw allow 8000/tcp
```

### CentOS/RHEL (firewalld)
```bash
sudo firewall-cmd --permanent --add-port=3000/tcp
sudo firewall-cmd --permanent --add-port=8000/tcp
sudo firewall-cmd --reload
```

## 📦 数据备份

### 备份数据库
```bash
# 数据库文件位置
./backend/data/mathdb.db

# 备份命令
cp ./backend/data/mathdb.db ./backup/mathdb_$(date +%Y%m%d).db
```

### 恢复数据库
```bash
# 停止服务
docker compose down

# 恢复数据库文件
cp ./backup/mathdb_20251010.db ./backend/data/mathdb.db

# 重启服务
docker compose up -d
```

## 🐛 故障排查

### 1. 前端无法访问
```bash
# 检查容器状态
docker compose ps

# 查看前端日志
docker compose logs frontend

# 检查端口占用
netstat -tulpn | grep 3000
```

### 2. API 请求失败
```bash
# 检查后端健康状态
curl http://localhost:8000/health

# 查看后端日志
docker compose logs backend

# 检查容器网络
docker network ls
docker network inspect vue-school_vue-school-network
```

### 3. 数据库错误
```bash
# 进入后端容器
docker exec -it vue-school-backend bash

# 检查数据库文件
ls -la /app/data/

# 手动初始化数据库
uv run python init_db.py

# 退出容器
exit
```

### 4. 端口被占用
```bash
# 修改端口（编辑 docker-compose.yml）
services:
  frontend:
    ports:
      - "3001:3000"  # 改为 3001
  backend:
    ports:
      - "8001:8000"  # 改为 8001
```

## 🔄 更新应用

```bash
# 1. 拉取最新代码
git pull

# 2. 重新构建并启动
docker compose up -d --build

# 3. 查看日志确认启动成功
docker compose logs -f
```

## 📊 服务架构

```
┌─────────────────┐
│   用户浏览器     │
└────────┬────────┘
         │
         ├─────────────────┐
         │                 │
         ▼                 ▼
   ┌─────────┐       ┌─────────┐
   │ Frontend│       │ Backend │
   │  :3000  │◀─────▶│  :8000  │
   │ (Vite)  │       │(FastAPI)│
   └─────────┘       └────┬────┘
                          │
                          ▼
                     ┌─────────┐
                     │ SQLite  │
                     │Database │
                     └─────────┘
```

## 🎯 与生产部署的区别

### 当前方案（个人使用）
- ✅ 一个命令启动
- ✅ 自动初始化数据库
- ✅ 开发模式运行（支持热更新）
- ❌ 性能较差（未优化）
- ❌ 占用资源较多

### 生产部署方案
如果需要用于生产环境，请参考 `DOCKER_DEPLOY.md`，使用 Nginx + 静态文件部署。

## 💡 提示

1. **首次启动较慢**: Docker 需要下载镜像和构建容器，请耐心等待
2. **数据持久化**: 数据库文件保存在 `./backend/data/` 目录，删除容器不会丢失数据
3. **日志查看**: 如果遇到问题，先查看日志 `docker compose logs -f`
4. **端口冲突**: 如果 3000 或 8000 端口被占用，修改 `docker-compose.yml` 中的端口映射

## 📚 更多资源

- [完整部署文档](./DOCKER_DEPLOY.md) - 生产环境部署指南
- [开发指南](./CLAUDE.md) - 项目开发说明
- [更新日志](./UPDATE.md) - 项目更新记录
