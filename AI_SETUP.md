# AI错题解析功能使用说明

## 功能介绍

AI错题解析功能集成了OpenAI大语言模型，当学生在在线练习中答错题目时，可以点击"AI讲解"按钮，获得AI老师的详细讲解，包括：

- 错误原因分析
- 正确解题步骤
- 知识点讲解
- 鼓励和提示

## 配置步骤

### 1. 获取OpenAI API Key

#### 方法A：使用官方OpenAI

1. 访问 https://platform.openai.com/
2. 注册并登录账号
3. 进入 API Keys 页面创建新的API Key
4. 复制保存API Key（只显示一次）

#### 方法B：使用国内中转服务（推荐）

国内可以使用第三方OpenAI API中转服务，无需科学上网：

- **CloseAI**: https://api.closeai-asia.com
- **API2D**: https://api.api2d.com
- **其他中转服务**

这些服务通常提供：
- 无需科学上网
- 按需付费，成本更低
- 更稳定的国内访问

### 2. 配置环境变量

编辑 `backend/.env` 文件，配置以下参数：

```bash
# OpenAI配置
OPENAI_API_KEY=your-openai-api-key        # 替换为你的API Key
OPENAI_BASE_URL=https://api.openai.com/v1  # 如使用中转服务，替换为中转URL
OPENAI_MODEL=gpt-4o-mini                   # 推荐使用gpt-4o-mini（性价比高）
OPENAI_TIMEOUT=30                          # API请求超时时间（秒）
```

**配置示例：**

#### 使用官方OpenAI
```bash
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxx
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-4o-mini
```

#### 使用国内中转服务
```bash
OPENAI_API_KEY=sk-xxxxxxxxxxxxx
OPENAI_BASE_URL=https://api.closeai-asia.com/v1
OPENAI_MODEL=gpt-4o-mini
```

### 3. 重启后端服务

配置完成后，重启后端服务以加载新配置：

```bash
cd backend
uv run uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### 4. 验证配置

访问后端API健康检查接口：

```bash
curl http://localhost:8000/api/v1/ai/health
```

正常返回示例：
```json
{
  "configured": true,
  "initialized": true,
  "model": "gpt-4o-mini",
  "base_url": "https://api.openai.com/v1",
  "status": "healthy"
}
```

## 使用方法

1. 进入"在线练习"页面
2. 选择年级、题型等配置
3. 开始练习
4. 答错题目后，界面会显示"AI讲解"按钮
5. 点击按钮，等待AI生成讲解（约3-5秒）
6. 查看AI老师的详细讲解

## 模型选择建议

| 模型 | 特点 | 成本 | 推荐场景 |
|------|------|------|---------|
| **gpt-4o-mini** | ⭐推荐<br>速度快、成本低、质量好 | $0.15/百万tokens | 日常使用 |
| gpt-3.5-turbo | 速度最快、成本最低 | $0.5/百万tokens | 预算极低 |
| gpt-4o | 质量最高、成本较高 | $5/百万tokens | 对质量要求极高 |

**推荐使用 gpt-4o-mini**，性价比最高！

## 成本估算

以 gpt-4o-mini 为例（$0.15/百万tokens）：

- 单次AI讲解约消耗：200-400 tokens
- 成本：约 $0.00003 - $0.00006 (约0.0002-0.0004元人民币)
- 1000次讲解成本：约 $0.03 - $0.06 (约0.2-0.4元人民币)

**非常便宜！**

## 故障排查

### 问题1：点击"AI讲解"按钮无反应或报错

**可能原因：**
- API Key未配置或无效
- BASE_URL配置错误
- 网络连接问题

**解决方法：**
1. 检查 `.env` 文件配置是否正确
2. 访问 `/api/v1/ai/health` 检查服务状态
3. 查看后端日志确认错误信息

### 问题2：AI响应超时

**可能原因：**
- 网络延迟
- API服务负载高

**解决方法：**
1. 增加 `OPENAI_TIMEOUT` 值（如改为60秒）
2. 更换中转服务商
3. 重试请求

### 问题3：AI讲解质量不佳

**解决方法：**
1. 升级模型（如从gpt-3.5-turbo升级到gpt-4o-mini）
2. 调整prompt（修改 `backend/app/services/ai_tutor.py` 中的提示词）

## 技术架构

```
用户点击"AI讲解"
    ↓
前端 (Practice.vue)
    ↓ API请求: /api/v1/ai/explain-error
后端 (ai.py)
    ↓
AI服务 (ai_tutor.py)
    ↓ OpenAI API调用
OpenAI服务器
    ↓ 返回讲解内容
显示给用户
```

## 文件清单

**后端：**
- `backend/app/core/config.py` - 配置管理
- `backend/app/services/ai_tutor.py` - AI错题解析服务
- `backend/app/api/v1/ai.py` - AI API路由
- `backend/.env` - 环境变量配置

**前端：**
- `frontend/src/api/ai.ts` - AI API接口定义
- `frontend/src/views/Practice.vue` - 在线练习页面（集成AI讲解）

## 安全建议

1. **不要将API Key提交到Git仓库**
   - `.env` 文件已被 `.gitignore` 忽略
   - 如需分享代码，使用 `.env.example` 示例文件

2. **定期更换API Key**
   - 如发现异常使用，立即在OpenAI后台撤销并重新生成

3. **设置使用限额**
   - 在OpenAI后台设置月度使用限额，防止滥用

4. **添加速率限制**
   - 生产环境建议添加用户请求频率限制（如每分钟最多3次AI讲解）

## 后续扩展

基于当前AI能力，可以扩展：

1. **智能题目推荐** - 根据错题记录推荐针对性练习
2. **学习报告生成** - AI分析学习数据，生成个性化报告
3. **语音讲解** - 集成TTS（文字转语音），AI语音讲解
4. **批量错题分析** - 一次性分析多个错题，找出共性问题
5. **AI对话助教** - 支持学生提问，AI实时解答

## 联系支持

如有问题，请查看：
- 项目文档：`UPDATE.md`
- API文档：`http://localhost:8000/docs`
- 提交Issue到项目仓库

---

**祝使用愉快！🎉**
