<template>
  <div>
    <div class="mb-6 flex flex-col md:flex-row md:items-center md:justify-between gap-4">
      <div>
        <h2 class="text-2xl font-bold text-gray-900 mb-2">论文管理</h2>
        <p class="text-gray-500">管理所有论文信息，包括添加、编辑和删除。</p>
      </div>
      <button @click="openDialog()" class="btn btn-primary">
        <i class="fa fa-plus"></i>
        <span>新建论文</span>
      </button>
    </div>

    <div class="card mb-6">
      <div class="grid grid-cols-1 md:grid-cols-4 gap-4">
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">论文标题</label>
          <input type="text" v-model="searchText" placeholder="输入论文标题" class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary focus:border-transparent">
        </div>
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">期刊</label>
          <select class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary focus:border-transparent">
            <option value="">全部期刊</option>
          </select>
        </div>
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">发表年份</label>
          <select class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary focus:border-transparent">
            <option value="">全部年份</option>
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

    <div class="card" v-loading="tableLoading">
      <div class="overflow-x-auto">
        <table class="min-w-full divide-y divide-gray-200">
          <thead>
            <tr>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider bg-gray-50">ID</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider bg-gray-50">论文标题</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider bg-gray-50">期刊</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider bg-gray-50">发表日期</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider bg-gray-50">创建时间</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider bg-gray-50">操作</th>
            </tr>
          </thead>
          <tbody class="bg-white divide-y divide-gray-200">
            <tr v-for="item in paginatedPapers" :key="item.id" class="hover:bg-gray-50">
              <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900">{{ item.id }}</td>
              <td class="px-6 py-4 text-sm text-gray-900 max-w-md truncate">{{ item.title }}</td>
              <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900">{{ item.journal }}</td>
              <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900">{{ item.publish_date }}</td>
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
          显示 {{ (currentPage - 1) * pageSize + 1 }} 至 {{ Math.min(currentPage * pageSize, filteredPapers.length) }}，共 {{ filteredPapers.length }} 条记录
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

    <el-dialog v-model="dialogVisible" :title="editMode ? '编辑论文' : '新建论文'" width="600px">
      <el-form :model="form">
        <el-form-item label="论文标题">
          <el-input v-model="form.title" />
        </el-form-item>
        <el-form-item label="期刊">
          <el-input v-model="form.journal" />
        </el-form-item>
        <el-form-item label="DOI">
          <el-input v-model="form.doi" />
        </el-form-item>
        <el-form-item label="摘要">
          <el-input v-model="form.abstract" type="textarea" />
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
import { paperAPI } from '../api'

const papers = ref<any[]>([])
const dialogVisible = ref(false)
const loading = ref(false)
const editMode = ref(false)
const editId = ref(0)
const searchText = ref('')
const tableLoading = ref(false)
const currentPage = ref(1)
const pageSize = ref(20)
const form = ref({
  title: '',
  journal: '',
  publish_date: '',
  doi: '',
  abstract: ''
})

const filteredPapers = computed(() => {
  if (!searchText.value) return papers.value
  return papers.value.filter((item: any) => 
    item.title.includes(searchText.value)
  )
})

const paginatedPapers = computed(() => {
  const start = (currentPage.value - 1) * pageSize.value
  const end = start + pageSize.value
  return filteredPapers.value.slice(start, end)
})

const totalPages = computed(() => Math.ceil(filteredPapers.value.length / pageSize.value))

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

const loadPapers = async () => {
  tableLoading.value = true
  try {
    const res: any = await paperAPI.getList()
    papers.value = res || []
  } catch (error) {
    console.error('获取论文列表失败:', error)
    ElMessage.error('获取论文列表失败')
    papers.value = []
  } finally {
    tableLoading.value = false
  }
}

const handleSubmit = async () => {
  if (!form.value.title) {
    ElMessage.warning('请输入论文标题')
    return
  }
  
  loading.value = true
  try {
    if (editMode.value) {
      await paperAPI.update(editId.value, form.value)
      ElMessage.success('更新成功')
    } else {
      await paperAPI.create(form.value)
      ElMessage.success('创建成功')
    }
    dialogVisible.value = false
    resetForm()
    loadPapers()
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
      journal: row.journal,
      publish_date: row.publish_date,
      doi: row.doi,
      abstract: row.abstract
    }
  }
  dialogVisible.value = true
}

const handleDelete = async (id: number) => {
  try {
    await ElMessageBox.confirm('确定要删除这篇论文吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    
    await paperAPI.delete(id)
    ElMessage.success('删除成功')
    loadPapers()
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
    journal: '',
    publish_date: '',
    doi: '',
    abstract: ''
  }
}

onMounted(() => {
  loadPapers()
})
</script>
