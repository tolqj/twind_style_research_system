import axios from 'axios'

const API_BASE_URL = 'http://localhost:8000/api/v1'

// 创建axios实例
const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json'
  }
})

// 请求拦截器 - 添加token
apiClient.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// 响应拦截器 - 处理错误
apiClient.interceptors.response.use(
  (response) => {
    return response.data
  },
  (error) => {
    if (error.response) {
      if (error.response.status === 401) {
        // 未授权，跳转到登录页
        localStorage.removeItem('token')
        window.location.href = '/login'
      }
    }
    return Promise.reject(error)
  }
)

// 用户相关API
export const userAPI = {
  // 获取当前用户资料
  getCurrentProfile: () => {
    return apiClient.get('/users/me')
  },
  
  // 更新用户资料
  updateProfile: (data: any) => {
    return apiClient.put('/users/me', data)
  },
  
  // 修改密码
  changePassword: (data: { current_password: string; new_password: string }) => {
    return apiClient.post('/users/me/password', data)
  },
  
  // 获取用户统计信息
  getUserStats: () => {
    return apiClient.get('/users/me/stats')
  },
  
  // 获取通知设置
  getNotificationSettings: () => {
    return apiClient.get('/users/me/notification-settings')
  },
  
  // 更新通知设置
  updateNotificationSettings: (data: any) => {
    return apiClient.put('/users/me/notification-settings', data)
  },
  
  // 获取显示设置
  getDisplaySettings: () => {
    return apiClient.get('/users/me/display-settings')
  },
  
  // 更新显示设置
  updateDisplaySettings: (data: any) => {
    return apiClient.put('/users/me/display-settings', data)
  }
}

// 认证相关API
export const authAPI = {
  login: (username: string, password: string) => {
    const formData = new FormData()
    formData.append('username', username)
    formData.append('password', password)
    return apiClient.post('/auth/login', formData, {
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded'
      }
    })
  }
}

// 项目相关API
export const projectAPI = {
  getList: () => apiClient.get('/projects/'),
  create: (data: any) => apiClient.post('/projects/', data),
  update: (id: number, data: any) => apiClient.put(`/projects/${id}`, data),
  delete: (id: number) => apiClient.delete(`/projects/${id}`)
}

// 论文相关API
export const paperAPI = {
  getList: () => apiClient.get('/papers/'),
  create: (data: any) => apiClient.post('/papers/', data),
  update: (id: number, data: any) => apiClient.put(`/papers/${id}`, data),
  delete: (id: number) => apiClient.delete(`/papers/${id}`)
}

// 专利相关API
export const patentAPI = {
  getList: () => apiClient.get('/patents/'),
  create: (data: any) => apiClient.post('/patents/', data),
  update: (id: number, data: any) => apiClient.put(`/patents/${id}`, data),
  delete: (id: number) => apiClient.delete(`/patents/${id}`)
}

// 软件著作权相关API
export const softwareAPI = {
  getList: () => apiClient.get('/softwares/'),
  create: (data: any) => apiClient.post('/softwares/', data),
  update: (id: number, data: any) => apiClient.put(`/softwares/${id}`, data),
  delete: (id: number) => apiClient.delete(`/softwares/${id}`)
}

// 奖励申报相关API
export const awardAPI = {
  getList: () => apiClient.get('/awards/'),
  create: (data: any) => apiClient.post('/awards/', data),
  update: (id: number, data: any) => apiClient.put(`/awards/${id}`, data),
  delete: (id: number) => apiClient.delete(`/awards/${id}`)
}

export default apiClient
