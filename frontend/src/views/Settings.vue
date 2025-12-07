<template>
  <div class="max-w-4xl mx-auto">
    <!-- 页面标题 -->
    <div class="mb-6">
      <h1 class="text-2xl font-bold text-gray-900">账号设置</h1>
      <p class="text-sm text-gray-500 mt-1">管理您的账号安全和系统偏好设置</p>
    </div>

    <!-- 安全设置 -->
    <div class="card mb-6">
      <h2 class="text-lg font-semibold text-gray-900 mb-4 flex items-center">
        <i class="fa fa-shield text-primary mr-2"></i>
        安全设置
      </h2>
      
      <el-form label-width="120px">
        <!-- 修改密码 -->
        <el-form-item label="当前密码">
          <el-input 
            v-model="passwordForm.currentPassword" 
            type="password" 
            placeholder="请输入当前密码"
            show-password
            class="!w-full md:!w-96"
          ></el-input>
        </el-form-item>
        <el-form-item label="新密码">
          <el-input 
            v-model="passwordForm.newPassword" 
            type="password" 
            placeholder="请输入新密码（至少6位）"
            show-password
            class="!w-full md:!w-96"
          ></el-input>
        </el-form-item>
        <el-form-item label="确认新密码">
          <el-input 
            v-model="passwordForm.confirmPassword" 
            type="password" 
            placeholder="再次输入新密码"
            show-password
            class="!w-full md:!w-96"
          ></el-input>
        </el-form-item>
        <el-form-item>
          <button @click="changePassword" class="btn btn-primary">
            <i class="fa fa-key mr-2"></i>修改密码
          </button>
        </el-form-item>
      </el-form>
    </div>

    <!-- 通知设置 -->
    <div class="card mb-6">
      <h2 class="text-lg font-semibold text-gray-900 mb-4 flex items-center">
        <i class="fa fa-bell text-secondary mr-2"></i>
        通知设置
      </h2>
      
      <div class="space-y-4">
        <div class="flex items-center justify-between py-3 border-b border-gray-200">
          <div>
            <div class="font-medium text-gray-900">邮件通知</div>
            <div class="text-sm text-gray-500">接收项目更新、截止日期等邮件提醒</div>
          </div>
          <el-switch v-model="notificationSettings.email"></el-switch>
        </div>
        
        <div class="flex items-center justify-between py-3 border-b border-gray-200">
          <div>
            <div class="font-medium text-gray-900">系统消息</div>
            <div class="text-sm text-gray-500">接收系统重要通知和公告</div>
          </div>
          <el-switch v-model="notificationSettings.system"></el-switch>
        </div>
        
        <div class="flex items-center justify-between py-3 border-b border-gray-200">
          <div>
            <div class="font-medium text-gray-900">项目动态</div>
            <div class="text-sm text-gray-500">接收所参与项目的进度更新</div>
          </div>
          <el-switch v-model="notificationSettings.project"></el-switch>
        </div>
        
        <div class="flex items-center justify-between py-3">
          <div>
            <div class="font-medium text-gray-900">审核提醒</div>
            <div class="text-sm text-gray-500">有新的审核任务时提醒</div>
          </div>
          <el-switch v-model="notificationSettings.review"></el-switch>
        </div>
      </div>
      
      <div class="mt-6">
        <button @click="saveNotificationSettings" class="btn btn-primary">
          <i class="fa fa-save mr-2"></i>保存通知设置
        </button>
      </div>
    </div>

    <!-- 显示设置 -->
    <div class="card mb-6">
      <h2 class="text-lg font-semibold text-gray-900 mb-4 flex items-center">
        <i class="fa fa-desktop text-accent mr-2"></i>
        显示设置
      </h2>
      
      <el-form label-width="120px">
        <el-form-item label="每页显示">
          <el-select v-model="displaySettings.pageSize" class="!w-48">
            <el-option label="10条" :value="10"></el-option>
            <el-option label="20条" :value="20"></el-option>
            <el-option label="50条" :value="50"></el-option>
            <el-option label="100条" :value="100"></el-option>
          </el-select>
        </el-form-item>
        
        <el-form-item label="日期格式">
          <el-select v-model="displaySettings.dateFormat" class="!w-48">
            <el-option label="YYYY-MM-DD" value="YYYY-MM-DD"></el-option>
            <el-option label="YYYY/MM/DD" value="YYYY/MM/DD"></el-option>
            <el-option label="DD-MM-YYYY" value="DD-MM-YYYY"></el-option>
          </el-select>
        </el-form-item>
        
        <el-form-item label="时间格式">
          <el-select v-model="displaySettings.timeFormat" class="!w-48">
            <el-option label="24小时制" value="24"></el-option>
            <el-option label="12小时制" value="12"></el-option>
          </el-select>
        </el-form-item>
        
        <el-form-item>
          <button @click="saveDisplaySettings" class="btn btn-primary">
            <i class="fa fa-save mr-2"></i>保存显示设置
          </button>
        </el-form-item>
      </el-form>
    </div>

    <!-- 账号信息 -->
    <div class="card">
      <h2 class="text-lg font-semibold text-gray-900 mb-4 flex items-center">
        <i class="fa fa-info-circle text-warning mr-2"></i>
        账号信息
      </h2>
      
      <div class="space-y-3">
        <div class="flex justify-between py-2">
          <span class="text-gray-600">账号创建时间</span>
          <span class="text-gray-900 font-medium">2024-01-15 10:30:00</span>
        </div>
        <div class="flex justify-between py-2">
          <span class="text-gray-600">最后登录时间</span>
          <span class="text-gray-900 font-medium">2024-12-05 14:25:30</span>
        </div>
        <div class="flex justify-between py-2">
          <span class="text-gray-600">登录IP地址</span>
          <span class="text-gray-900 font-medium">192.168.1.100</span>
        </div>
        <div class="flex justify-between py-2">
          <span class="text-gray-600">账号状态</span>
          <span class="badge badge-success">正常</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import { userAPI } from '../api'

