import { driver } from 'driver.js'
import type { Config, DriveStep } from 'driver.js'
import 'driver.js/dist/driver.css'

// 自定义样式
const customStyles = `
  .driver-popover {
    background: #fff;
    border-radius: 12px;
    box-shadow: 0 10px 40px rgba(0, 0, 0, 0.15);
  }

  .driver-popover-title {
    font-size: 18px;
    font-weight: 600;
    color: #1f2937;
  }

  .driver-popover-description {
    font-size: 14px;
    color: #6b7280;
    line-height: 1.6;
  }

  .driver-popover-footer {
    display: flex;
    gap: 8px;
  }

  .driver-popover-prev-btn,
  .driver-popover-next-btn,
  .driver-popover-close-btn {
    border-radius: 6px;
    padding: 8px 16px;
    font-size: 14px;
    font-weight: 500;
    transition: all 0.2s;
  }

  .driver-popover-next-btn {
    background: linear-gradient(to right, #3b82f6, #2563eb);
    color: #fff;
    border: none;
  }

  .driver-popover-next-btn:hover {
    background: linear-gradient(to right, #2563eb, #1d4ed8);
  }

  .driver-popover-prev-btn {
    background: #f3f4f6;
    color: #6b7280;
    border: none;
  }

  .driver-popover-prev-btn:hover {
    background: #e5e7eb;
  }

  .driver-popover-close-btn {
    background: transparent;
    color: #9ca3af;
  }

  .driver-popover-close-btn:hover {
    color: #6b7280;
  }
`

// 注入样式
if (typeof document !== 'undefined') {
  const styleEl = document.createElement('style')
  styleEl.textContent = customStyles
  document.head.appendChild(styleEl)
}

export interface GuideStep {
  element?: string
  popover: {
    title: string
    description: string
    side?: 'top' | 'right' | 'bottom' | 'left'
    align?: 'start' | 'center' | 'end'
  }
}

export function useGuide() {
  let driverInstance: ReturnType<typeof driver> | null = null

  // 初始化引导
  const initGuide = (steps: GuideStep[], options: any = {}) => {
    driverInstance = driver({
      showProgress: true,
      showButtons: ['next', 'previous', 'close'],
      steps,
      nextBtnText: '下一步',
      prevBtnText: '上一步',
      doneBtnText: '完成',
      progressText: '{{current}}/{{total}}',
      onDestroyStarted: () => {
        if (driverInstance) {
          driverInstance.destroy()
        }
      },
      ...options
    })

    return driverInstance
  }

  // 开始引导
  const startGuide = (steps: GuideStep[], options: any = {}) => {
    const guide = initGuide(steps, options)
    guide.drive()
  }

  // 销毁引导
  const destroyGuide = () => {
    if (driverInstance) {
      driverInstance.destroy()
      driverInstance = null
    }
  }

  return {
    initGuide,
    startGuide,
    destroyGuide
  }
}

// 预定义的引导配置

// 首页引导
export const homeGuideSteps: GuideStep[] = [
  {
    popover: {
      title: '欢迎使用数学练习生成器！👋',
      description: '让我们快速了解一下主要功能吧。这是一个智能化的数学学习平台，帮助你轻松练习和进步。',
      side: 'bottom',
      align: 'center'
    }
  },
  {
    element: '[data-guide="generator"]',
    popover: {
      title: '题目生成',
      description: '在这里可以快速生成各种难度的数学练习题。支持加减法、乘除法、混合运算等多种题型。',
      side: 'right',
      align: 'start'
    }
  },
  {
    element: '[data-guide="practice"]',
    popover: {
      title: '在线练习',
      description: '选择题目后可以直接在线答题，系统会即时反馈答案是否正确，帮助你及时纠正错误。',
      side: 'right',
      align: 'start'
    }
  },
  {
    element: '[data-guide="wrong-book"]',
    popover: {
      title: '错题本',
      description: '所有做错的题目都会自动保存到错题本中，方便你随时回顾和巩固薄弱知识点。',
      side: 'right',
      align: 'start'
    }
  },
  {
    element: '[data-guide="progress"]',
    popover: {
      title: '学习进度',
      description: '查看详细的学习数据和进步趋势，包括练习次数、准确率、用时等统计信息，让学习效果一目了然。',
      side: 'left',
      align: 'start'
    }
  },
  {
    popover: {
      title: '开始你的学习之旅！🎉',
      description: '现在你已经了解了主要功能，赶快开始练习吧！如需帮助，可以点击右下角的帮助按钮。',
      side: 'bottom',
      align: 'center'
    }
  }
]

// 教师工作台引导
export const teacherGuideSteps: GuideStep[] = [
  {
    popover: {
      title: '欢迎使用教师工作台！👨‍🏫',
      description: 'AI智能出题助手可以帮助你快速创建高质量的数学试卷。',
      side: 'bottom',
      align: 'center'
    }
  },
  {
    element: '[data-guide="generate-paper"]',
    popover: {
      title: 'AI生成试卷',
      description: '点击这里开始AI智能出题。你可以自定义年级、知识点、难度分布等参数，AI会自动生成符合要求的试卷。',
      side: 'left',
      align: 'start'
    }
  },
  {
    element: '[data-guide="paper-stats"]',
    popover: {
      title: '试卷统计',
      description: '这里展示了你创建的试卷数量统计，包括全部、已发布、草稿和已归档的试卷。',
      side: 'bottom',
      align: 'start'
    }
  },
  {
    element: '[data-guide="paper-filters"]',
    popover: {
      title: '筛选试卷',
      description: '可以按状态筛选试卷，快速找到你需要的内容。',
      side: 'bottom',
      align: 'start'
    }
  },
  {
    popover: {
      title: '开始创建试卷！📝',
      description: '现在你可以开始使用AI智能出题功能了。祝你工作愉快！',
      side: 'bottom',
      align: 'center'
    }
  }
]

// 练习页面引导
export const practiceGuideSteps: GuideStep[] = [
  {
    popover: {
      title: '开始在线练习！✏️',
      description: '这里是在线练习页面，让我们了解如何使用。',
      side: 'bottom',
      align: 'center'
    }
  },
  {
    element: '[data-guide="question-area"]',
    popover: {
      title: '题目区域',
      description: '题目会显示在这里，仔细阅读题目后再作答。',
      side: 'bottom',
      align: 'start'
    }
  },
  {
    element: '[data-guide="answer-input"]',
    popover: {
      title: '答题区',
      description: '在这里输入你的答案。支持键盘输入和数字键盘点击。',
      side: 'top',
      align: 'center'
    }
  },
  {
    element: '[data-guide="submit-btn"]',
    popover: {
      title: '提交答案',
      description: '输入答案后，点击提交按钮。系统会立即告诉你答案是否正确。',
      side: 'top',
      align: 'center'
    }
  },
  {
    popover: {
      title: '加油！💪',
      description: '认真答题，及时订正错误，你一定会进步的！',
      side: 'bottom',
      align: 'center'
    }
  }
]
