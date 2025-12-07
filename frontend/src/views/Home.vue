<template>
  <div>
    <div class="mb-6">
      <h2 class="text-2xl font-bold text-gray-900 mb-2">数据统计</h2>
      <p class="text-gray-500">欢迎回来，管理员！以下是科研管理系统的概览。</p>
    </div>

    <!-- 统计卡片 -->
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 mb-6">
      <div class="stat-card">
        <div class="stat-icon bg-blue-100 text-blue-600">
          <i class="fa fa-folder"></i>
        </div>
        <div class="stat-info flex-1 ml-4">
          <p class="text-sm font-medium text-gray-500">项目总数</p>
          <p class="text-2xl font-bold text-gray-900">{{ stats.projects.total }}</p>
          <p class="text-xs text-gray-500 flex items-center gap-1 mt-1">
            <i class="fa fa-arrow-up text-green-500"></i>
            <span>较上月增加 5%</span>
          </p>
        </div>
      </div>
      
      <div class="stat-card">
        <div class="stat-icon bg-green-100 text-green-600">
          <i class="fa fa-file-text"></i>
        </div>
        <div class="stat-info flex-1 ml-4">
          <p class="text-sm font-medium text-gray-500">论文总数</p>
          <p class="text-2xl font-bold text-gray-900">{{ stats.papers.total }}</p>
          <p class="text-xs text-gray-500 flex items-center gap-1 mt-1">
            <i class="fa fa-arrow-up text-green-500"></i>
            <span>较上月增加 12%</span>
          </p>
        </div>
      </div>
      
      <div class="stat-card">
        <div class="stat-icon bg-yellow-100 text-yellow-600">
          <i class="fa fa-lightbulb-o"></i>
        </div>
        <div class="stat-info flex-1 ml-4">
          <p class="text-sm font-medium text-gray-500">专利总数</p>
          <p class="text-2xl font-bold text-gray-900">{{ stats.patents.total }}</p>
          <p class="text-xs text-gray-500 flex items-center gap-1 mt-1">
            <i class="fa fa-arrow-up text-green-500"></i>
            <span>较上月增加 8%</span>
          </p>
        </div>
      </div>
      
      <div class="stat-card">
        <div class="stat-icon bg-red-100 text-red-600">
          <i class="fa fa-code"></i>
        </div>
        <div class="stat-info flex-1 ml-4">
          <p class="text-sm font-medium text-gray-500">软著总数</p>
          <p class="text-2xl font-bold text-gray-900">{{ stats.softwares.total }}</p>
          <p class="text-xs text-gray-500 flex items-center gap-1 mt-1">
            <i class="fa fa-arrow-down text-red-500"></i>
            <span>较上月减少 3%</span>
          </p>
        </div>
      </div>
    </div>

    <!-- 图表区域 -->
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-6">
      <div class="bg-white rounded-xl shadow-card p-6">
        <div class="flex items-center justify-between mb-4">
          <h3 class="text-lg font-semibold text-gray-900">项目状态分布</h3>
        </div>
        <div ref="projectChart" style="height: 300px;"></div>
      </div>
      
      <div class="bg-white rounded-xl shadow-card p-6">
        <div class="flex items-center justify-between mb-4">
          <h3 class="text-lg font-semibold text-gray-900">专利状态分布</h3>
        </div>
        <div ref="patentChart" style="height: 300px;"></div>
      </div>
    </div>

    <div class="bg-white rounded-xl shadow-card p-6">
      <div class="flex items-center justify-between mb-4">
        <h3 class="text-lg font-semibold text-gray-900">论文发表年度统计</h3>
      </div>
      <div ref="paperChart" style="height: 300px;"></div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { Document, Reading, Medal, Monitor } from '@element-plus/icons-vue'
import * as echarts from 'echarts'
import axios from 'axios'

const api = axios.create({
  baseURL: 'http://localhost:8000/api/v1'
})

// 响应拦截器
api.interceptors.response.use(
  (response) => response.data,
  (error) => {
    console.error('API请求失败:', error)
    return Promise.reject(error)
  }
)

const stats = ref<{
  projects: { total: number; by_status: Record<string, number> }
  papers: { total: number; by_year: Record<string, number> }
  patents: { total: number; by_status: Record<string, number> }
  softwares: { total: number }
}>({
  projects: { total: 0, by_status: {} },
  papers: { total: 0, by_year: {} },
  patents: { total: 0, by_status: {} },
  softwares: { total: 0 }
})

