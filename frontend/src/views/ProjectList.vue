<template>
  <div>
    <div class="mb-6 flex flex-col md:flex-row md:items-center md:justify-between gap-4">
      <div>
        <h2 class="text-2xl font-bold text-gray-900 mb-2">项目管理</h2>
        <p class="text-gray-500">管理所有项目信息，包括添加、编辑和删除。</p>
      </div>
      <button @click="openDialog()" class="btn btn-primary">
        <i class="fa fa-plus"></i>
        <span>新建项目</span>
      </button>
    </div>

    <!-- 筛选和搜索 -->
    <div class="card mb-6">
      <div class="grid grid-cols-1 md:grid-cols-4 gap-4">
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">项目名称</label>
          <input type="text" v-model="searchText" placeholder="输入项目名称" class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary focus:border-transparent">
        </div>
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">状态筛选</label>
          <select v-model="statusFilter" class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary focus:border-transparent">
            <option value="">全部状态</option>
            <option value="已立项">已立项</option>
            <option value="进行中">进行中</option>
            <option value="已结题">已结题</option>
          </select>
        </div>
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">类别</label>
          <select class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary focus:border-transparent">
            <option value="">全部类别</option>
            <option value="国家级">国家级</option>
            <option value="省级">省级</option>
            <option value="市级">市级</option>
          </select>
        </div>
        <div class="flex items-end">
          <button class="btn btn-primary w-full">
            <i class="fa fa-search"></i>
            <span>搜索</span>
          </button>
        </div>
      </div>
    </div>

    <!-- 项目列表 -->
    <div class="card" v-loading="tableLoading">
      <div class="overflow-x-auto">
        <table class="min-w-full divide-y divide-gray-200">
          <thead>
            <tr>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider bg-gray-50">ID</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider bg-gray-50">项目名称</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider bg-gray-50">类别</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider bg-gray-50">状态</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider bg-gray-50">摘要</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider bg-gray-50">创建时间</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider bg-gray-50">操作</th>
            </tr>
          </thead>
          <tbody class="bg-white divide-y divide-gray-200">
            <tr v-for="item in filteredProjects" :key="item.id" class="hover:bg-gray-50">
              <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900">{{ item.id }}</td>
              <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900">{{ item.title }}</td>
              <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900">{{ item.category }}</td>
              <td class="px-6 py-4 whitespace-nowrap text-sm">
                <span v-if="item.status === '已立项'" class="badge badge-info">{{ item.status }}</span>
                <span v-else-if="item.status === '进行中'" class="badge badge-warning">{{ item.status }}</span>
                <span v-else-if="item.status === '已结题'" class="badge badge-success">{{ item.status }}</span>
                <span v-else class="badge badge-info">{{ item.status }}</span>
              </td>
              <td class="px-6 py-4 text-sm text-gray-900 max-w-xs truncate">{{ item.summary }}</td>
              <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900">{{ item.created_at }}</td>
              <td class="px-6 py-4 whitespace-nowrap text-sm">
                <div class="flex gap-2">
                  <button @click="handleEdit(item)" class="btn btn-sm btn-outline">
                    <i class="fa fa-edit"></i>
                  </button>
                  <button @click="handleDelete(item.id)" class="btn btn-sm btn-outline text-red-600 hover:bg-red-50">
                    <i class="fa fa-trash"></i>
                  </button>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
      
      <div class="flex items-center justify-between mt-4">
        <div class="text-sm text-gray-500">
          显示 {{ (currentPage - 1) * pageSize + 1 }} 至 {{ Math.min(currentPage * pageSize, total) }}，共 {{ total }} 条记录
        </div>
        <div class="flex gap-2">
          <button @click="currentPage = Math.max(1, currentPage - 1)" :disabled="currentPage === 1" class="btn btn-sm btn-outline" :class="{ 'opacity-50 cursor-not-allowed': currentPage === 1 }">
            <i class="fa fa-chevron-left"></i>
          </button>
          <button 
            v-for="page in visiblePages" 
            :key="page"
            @click="currentPage = page"
            :class="['btn btn-sm', currentPage === page ? 'btn-primary' : 'btn-outline']"
          >
            {{ page }}
          </button>
          <button @click="currentPage = Math.min(totalPages, currentPage + 1)" :disabled="currentPage === totalPages" class="btn btn-sm btn-outline" :class="{ 'opacity-50 cursor-not-allowed': currentPage === totalPages }">
            <i class="fa fa-chevron-right"></i>
          </button>
        </div>
      </div>
    </div>

    <!-- 对话框 -->
    <el-dialog v-model="dialogVisible" :title="editMode ? '编辑项目' : '新建项目'" width="600px">
      <el-form :model="form">
        <el-form-item label="项目名称">
          <el-input v-model="form.title" />
        </el-form-item>
        <el-form-item label="类别">
          <el-input v-model="form.category" />
        </el-form-item>
        <el-form-item label="摘要">
          <el-input v-model="form.summary" type="textarea" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit" :loading="loading">提交</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { projectAPI } from '../api'

