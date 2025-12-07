<template>
  <div class="max-w-4xl mx-auto">
    <!-- 页面标题 -->
    <div class="mb-6">
      <h1 class="text-2xl font-bold text-gray-900">个人资料</h1>
      <p class="text-sm text-gray-500 mt-1">管理您的个人信息和头像</p>
    </div>

    <!-- 个人信息卡片 -->
    <div class="card mb-6">
      <div class="flex items-start gap-8">
        <!-- 头像区域 -->
        <div class="flex flex-col items-center">
          <div class="w-32 h-32 rounded-full bg-primary text-white flex items-center justify-center text-4xl font-bold mb-4">
            {{ userInfo.name.charAt(0) }}
          </div>
          <button class="btn btn-sm btn-outline">
            <i class="fa fa-camera mr-2"></i>更换头像
          </button>
        </div>

        <!-- 信息表单 -->
        <div class="flex-1">
          <el-form :model="userInfo" label-width="100px" class="mt-4">
            <el-form-item label="用户名">
              <el-input v-model="userInfo.username" disabled class="!w-full md:!w-96"></el-input>
            </el-form-item>
            <el-form-item label="姓名">
              <el-input v-model="userInfo.name" class="!w-full md:!w-96"></el-input>
            </el-form-item>
            <el-form-item label="邮箱">
              <el-input v-model="userInfo.email" type="email" class="!w-full md:!w-96"></el-input>
            </el-form-item>
            <el-form-item label="手机号">
              <el-input v-model="userInfo.phone" class="!w-full md:!w-96"></el-input>
            </el-form-item>
            <el-form-item label="部门">
              <el-input v-model="userInfo.department" class="!w-full md:!w-96"></el-input>
            </el-form-item>
            <el-form-item label="职位">
              <el-input v-model="userInfo.position" class="!w-full md:!w-96"></el-input>
            </el-form-item>
            <el-form-item label="个人简介">
              <el-input 
                v-model="userInfo.bio" 
                type="textarea" 
                :rows="4" 
                placeholder="请输入个人简介"
                class="!w-full md:!w-96"
              ></el-input>
            </el-form-item>
            <el-form-item>
              <button @click="saveProfile" class="btn btn-primary">
                <i class="fa fa-save mr-2"></i>保存更改
              </button>
              <button @click="resetProfile" class="btn btn-outline ml-3">
                <i class="fa fa-undo mr-2"></i>重置
              </button>
            </el-form-item>
          </el-form>
        </div>
      </div>
    </div>

    <!-- 统计信息卡片 -->
    <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
      <div class="card text-center">
        <i class="fa fa-folder text-4xl text-primary mb-3"></i>
        <div class="text-2xl font-bold text-gray-900">{{ stats.projects }}</div>
        <div class="text-sm text-gray-500">参与项目</div>
      </div>
      <div class="card text-center">
        <i class="fa fa-file-text text-4xl text-secondary mb-3"></i>
        <div class="text-2xl font-bold text-gray-900">{{ stats.papers }}</div>
        <div class="text-sm text-gray-500">发表论文</div>
      </div>
      <div class="card text-center">
        <i class="fa fa-certificate text-4xl text-warning mb-3"></i>
        <div class="text-2xl font-bold text-gray-900">{{ stats.patents }}</div>
        <div class="text-sm text-gray-500">申请专利</div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { userAPI } from '../api'

const userInfo = ref({
  username: '',
  name: '',
  email: '',
  phone: '',
  department: '',
  position: '',
  bio: ''
})

const originalInfo = ref({ ...userInfo.value })
const loading = ref(false)

const stats = ref({
  projects: 0,
  papers: 0,
  patents: 0
})

// 加载用户资料
const loadProfile = async () => {
  try {
    loading.value = true
    const data: any = await userAPI.getCurrentProfile()
    userInfo.value = {
      username: data.username,
      name: data.name || '',
      email: data.email || '',
      phone: data.phone || '',
      department: data.department || '',
      position: data.position || '',
      bio: data.bio || ''
    }
    originalInfo.value = { ...userInfo.value }
  } catch (error) {
    console.error('加载用户资料失败:', error)
    ElMessage.error('加载用户资料失败')
  } finally {
    loading.value = false
  }
}

// 加载统计数据
const loadStats = async () => {
  try {
    const data: any = await userAPI.getUserStats()
    stats.value = data
  } catch (error) {
    console.error('加载统计数据失败:', error)
  }
}

const saveProfile = async () => {
  try {
    loading.value = true
    await userAPI.updateProfile({
      name: userInfo.value.name,
      email: userInfo.value.email,
      phone: userInfo.value.phone,
      department: userInfo.value.department,
      position: userInfo.value.position,
      bio: userInfo.value.bio
    })
    ElMessage.success('个人资料保存成功')
    originalInfo.value = { ...userInfo.value }
  } catch (error: any) {
    console.error('保存失败:', error)
    const errorMsg = error.response?.data?.detail || '保存失败'
    ElMessage.error(errorMsg)
  } finally {
    loading.value = false
  }
}

const resetProfile = () => {
  userInfo.value = { ...originalInfo.value }
  ElMessage.info('已重置为原始信息')
}

// 组件加载时获取数据
onMounted(() => {
  loadProfile()
  loadStats()
})
</script>
