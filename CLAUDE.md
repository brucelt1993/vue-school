# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 项目概述

这是一个面向小学生的智能化数学练习平台，采用前后端分离架构：
- **前端**: Vue 3 + TypeScript + Vite + Tailwind CSS
- **后端**: FastAPI + SQLAlchemy 2.0 + SQLite
- **特性**: 题目生成、在线练习、错题本、进度追踪、AI助教

## 开发环境要求

- Node.js v22.13.0
- Python 3.13.2
- uv (Python包管理器)

## 常用命令

### 前端 (frontend/)

```bash
# 安装依赖
npm install

# 启动开发服务器 (http://localhost:5173)
npm run dev

# 类型检查
npm run type-check

# 构建生产版本
npm run build

# 预览生产构建
npm preview
```

### 后端 (backend/)

```bash
# 使用uv安装依赖（自动创建虚拟环境）
uv sync

# 启动开发服务器 (http://localhost:8000)
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# API文档: http://localhost:8000/docs
```

### Windows 启动脚本

```bash
# 启动前端
scripts\start-frontend.bat

# 启动后端
scripts\start-backend.bat
```

## 项目架构

### 后端架构 (backend/app/)

采用分层架构设计：

```
app/
├── api/v1/              # API路由层
│   ├── auth.py          # 认证相关 (登录/注册)
│   ├── users.py         # 用户管理
│   ├── questions.py     # 题目生成
│   ├── practices.py     # 练习记录
│   ├── exams.py         # 试卷生成
│   ├── wrong_questions.py  # 错题本
│   ├── progress.py      # 学习进度
│   └── ai.py            # AI助教
├── core/                # 核心配置
│   ├── config.py        # 配置管理 (Settings类)
│   ├── database.py      # 数据库连接 (SQLAlchemy引擎)
│   ├── security.py      # JWT认证
│   └── dependencies.py  # 依赖注入
├── models/              # SQLAlchemy数据模型
│   ├── user.py          # 用户模型
│   ├── practice.py      # 练习记录模型
│   └── exam.py          # 试卷模型
├── schemas/             # Pydantic数据模式 (请求/响应)
├── services/            # 业务逻辑层
│   ├── question_generator.py  # 题目生成算法
│   ├── exam_generator.py      # 试卷生成
│   ├── pdf_generator.py       # PDF导出 (ReportLab)
│   ├── ai_tutor.py            # AI助教 (OpenAI集成)
│   ├── answer_validator.py    # 答案验证
│   └── auth_service.py        # 认证服务
├── repositories/        # 数据访问层
└── config/              # 配置文件
    ├── exam_templates.py      # 试卷模板配置
    └── grade_practices.py     # 年级练习配置
```

**关键设计模式**:
- **依赖注入**: 使用 `get_db()` 获取数据库会话
- **分层架构**: API路由 → Services → Models → Database
- **配置管理**: 通过 `app.core.config.Settings` 类管理环境变量

### 前端架构 (frontend/src/)

```
src/
├── api/                 # API接口封装
│   ├── request.ts       # Axios实例配置 (拦截器、认证)
│   ├── auth.ts          # 认证API
│   ├── question.ts      # 题目API
│   ├── practice.ts      # 练习API
│   ├── exam.ts          # 试卷API
│   ├── wrongQuestion.ts # 错题本API
│   ├── progress.ts      # 进度API
│   └── ai.ts            # AI助教API
├── components/          # Vue组件
├── views/               # 页面视图
│   ├── Home.vue         # 首页
│   ├── Login.vue        # 登录
│   ├── Register.vue     # 注册
│   ├── Generator.vue    # 题目生成器
│   ├── Practice.vue     # 在线练习
│   ├── ExamGenerator.vue # 试卷生成
│   ├── WrongBook.vue    # 错题本
│   ├── Progress.vue     # 学习进度
│   └── User.vue         # 用户中心
├── router/              # Vue Router配置
│   └── index.ts         # 路由定义 + 认证守卫
├── stores/              # Pinia状态管理
│   ├── auth.ts          # 认证状态
│   ├── user.ts          # 用户信息
│   └── theme.ts         # 主题设置
└── composables/         # 组合式函数
    └── useToast.ts      # Toast通知
```

**关键机制**:
- **认证流程**: JWT token存储在localStorage，通过Axios拦截器自动添加到请求头
- **路由守卫**: `router.beforeEach` 检查 `requiresAuth` 和 `guest` meta标签
- **API基础URL**: 通过 `VITE_API_BASE_URL` 环境变量配置

## 数据库

**当前使用**: SQLite (开发环境)
- 数据库文件: `backend/data/mathdb.db`
- 配置位置: `backend/app/core/config.py` 中的 `DATABASE_URL`

**注意**: README提到PostgreSQL，但实际代码使用SQLite。如需切换到PostgreSQL，需修改 `DATABASE_URL` 并安装 `psycopg2-binary`。

## 环境变量配置

### 后端 (backend/.env)

```bash
DATABASE_URL=sqlite:///./data/mathdb.db
SECRET_KEY=your-secret-key-change-this-in-production
ALLOWED_ORIGINS=http://localhost:5173,http://localhost:3000
OPENAI_API_KEY=your-openai-api-key  # AI助教功能需要
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-4o-mini
```

### 前端 (frontend/.env)

```bash
VITE_API_BASE_URL=http://localhost:8000/api/v1
```

## 核心功能模块

### 1. 题目生成器 (question_generator.py)
- 支持多种题型：加减法、乘除法、混合运算、应用题
- 可配置难度、数量、年级

### 2. 试卷生成 (exam_generator.py)
- 基于模板生成试卷
- 支持PDF导出 (pdf_generator.py 使用 ReportLab)

### 3. AI助教 (ai_tutor.py)
- 集成OpenAI API
- 提供错题讲解、学习建议

### 4. 认证系统
- JWT token认证
- 密码使用bcrypt加密
- 前端自动处理401跳转登录

## 开发注意事项

### 后端开发
- 必须使用 `uv` 管理Python依赖
- 新增API路由需在 `app/main.py` 中注册
- 数据库模型修改后需要手动迁移（当前未配置Alembic自动迁移）
- 所有API响应使用Pydantic schemas验证

### 前端开发
- 使用Composition API编写组件
- API调用统一通过 `src/api/` 目录封装
- 认证状态通过 `useAuthStore()` 管理
- 需要认证的页面在路由中添加 `meta: { requiresAuth: true }`

### 代码规范
- 前端: TypeScript严格模式
- 后端: Python类型提示
- Git提交: 遵循约定式提交 (feat/fix/docs/refactor等)

## 项目状态

当前处于MVP阶段，已完成：
- ✅ 项目初始化
- ✅ 前后端基础架构
- ✅ 用户认证系统
- ✅ 题目生成功能
- ✅ 试卷生成和PDF导出
- ✅ AI助教集成

待开发功能参见 `docs/后续开发计划.md`

## 相关文档

- 需求分析: `docs/需求分析文档.md`
- 概要设计: `docs/概要设计文档.md`
- 数据库说明: `docs/数据库使用说明.md`
- 更新日志: `UPDATE.md`