const projects = ref<any[]>([])
const dialogVisible = ref(false)
const loading = ref(false)
const editMode = ref(false)
const editId = ref(0)
const searchText = ref('')
const statusFilter = ref('')
const tableLoading = ref(false)
const currentPage = ref(1)
const pageSize = ref(20)
const total = ref(0)
const form = ref({
  title: '',
  category: '',
  summary: ''
})

const filteredProjects = computed(() => {
  let result = projects.value
  if (searchText.value) {
    result = result.filter((item: any) => item.title.includes(searchText.value))
  }
  if (statusFilter.value) {
    result = result.filter((item: any) => item.status === statusFilter.value)
  }
  total.value = result.length
  const start = (currentPage.value - 1) * pageSize.value
  const end = start + pageSize.value
  return result.slice(start, end)
})

const totalPages = computed(() => Math.ceil(total.value / pageSize.value))

const visiblePages = computed(() => {
  const pages = []
  const maxVisible = 5
  let start = Math.max(1, currentPage.value - Math.floor(maxVisible / 2))
  let end = Math.min(totalPages.value, start + maxVisible - 1)
  
  if (end - start + 1 < maxVisible) {
    start = Math.max(1, end - maxVisible + 1)
  }
  
  for (let i = start; i <= end; i++) {
    pages.push(i)
  }
  return pages
})

const loadProjects = async () => {
  tableLoading.value = true
  try {
    const res: any = await projectAPI.getList()
    projects.value = res || []
  } catch (error) {
    console.error('获取项目列表失败:', error)
    ElMessage.error('获取项目列表失败')
    projects.value = []
  } finally {
    tableLoading.value = false
  }
}

const handleSubmit = async () => {
  if (!form.value.title) {
    ElMessage.warning('请输入项目名称')
    return
  }
  
  loading.value = true
  try {
    if (editMode.value) {
      await projectAPI.update(editId.value, form.value)
      ElMessage.success('更新成功')
    } else {
      await projectAPI.create(form.value)
      ElMessage.success('创建成功')
    }
    dialogVisible.value = false
    resetForm()
    loadProjects()
  } catch (error) {
    ElMessage.error('操作失败')
  } finally {
    loading.value = false
  }
}

const handleEdit = (row: any) => {
  openDialog(row)
}

const openDialog = (row?: any) => {
  if (row) {
    editMode.value = true
    editId.value = row.id
    form.value = {
      title: row.title,
      category: row.category,
      summary: row.summary
    }
  }
  dialogVisible.value = true
}

const handleDelete = async (id: number) => {
  try {
    await ElMessageBox.confirm('确定要删除这个项目吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    
    await projectAPI.delete(id)
    ElMessage.success('删除成功')
    loadProjects()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

const resetForm = () => {
  editMode.value = false
  editId.value = 0
  form.value = {
    title: '',
    category: '',
    summary: ''
  }
}

const handleSizeChange = () => {
  currentPage.value = 1
}

const handlePageChange = () => {
  // 分页变化时触发
}

onMounted(() => {
  loadProjects()
})
</script>
