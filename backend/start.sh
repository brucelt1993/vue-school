#!/bin/bash
set -e

echo "🚀 启动 Vue School 后端服务..."

# 检查数据库是否存在
if [ ! -f "/app/data/mathdb.db" ]; then
    echo "📦 数据库不存在，开始初始化..."
    uv run python init_db.py
    echo "✅ 数据库初始化完成"
else
    echo "✅ 数据库已存在，跳过初始化"
fi

# 启动 uvicorn
echo "🌐 启动 API 服务器..."
exec uv run uvicorn app.main:app --host 0.0.0.0 --port 8000
