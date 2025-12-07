<template>
  <div class="flex h-screen overflow-hidden bg-gray-100">
    <!-- 侧边导航栏 -->
    <aside class="w-64 bg-white shadow-lg hidden md:block">
      <div class="p-4 flex items-center gap-3 border-b border-gray-200">
        <div class="w-10 h-10 rounded-lg bg-primary flex items-center justify-center text-white text-lg font-bold">
          科
        </div>
        <div>
          <h1 class="text-lg font-bold text-primary">科研管理系统</h1>
          <p class="text-xs text-gray-500">高效管理·智能统计</p>
        </div>
      </div>
      <nav class="p-4 space-y-1">
        <a @click="navigate('/dashboard/home')" :class="['nav-item', { active: isActive('/dashboard/home') }]">
          <i class="fa fa-chart-bar w-5 text-center"></i>
          <span>数据统计</span>
        </a>
        <a @click="navigate('/dashboard/projects')" :class="['nav-item', { active: isActive('/dashboard/projects') }]">
          <i class="fa fa-folder w-5 text-center"></i>
          <span>项目管理</span>
        </a>
        <a @click="navigate('/dashboard/papers')" :class="['nav-item', { active: isActive('/dashboard/papers') }]">
          <i class="fa fa-file-text w-5 text-center"></i>
          <span>论文管理</span>
        </a>
        <a @click="navigate('/dashboard/patents')" :class="['nav-item', { active: isActive('/dashboard/patents') }]">
          <i class="fa fa-certificate w-5 text-center"></i>
          <span>专利管理</span>
        </a>
        <a @click="navigate('/dashboard/softwares')" :class="['nav-item', { active: isActive('/dashboard/softwares') }]">
          <i class="fa fa-copyright w-5 text-center"></i>
          <span>软件著作权</span>
        </a>
        <a @click="navigate('/dashboard/awards')" :class="['nav-item', { active: isActive('/dashboard/awards') }]">
          <i class="fa fa-trophy w-5 text-center"></i>
          <span>奖励申报</span>
        </a>
      </nav>
    </aside>

    <!-- 主内容区 -->
    <div class="flex-1 flex flex-col overflow-hidden">
      <!-- 顶部导航栏 -->
      <header class="bg-white shadow-sm">
        <div class="flex items-center justify-between p-4">
          <div class="flex items-center gap-3">
            <button @click="toggleMobileMenu" class="md:hidden text-gray-500 hover:text-gray-700">
              <i class="fa fa-bars"></i>
            </button>
            <h2 class="text-lg font-semibold text-gray-900">{{ pageTitle }}</h2>
          </div>
          <div class="flex items-center gap-4">
            <div class="relative hidden md:block">
              <input type="text" placeholder="搜索..." class="pl-10 pr-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary focus:border-transparent">
              <i class="fa fa-search absolute left-3 top-3 text-gray-400"></i>
            </div>
            <el-dropdown>
              <button class="flex items-center gap-2 text-gray-700 hover:text-gray-900">
                <div class="w-8 h-8 rounded-full bg-primary text-white flex items-center justify-center">
                  <span>管</span>
                </div>
                <span class="hidden md:block">管理员</span>
                <el-icon class="text-xs"><ArrowDown /></el-icon>
              </button>
              <template #dropdown>
                <el-dropdown-menu>
                  <el-dropdown-item @click="navigate('/dashboard/profile')">
                    <i class="fa fa-user mr-2"></i>个人资料
                  </el-dropdown-item>
                  <el-dropdown-item @click="navigate('/dashboard/settings')">
                    <i class="fa fa-cog mr-2"></i>账号设置
                  </el-dropdown-item>
                  <el-dropdown-item divided @click="handleLogout">
                    <span class="text-red-600"><i class="fa fa-sign-out mr-2"></i>退出登录</span>
                  </el-dropdown-item>
                </el-dropdown-menu>
              </template>
            </el-dropdown>
          </div>
        </div>
      </header>

      <!-- 移动端侧边栏 -->
      <div v-if="showMobileMenu" class="fixed inset-0 z-40">
        <div class="absolute inset-0 bg-black bg-opacity-50" @click="toggleMobileMenu"></div>
        <div class="absolute left-0 top-0 bottom-0 w-64 bg-white shadow-lg transform transition-transform duration-300 ease-in-out">
          <div class="p-4 flex items-center justify-between border-b border-gray-200">
            <div class="flex items-center gap-3">
              <div class="w-8 h-8 rounded-lg bg-primary flex items-center justify-center text-white font-bold">
                科
              </div>
              <h1 class="text-sm font-bold text-primary">科研管理系统</h1>
            </div>
            <button @click="toggleMobileMenu" class="text-gray-500 hover:text-gray-700">
              <i class="fa fa-times"></i>
            </button>
          </div>
          <nav class="p-4 space-y-1">
            <a @click="navigate('/dashboard/home')" :class="['nav-item', { active: isActive('/dashboard/home') }]">
              <i class="fa fa-chart-bar w-5 text-center"></i>
              <span>数据统计</span>
            </a>
            <a @click="navigate('/dashboard/projects')" :class="['nav-item', { active: isActive('/dashboard/projects') }]">
              <i class="fa fa-folder w-5 text-center"></i>
              <span>项目管理</span>
            </a>
            <a @click="navigate('/dashboard/papers')" :class="['nav-item', { active: isActive('/dashboard/papers') }]">
              <i class="fa fa-file-text w-5 text-center"></i>
              <span>论文管理</span>
            </a>
            <a @click="navigate('/dashboard/patents')" :class="['nav-item', { active: isActive('/dashboard/patents') }]">
              <i class="fa fa-certificate w-5 text-center"></i>
              <span>专利管理</span>
            </a>
            <a @click="navigate('/dashboard/softwares')" :class="['nav-item', { active: isActive('/dashboard/softwares') }]">
              <i class="fa fa-copyright w-5 text-center"></i>
              <span>软件著作权</span>
            </a>
            <a @click="navigate('/dashboard/awards')" :class="['nav-item', { active: isActive('/dashboard/awards') }]">
              <i class="fa fa-trophy w-5 text-center"></i>
              <span>奖励申报</span>
            </a>
          </nav>
        </div>
      </div>

      <!-- 页面内容 -->
      <main class="flex-1 overflow-y-auto p-4 md:p-6 bg-gray-100">
        <router-view />
      </main>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ArrowDown } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'

const route = useRoute()
const router = useRouter()
const showMobileMenu = ref(false)

const pageTitle = computed(() => {
  const map: any = {
    '/dashboard/home': '数据统计',
    '/dashboard/projects': '项目管理',
    '/dashboard/papers': '论文管理',
    '/dashboard/patents': '专利管理',
    '/dashboard/softwares': '软件著作权',
    '/dashboard/awards': '奖励申报',
    '/dashboard/profile': '个人资料',
    '/dashboard/settings': '账号设置'
  }
  return map[route.path] || '科研管理系统'
})

const isActive = (path: string) => {
  return route.path === path
}

const navigate = (path: string) => {
  router.push(path)
  showMobileMenu.value = false
}

const toggleMobileMenu = () => {
  showMobileMenu.value = !showMobileMenu.value
}

const handleLogout = () => {
  localStorage.removeItem('token')
  ElMessage.success('退出成功')
  router.push('/login')
}
</script>
