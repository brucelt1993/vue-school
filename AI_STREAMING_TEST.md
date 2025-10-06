# AI流式输出与Markdown渲染测试指南

## 功能概述

本次更新为AI错题解析功能增加了三项重要特性:
1. **流式输出(SSE)** - 实时逐字显示AI响应
2. **Markdown渲染** - 支持富文本格式显示
3. **布局优化** - AI讲解面板移至右侧,sticky定位

## 启动服务

### 后端服务
```bash
cd backend
uv run uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### 前端服务
```bash
cd frontend
npm run dev
```

## 测试步骤

### 1. 登录系统
- 访问: `http://localhost:5173/login` (或前端实际端口)
- 账号: `bruce`
- 密码: `bruceluo`

### 2. 进入在线练习
- 点击导航栏"在线练习"
- 或直接访问: `http://localhost:5173/practice`

### 3. 配置练习参数
- 年级: 选择任意年级(建议一年级,题目简单)
- 运算类型: 选择"加法"
- 数值范围: 选择"10以内"
- 题目数量: 选择"10题"
- 点击"🚀 开始练习"

### 4. 触发AI讲解
- **故意答错一道题** (例如: 3+5=?,输入7而不是8)
- 点击"提交答案"
- 看到"回答错误"提示后,观察是否出现"🤖 AI讲解"按钮

### 5. 测试流式输出
点击"🤖 AI讲解"按钮后,观察:
- ✅ **右侧是否出现紫色AI面板** (之前是在中间)
- ✅ **是否先显示加载动画** ("AI老师正在认真思考...")
- ✅ **文字是否逐字逐句出现** (流式输出效果)
- ✅ **是否类似ChatGPT的打字机效果**

### 6. 测试Markdown渲染
AI讲解完成后,检查格式:
- ✅ **标题是否加粗显示** (如果AI输出包含 `## 标题`)
- ✅ **列表是否正确渲染** (如果AI输出包含 `- 列表项`)
- ✅ **代码块是否有灰色背景** (如果AI输出包含 `` `代码` ``)
- ✅ **emoji是否正常显示** (AI通常会使用✓、💡、👉等)

### 7. 测试布局响应
- ✅ **左侧答题区域是否变窄** (从全屏变为约60%宽度)
- ✅ **右侧AI面板是否占约40%宽度**
- ✅ **滚动页面时,AI面板是否保持可见** (sticky定位)
- ✅ **切换到下一题后,AI面板是否消失** (自动清空状态)

## 预期效果示例

### AI讲解内容示例(Markdown格式)
```markdown
## 错误分析 ❌

你的答案是 **7**,正确答案是 **8**。

### 错误原因 💡
看起来你在计算时少加了1,可能是:
- 计算时数错了
- 进位时出现了问题

### 正确做法 ✓

让我们一起来算：
1. 从3开始数
2. 再往后数5个数：4、5、6、7、8
3. 所以答案是 **8**

👉 小提示：可以用手指帮助计数哦！

加油！💪 下次一定能做对！
```

### 流式输出时间线
```
0.0s: 显示加载动画
0.5s: "## 错误分析"
0.8s: " ❌"
1.0s: "\n\n你的答案是"
1.2s: " **7**"
... (逐字显示)
3.5s: 全部内容显示完成
```

## 常见问题排查

### 问题1: AI面板没有出现在右侧
**检查**: Practice.vue第127-259行的grid布局
```vue
<div class="grid grid-cols-12 gap-6">
  <div :class="aiExplanation || loadingAI ? 'col-span-7' : 'col-span-12'">
    <!-- 左侧答题区 -->
  </div>
  <div v-if="aiExplanation || loadingAI" class="col-span-5">
    <!-- 右侧AI面板 -->
  </div>
</div>
```

### 问题2: 没有流式输出效果
**检查**:
1. `Practice.vue`中的`useStreamMode`是否为`true` (第551行)
2. 是否调用了`getAIExplanationStream()`方法
3. 浏览器Network标签,确认请求的是`/ai/explain-error-stream`

### 问题3: Markdown没有正确渲染
**检查**:
1. `marked`库是否正确安装: `npm list marked`
2. `renderedExplanation` computed是否正确定义 (第772行)
3. CSS样式是否正确加载 (第776-842行)

### 问题4: AI返回错误
**检查后端配置**:
```bash
# backend/.env
OPENAI_API_KEY=your-api-key  # 确认有效
OPENAI_BASE_URL=https://d26wut1rbac2k7.cloudfront.net/v1  # 确认可访问
OPENAI_MODEL=gpt-4o  # 确认模型名称正确
```

**测试AI健康状态**:
```bash
curl http://localhost:8000/api/v1/ai/health
```

预期响应:
```json
{
  "configured": true,
  "initialized": true,
  "model": "gpt-4o",
  "base_url": "https://d26wut1rbac2k7.cloudfront.net/v1",
  "status": "healthy"
}
```

## 性能指标

- **流式输出延迟**: <500ms 首字节响应
- **完整响应时间**: 2-5秒(取决于AI服务)
- **Markdown渲染**: <50ms
- **布局切换**: 即时(CSS transition)

## 浏览器兼容性

- ✅ Chrome 90+
- ✅ Edge 90+
- ✅ Firefox 88+
- ✅ Safari 14+

## 技术细节

### SSE事件格式
```
data: ## 错误分析
data:  ❌
data:

data: 你的答案是
data: [DONE]
```

### Markdown转HTML
```typescript
marked("## 标题\n\n**粗体**")
// => "<h2>标题</h2><p><strong>粗体</strong></p>"
```

### 响应式布局类
```html
<!-- AI未激活 -->
<div class="col-span-12">...</div>

<!-- AI激活后 -->
<div class="col-span-7">...</div>  <!-- 左侧 -->
<div class="col-span-5">...</div>  <!-- 右侧 -->
```

## 下一步优化建议

1. **性能优化**
   - 实现请求取消(用户切换题目时)
   - 添加AI响应缓存
   - 优化大量文字渲染

2. **功能增强**
   - 支持用户选择流式/非流式模式
   - 添加"复制AI讲解"按钮
   - 支持AI讲解语音朗读

3. **用户体验**
   - 添加打字机音效
   - 优化移动端布局
   - 支持深色模式

## 联系方式

如有问题,请查看:
- 后端日志: `backend/`目录下的日志文件
- 前端控制台: 浏览器开发者工具Console标签
- 网络请求: 浏览器开发者工具Network标签

---

**测试完成标志**: 当你能看到AI文字逐字在右侧紫色面板中出现,且格式渲染正确,说明所有功能正常! 🎉