const projectChart = ref()
const patentChart = ref()
const paperChart = ref()

const fetchStats = async () => {
  try {
    // 先获取列表数据，然后自己统计
    const [projects, papers, patents, softwares]: any[] = await Promise.all([
      api.get('/projects/'),
      api.get('/papers/'),
      api.get('/patents/'),
      api.get('/softwares/')
    ])
    
    // 统计项目状态
    const projectsByStatus: Record<string, number> = {}
    if (Array.isArray(projects)) {
      projects.forEach((p: any) => {
        projectsByStatus[p.status || '未知'] = (projectsByStatus[p.status || '未知'] || 0) + 1
      })
    }
    
    // 统计专利状态
    const patentsByStatus: Record<string, number> = {}
    if (Array.isArray(patents)) {
      patents.forEach((p: any) => {
        patentsByStatus[p.status || '未知'] = (patentsByStatus[p.status || '未知'] || 0) + 1
      })
    }
    
    // 统计论文年度
    const papersByYear: Record<string, number> = {}
    if (Array.isArray(papers)) {
      papers.forEach((p: any) => {
        const year = p.publish_date ? new Date(p.publish_date).getFullYear().toString() : '未知'
        papersByYear[year] = (papersByYear[year] || 0) + 1
      })
    }
    
    stats.value = {
      projects: { 
        total: Array.isArray(projects) ? projects.length : 0, 
        by_status: projectsByStatus 
      },
      papers: { 
        total: Array.isArray(papers) ? papers.length : 0, 
        by_year: papersByYear 
      },
      patents: { 
        total: Array.isArray(patents) ? patents.length : 0, 
        by_status: patentsByStatus 
      },
      softwares: { 
        total: Array.isArray(softwares) ? softwares.length : 0 
      }
    }
    
    initCharts()
  } catch (error) {
    console.error('获取统计数据失败', error)
    // 设置默认值
    stats.value = {
      projects: { total: 0, by_status: {} },
      papers: { total: 0, by_year: {} },
      patents: { total: 0, by_status: {} },
      softwares: { total: 0 }
    }
  }
}

const initCharts = () => {
  // 检查数据是否有效
  if (!stats.value.projects.by_status || !stats.value.patents.by_status || !stats.value.papers.by_year) {
    console.warn('统计数据不完整，跳过图表初始化')
    return
  }
  
  // 项目状态饼图
  const projectPie = echarts.init(projectChart.value)
  projectPie.setOption({
    tooltip: { 
      trigger: 'item',
      formatter: '{a} <br/>{b}: {c} ({d}%)'
    },
    legend: {
      orient: 'vertical',
      left: 'left'
    },
    series: [{
      name: '项目状态',
      type: 'pie',
      radius: '60%',
      data: Object.entries(stats.value.projects.by_status || {}).map(([name, value]) => ({ name, value })),
      label: {
        formatter: '{b}: {c} ({d}%)'
      },
      emphasis: {
        itemStyle: {
          shadowBlur: 10,
          shadowOffsetX: 0,
          shadowColor: 'rgba(0, 0, 0, 0.5)'
        }
      }
    }]
  })

  // 专利状态饼图
  const patentPie = echarts.init(patentChart.value)
  patentPie.setOption({
    tooltip: { 
      trigger: 'item',
      formatter: '{a} <br/>{b}: {c} ({d}%)'
    },
    legend: {
      orient: 'vertical',
      left: 'left'
    },
    series: [{
      name: '专利状态',
      type: 'pie',
      radius: '60%',
      data: Object.entries(stats.value.patents.by_status || {}).map(([name, value]) => ({ name, value })),
      label: {
        formatter: '{b}: {c} ({d}%)'
      },
      emphasis: {
        itemStyle: {
          shadowBlur: 10,
          shadowOffsetX: 0,
          shadowColor: 'rgba(0, 0, 0, 0.5)'
        }
      }
    }]
  })

  // 论文年度柱状图
  const paperBar = echarts.init(paperChart.value)
  const years = Object.keys(stats.value.papers.by_year || {}).sort()
  paperBar.setOption({
    tooltip: { trigger: 'axis' },
    xAxis: {
      type: 'category',
      data: years
    },
    yAxis: {
      type: 'value'
    },
    series: [{
      data: years.map(year => stats.value.papers.by_year[year]),
      type: 'bar',
      itemStyle: { color: '#409eff' }
    }]
  })
}

onMounted(() => {
  fetchStats()
})
</script>
