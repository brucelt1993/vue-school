#!/bin/bash

# 数学练习生成器 - 一键部署脚本

set -e

echo "======================================"
echo "  数学练习生成器 - Docker 部署"
echo "======================================"
echo ""

# 颜色定义
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# 检查 Docker 是否安装
if ! command -v docker &> /dev/null; then
    echo -e "${YELLOW}⚠️  Docker 未安装，请先安装 Docker${NC}"
    exit 1
fi

# 检查 Docker Compose 是否安装
if ! command -v docker compose &> /dev/null; then
    echo -e "${YELLOW}⚠️  Docker Compose 未安装，请先安装 Docker Compose${NC}"
    exit 1
fi

# 检查环境变量文件
if [ ! -f .env ]; then
    echo -e "${YELLOW}📝 未找到 .env 文件，从模板创建...${NC}"
    cp .env.example .env
    echo -e "${GREEN}✅ 已创建 .env 文件，请根据需要修改配置${NC}"
fi

# 停止旧容器
echo -e "${BLUE}🛑 停止旧容器...${NC}"
docker compose down

# 构建并启动服务
echo -e "${BLUE}🏗️  构建并启动服务...${NC}"
docker compose up -d --build

# 等待服务启动
echo -e "${BLUE}⏳ 等待服务启动...${NC}"
sleep 5

# 检查服务状态
echo ""
echo -e "${GREEN}✅ 部署完成！${NC}"
echo ""
echo "======================================"
echo "  服务访问地址"
echo "======================================"
echo -e "${GREEN}前端地址:${NC} http://localhost:3000"
echo -e "${GREEN}后端API:${NC} http://localhost:8000/docs"
echo -e "${GREEN}健康检查:${NC} http://localhost:8000/health"
echo ""
echo "======================================"
echo "  常用命令"
echo "======================================"
echo -e "${BLUE}查看日志:${NC} docker compose logs -f"
echo -e "${BLUE}停止服务:${NC} docker compose down"
echo -e "${BLUE}重启服务:${NC} docker compose restart"
echo -e "${BLUE}查看状态:${NC} docker compose ps"
echo ""
