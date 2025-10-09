🎯 高优先级（实用且易实现）

  1. 智能题目推荐 ⭐⭐⭐⭐⭐

  功能描述：
  - 根据错题记录，AI分析薄弱知识点
  - 自动推荐针对性练习题型
  - 个性化难度调整

  实现位置：
  - 错题本页面（WrongBook.vue）添加"智能推荐"按钮
  - 学习进度页面（Progress.vue）显示推荐练习

  技术实现：
  // 前端 API
  const getSmartRecommendation = async () => {
    const res = await axios.post('/api/v1/ai/recommend-practice', {
      wrong_questions: wrongQuestions.value,
      recent_practices: recentPractices.value,
      grade: userGrade.value
    })
    return res.data.recommendations
  }

  # 后端服务
  async def recommend_practice(data: RecommendRequest):
      prompt = f"""
      分析学生的错题记录：
      {data.wrong_questions}
      
      推荐3-5个针对性练习方向，包括：
      1. 薄弱知识点
      2. 建议练习类型
      3. 难度建议
      """
      # 调用OpenAI生成推荐

  优势：
  - 复用现有AI基础设施
  - 提升学习效率
  - 用户价值高

  ---
  2. AI学习报告生成 ⭐⭐⭐⭐⭐

  功能描述：
  - 每周/每月自动生成学习报告
  - AI分析学习趋势和进步
  - 提供个性化学习建议

  实现位置：
  - 学习进度页面（Progress.vue）添加"生成报告"按钮
  - 可导出为PDF或分享

  技术实现：
  // 前端
  const generateReport = async (period: 'week' | 'month') => {
    const res = await axios.post('/api/v1/ai/generate-report', {
      period,
      practices: practiceHistory.value,
      wrong_questions: wrongQuestions.value
    })
    return res.data.report // Markdown格式
  }

  报告内容：
  - 📊 练习统计（总题数、正确率、用时）
  - 📈 进步趋势分析
  - 💪 优势知识点
  - ⚠️ 薄弱环节
  - 🎯 下周学习建议

  优势：
  - 家长和学生都喜欢
  - 可视化学习成果
  - 增强用户粘性

  ---
  3. AI口算验算助手 ⭐⭐⭐⭐

  功能描述：
  - 学生可以拍照上传手写作业
  - AI识别题目和答案
  - 自动批改并给出讲解

  实现位置：
  - 新增"作业批改"页面
  - 支持拍照上传或手动输入

  技术实现：
  # 使用OpenAI Vision API
  async def check_homework(image: UploadFile):
      # 1. 使用GPT-4 Vision识别题目
      response = client.chat.completions.create(
          model="gpt-4o",
          messages=[{
              "role": "user",
              "content": [
                  {"type": "text", "text": "识别图片中的数学题目和答案"},
                  {"type": "image_url", "image_url": {"url": image_url}}
              ]
          }]
      )

      # 2. 验证答案
      # 3. 生成批改报告

  优势：
  - 解放家长批改作业的时间
  - 实用性极强
  - 差异化竞争优势

  ---
  🚀 中优先级（增强体验）

  4. AI对话助教 ⭐⭐⭐⭐

  功能描述：
  - 学生可以随时提问数学问题
  - AI实时解答，支持多轮对话
  - 记录对话历史

  实现位置：
  - 全局悬浮按钮（类似客服）
  - 或在练习页面右下角

  技术实现：
  // 使用流式对话
  const chatWithAI = async (message: string) => {
    const response = await fetch('/api/v1/ai/chat-stream', {
      method: 'POST',
      body: JSON.stringify({
        message,
        history: chatHistory.value,
        context: currentQuestion.value
      })
    })
    // 流式接收回复
  }

  优势：
  - 提供即时帮助
  - 增强互动性
  - 类似"AI家教"

  ---
  5. 错题举一反三 ⭐⭐⭐⭐

  功能描述：
  - 针对错题，AI自动生成3-5道类似题目
  - 帮助学生巩固薄弱知识点
  - 支持难度递进

  实现位置：
  - 错题本页面，每道错题旁边添加"举一反三"按钮

  技术实现：
  async def generate_similar_questions(wrong_question: str):
      prompt = f"""
      基于这道错题：{wrong_question}
      生成3道类似但不完全相同的题目，难度递进：
      1. 简单版（巩固基础）
      2. 同等难度（强化练习）
      3. 稍难版（拓展提升）
      """

  优势：
  - 精准练习
  - 提高学习效率
  - 技术实现简单

  ---
  💡 创新功能（差异化）

  6. AI语音讲解 ⭐⭐⭐

  功能描述：
  - 将AI文字讲解转为语音
  - 支持播放、暂停、调速
  - 适合低年级学生

  技术实现：
  # 使用OpenAI TTS API
  async def text_to_speech(text: str):
      response = client.audio.speech.create(
          model="tts-1",
          voice="nova",  # 选择合适的声音
          input=text
      )
      return response.content

  优势：
  - 适合不识字的低年级学生
  - 解放家长
  - 增强趣味性

  ---
  7. AI出题助手（教师端） ⭐⭐⭐

  功能描述：
  - 教师输入知识点，AI自动生成试卷
  - 支持自定义难度分布
  - 自动生成答案和解析

  实现位置：
  - 新增"教师工作台"模块

  优势：
  - 拓展B端市场
  - 提高商业价值

  ---
  📊 我的推荐优先级

  基于你的项目现状，我建议按以下顺序实施：

  第一阶段（1-2周）

  1. 智能题目推荐 - 提升核心价值
  2. 错题举一反三 - 增强错题本功能

  第二阶段（2-3周）

  3. AI学习报告生成 - 增强用户粘性
  4. AI对话助教 - 提升互动体验

  第三阶段（按需）

  5. AI口算验算助手 - 差异化功能
  6. AI语音讲解 - 低年级市场

  ---
  🛠️ 技术准备

  你现有的AI基础设施已经很完善：
  - ✅ OpenAI集成
  - ✅ 流式输出
  - ✅ Markdown渲染
  - ✅ 错误处理

  只需要：
  1. 扩展API端点
  2. 设计新的Prompt
  3. 前端UI开发

  成本估算（使用gpt-4o-mini）：
  - 智能推荐：每次 $0.0001-0.0002
  - 学习报告：每次 $0.0003-0.0005
  - 对话助教：每轮 $0.0001-0.0002

  非常经济实惠！

  ---
  你觉得哪个方向最感兴趣？我可以帮你详细设计实现方案！