# 数学练习生成器

一个面向小学生的智能化数学练习平台，提供题目生成、在线练习、错题管理、进度追踪等一站式服务。

## 项目特点

- 🚀 **快速生成**: 秒级生成各种难度和类型的数学练习题
- 🎯 **智能分析**: 错题本自动分析薄弱点
- 📊 **可视化追踪**: 学习进度和数据统计一目了然
- 💻 **现代化技术栈**: Vue 3 + FastAPI + PostgreSQL
- 📱 **响应式设计**: 支持PC端和移动端

## 技术栈

### 前端
- **框架**: Vue 3 + TypeScript + Vite
- **UI**: Tailwind CSS + shadcn-vue
- **状态管理**: Pinia
- **路由**: Vue Router 4
- **HTTP**: Axios
- **图表**: ECharts (待添加)

### 后端
- **框架**: FastAPI
- **数据库**: PostgreSQL 15
- **ORM**: SQLAlchemy 2.0
- **认证**: JWT
- **包管理**: uv

## 项目结构

\`\`\`
vue-school/
├── frontend/           # 前端项目 (Vue 3)
│   ├── src/
│   │   ├── api/       # API接口
│   │   ├── components/ # 组件
│   │   ├── views/     # 页面视图
│   │   ├── router/    # 路由配置
│   │   ├── stores/    # 状态管理
│   │   └── utils/     # 工具函数
│   └── package.json
├── backend/            # 后端项目 (FastAPI)
│   ├── app/
│   │   ├── api/       # API路由
│   │   ├── core/      # 核心配置
│   │   ├── models/    # 数据模型
│   │   ├── schemas/   # 数据模式
│   │   ├── services/  # 业务逻辑
│   │   └── main.py    # 入口文件
│   └── pyproject.toml
├── database/           # 数据库脚本
│   └── init.sql       # 初始化脚本
├── docs/              # 文档
│   ├── 需求分析文档.md
│   └── 概要设计文档.md
└── scripts/           # 启动脚本
    ├── start-frontend.bat
    └── start-backend.bat
\`\`\`

## 快速开始

### 环境要求

- Node.js >= 18
- Python >= 3.13
- PostgreSQL >= 15
- uv (Python包管理器)

### 1. 克隆项目

\`\`\`bash
git clone <repository-url>
cd vue-school
\`\`\`

### 2. 前端设置

\`\`\`bash
cd frontend
npm install

# 复制环境变量文件
copy .env.example .env

# 启动开发服务器
npm run dev
\`\`\`

前端将运行在 http://localhost:5173

### 3. 后端设置

\`\`\`bash
cd backend

# 使用uv安装依赖 (会自动创建虚拟环境)
uv sync

# 复制环境变量文件
copy .env.example .env

# 修改 .env 中的数据库连接信息

# 启动开发服务器
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
\`\`\`

后端API将运行在 http://localhost:8000
API文档: http://localhost:8000/docs

### 4. 数据库初始化

\`\`\`bash
# 使用psql执行初始化脚本
psql -U postgres -f database/init.sql
\`\`\`

### 使用启动脚本 (Windows)

\`\`\`bash
# 启动前端
scripts\\start-frontend.bat

# 启动后端
scripts\\start-backend.bat
\`\`\`

## 功能模块

### MVP阶段 (当前)

- [x] 项目初始化
- [x] 前端项目搭建
- [x] 后端项目搭建
- [x] 数据库设计
- [ ] 题目生成器
- [ ] PDF导出功能
- [ ] 在线练习模式

### 增强版

- [ ] 错题本功能
- [ ] 学习进度追踪
- [ ] 数据可视化

### 商业化

- [ ] 用户系统
- [ ] 会员体系
- [ ] 教师班级管理

## 开发规范

### Git提交规范

\`\`\`
feat: 新功能
fix: 修复bug
docs: 文档更新
style: 代码格式调整
refactor: 代码重构
test: 测试相关
chore: 构建/工具配置
\`\`\`

### 代码规范

- 前端: ESLint + Prettier
- 后端: Black + isort (待配置)

## 文档

- [需求分析文档](./docs/需求分析文档.md)
- [概要设计文档](./docs/概要设计文档.md)
- [更新日志](./UPDATE.md)

## License

MIT

## 联系方式

如有问题，请提交 Issue。