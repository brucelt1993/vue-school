# 后端 Dockerfile
FROM python:3.13-slim

# 设置工作目录
WORKDIR /app

# 安装uv（使用pip方式，更可靠）
RUN pip install --no-cache-dir uv

# 配置 uv 使用系统 Python
ENV UV_PYTHON_PREFERENCE=only-system
ENV UV_PYTHON=/usr/local/bin/python

# 复制依赖文件
COPY pyproject.toml uv.lock* ./

# 创建虚拟环境并安装依赖
RUN uv venv && \
    uv sync --no-dev

# 复制应用代码
COPY . .

# 创建数据目录
RUN mkdir -p /app/data

# 赋予启动脚本执行权限
RUN chmod +x start.sh

# 暴露端口
EXPOSE 8000

# 启动命令（自动初始化数据库）
CMD ["./start.sh"]
