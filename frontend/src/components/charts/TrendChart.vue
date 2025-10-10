<template>
  <div ref="chartRef" :style="{ height: height, width: '100%' }"></div>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted, watch } from 'vue'
import * as echarts from 'echarts/core'
import { BarChart, LineChart, PieChart } from 'echarts/charts'
import {
  TitleComponent,
  TooltipComponent,
  GridComponent,
  LegendComponent,
  DataZoomComponent
} from 'echarts/components'
import { CanvasRenderer } from 'echarts/renderers'

// 注册必要的组件
echarts.use([
  BarChart,
  LineChart,
  PieChart,
  TitleComponent,
  TooltipComponent,
  GridComponent,
  LegendComponent,
  DataZoomComponent,
  CanvasRenderer
])

interface Props {
  data: Array<{ date: string; practice_count: number; accuracy: number }>
  height?: string
  type?: 'bar' | 'line' | 'mixed'
}

const props = withDefaults(defineProps<Props>(), {
  height: '320px',
  type: 'mixed'
})

const chartRef = ref<HTMLElement>()
let chartInstance: echarts.ECharts | null = null

const initChart = () => {
  if (!chartRef.value) return

  chartInstance = echarts.init(chartRef.value)

  const dates = props.data.map(item => {
    const date = new Date(item.date)
    return `${date.getMonth() + 1}/${date.getDate()}`
  })
  const practices = props.data.map(item => item.practice_count)
  const accuracies = props.data.map(item => item.accuracy)

  const option: echarts.EChartsOption = {
    title: {
      text: '学习趋势',
      left: 'center',
      textStyle: {
        fontSize: 16,
        fontWeight: 'bold',
        color: '#1f2937'
      }
    },
    tooltip: {
      trigger: 'axis',
      axisPointer: {
        type: 'cross',
        crossStyle: {
          color: '#999'
        }
      },
      backgroundColor: 'rgba(0, 0, 0, 0.8)',
      borderColor: 'transparent',
      textStyle: {
        color: '#fff'
      },
      formatter: (params: any) => {
        let result = `<div style="padding: 8px;">${params[0].axisValue}</div>`
        params.forEach((item: any) => {
          const value = item.seriesName === '准确率' ? `${item.value}%` : `${item.value}次`
          result += `
            <div style="display: flex; align-items: center; padding: 4px 8px;">
              <span style="display: inline-block; width: 10px; height: 10px; background-color: ${item.color}; border-radius: 50%; margin-right: 8px;"></span>
              <span style="flex: 1;">${item.seriesName}:</span>
              <strong style="margin-left: 12px;">${value}</strong>
            </div>
          `
        })
        return result
      }
    },
    legend: {
      data: ['练习次数', '准确率'],
      top: 35,
      textStyle: {
        color: '#6b7280'
      }
    },
    grid: {
      left: '3%',
      right: '4%',
      bottom: '10%',
      top: '20%',
      containLabel: true
    },
    xAxis: {
      type: 'category',
      data: dates,
      axisLabel: {
        color: '#6b7280',
        fontSize: 12
      },
      axisLine: {
        lineStyle: {
          color: '#e5e7eb'
        }
      }
    },
    yAxis: [
      {
        type: 'value',
        name: '练习次数',
        position: 'left',
        axisLabel: {
          color: '#6b7280',
          formatter: '{value} 次'
        },
        axisLine: {
          show: true,
          lineStyle: {
            color: '#3b82f6'
          }
        },
        splitLine: {
          lineStyle: {
            color: '#f3f4f6',
            type: 'dashed'
          }
        }
      },
      {
        type: 'value',
        name: '准确率',
        position: 'right',
        axisLabel: {
          color: '#6b7280',
          formatter: '{value}%'
        },
        axisLine: {
          show: true,
          lineStyle: {
            color: '#10b981'
          }
        },
        splitLine: {
          show: false
        },
        min: 0,
        max: 100
      }
    ],
    series: [
      {
        name: '练习次数',
        type: props.type === 'line' ? 'line' : 'bar',
        yAxisIndex: 0,
        data: practices,
        itemStyle: {
          color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
            { offset: 0, color: '#60a5fa' },
            { offset: 1, color: '#3b82f6' }
          ]),
          borderRadius: [4, 4, 0, 0]
        },
        emphasis: {
          itemStyle: {
            color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
              { offset: 0, color: '#3b82f6' },
              { offset: 1, color: '#2563eb' }
            ])
          }
        },
        animationDelay: (idx: number) => idx * 50
      },
      {
        name: '准确率',
        type: 'line',
        yAxisIndex: 1,
        data: accuracies,
        smooth: true,
        lineStyle: {
          width: 3,
          color: new echarts.graphic.LinearGradient(0, 0, 1, 0, [
            { offset: 0, color: '#34d399' },
            { offset: 1, color: '#10b981' }
          ])
        },
        itemStyle: {
          color: '#10b981',
          borderWidth: 2,
          borderColor: '#fff'
        },
        areaStyle: {
          color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
            { offset: 0, color: 'rgba(16, 185, 129, 0.3)' },
            { offset: 1, color: 'rgba(16, 185, 129, 0.05)' }
          ])
        },
        animationDelay: (idx: number) => idx * 50 + 200
      }
    ],
    animation: true,
    animationDuration: 1000,
    animationEasing: 'cubicOut'
  }

  chartInstance.setOption(option)

  // 响应式
  window.addEventListener('resize', handleResize)
}

const handleResize = () => {
  chartInstance?.resize()
}

watch(() => props.data, () => {
  if (chartInstance) {
    chartInstance.dispose()
  }
  initChart()
}, { deep: true })

onMounted(() => {
  initChart()
})

onUnmounted(() => {
  window.removeEventListener('resize', handleResize)
  chartInstance?.dispose()
})
</script>