const passwordForm = ref({
  currentPassword: '',
  newPassword: '',
  confirmPassword: ''
})

const loading = ref(false)

const notificationSettings = ref({
  email: true,
  system: true,
  project: true,
  review: false
})

const displaySettings = ref({
  pageSize: 20,
  dateFormat: 'YYYY-MM-DD',
  timeFormat: '24'
})

// 加载通知设置
const loadNotificationSettings = async () => {
  try {
    const data: any = await userAPI.getNotificationSettings()
    notificationSettings.value = data
  } catch (error) {
    console.error('加载通知设置失败:', error)
  }
}

// 加载显示设置
const loadDisplaySettings = async () => {
  try {
    const data: any = await userAPI.getDisplaySettings()
    displaySettings.value = {
      pageSize: data.page_size,
      dateFormat: data.date_format,
      timeFormat: data.time_format
    }
  } catch (error) {
    console.error('加载显示设置失败:', error)
  }
}

const changePassword = async () => {
  if (!passwordForm.value.currentPassword) {
    ElMessage.warning('请输入当前密码')
    return
  }
  if (!passwordForm.value.newPassword) {
    ElMessage.warning('请输入新密码')
    return
  }
  if (passwordForm.value.newPassword.length < 6) {
    ElMessage.warning('新密码至少需要6位')
    return
  }
  if (passwordForm.value.newPassword !== passwordForm.value.confirmPassword) {
    ElMessage.error('两次输入的密码不一致')
    return
  }
  
  try {
    loading.value = true
    await userAPI.changePassword({
      current_password: passwordForm.value.currentPassword,
      new_password: passwordForm.value.newPassword
    })
    ElMessage.success('密码修改成功，请重新登录')
    passwordForm.value = {
      currentPassword: '',
      newPassword: '',
      confirmPassword: ''
    }
  } catch (error: any) {
    console.error('修改密码失败:', error)
    const errorMsg = error.response?.data?.detail || '修改密码失败'
    ElMessage.error(errorMsg)
  } finally {
    loading.value = false
  }
}

const saveNotificationSettings = async () => {
  try {
    loading.value = true
    await userAPI.updateNotificationSettings(notificationSettings.value)
    ElMessage.success('通知设置保存成功')
  } catch (error: any) {
    console.error('保存通知设置失败:', error)
    const errorMsg = error.response?.data?.detail || '保存失败'
    ElMessage.error(errorMsg)
  } finally {
    loading.value = false
  }
}

const saveDisplaySettings = async () => {
  try {
    loading.value = true
    await userAPI.updateDisplaySettings({
      page_size: displaySettings.value.pageSize,
      date_format: displaySettings.value.dateFormat,
      time_format: displaySettings.value.timeFormat
    })
    ElMessage.success('显示设置保存成功')
  } catch (error: any) {
    console.error('保存显示设置失败:', error)
    const errorMsg = error.response?.data?.detail || '保存失败'
    ElMessage.error(errorMsg)
  } finally {
    loading.value = false
  }
}

// 组件加载时获取设置
onMounted(() => {
  loadNotificationSettings()
  loadDisplaySettings()
})
</script>
