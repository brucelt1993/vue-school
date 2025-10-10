# 前端 Dockerfile - 构建静态文件
FROM node:22-alpine

WORKDIR /app

# 复制package文件
COPY package*.json ./

# 安装依赖
RUN npm install

# 复制源代码
COPY . .

# 构建生产版本
RUN npm run build

# 暴露3000端口（如果需要预览）
EXPOSE 3000

# 使用vite preview提供静态文件（可选，也可以不启动直接挂载dist目录）
CMD ["npm", "run", "preview", "--", "--host", "0.0.0.0", "--port", "3000"]
