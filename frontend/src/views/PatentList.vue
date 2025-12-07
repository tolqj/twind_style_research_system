<template>
  <div>
    <div class="mb-6 flex flex-col md:flex-row md:items-center md:justify-between gap-4">
      <div>
        <h2 class="text-2xl font-bold text-gray-900 mb-2">专利管理</h2>
        <p class="text-gray-500">管理所有专利信息，包括添加、编辑和删除。</p>
      </div>
      <button @click="openDialog()" class="btn btn-primary">
        <i class="fa fa-plus"></i>
        <span>新建专利</span>
      </button>
    </div>

    <div class="card mb-6">
      <div class="grid grid-cols-1 md:grid-cols-4 gap-4">
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">专利名称</label>
          <input type="text" v-model="searchText" placeholder="输入专利名称" class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary focus:border-transparent">
        </div>
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">状态筛选</label>
          <select v-model="statusFilter" class="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-primary focus:border-transparent">
            <option value="">全部状态</option>
            <option value="初审">初审</option>
            <option value="实质审查">实质审查</option>
            <option value="已授权">已授权</option>
            <option value="已驳回">已驳回</option>
          </select>
        </div>
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-1">申请年份</label>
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

    <div class="card" v-loading="loading">
      <div class="overflow-x-auto">
        <table class="min-w-full divide-y divide-gray-200">
          <thead>
            <tr>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider bg-gray-50">ID</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider bg-gray-50">专利名称</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider bg-gray-50">专利号</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider bg-gray-50">发明人</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider bg-gray-50">申请日期</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider bg-gray-50">状态</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider bg-gray-50">创建时间</th>
              <th class="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider bg-gray-50">操作</th>
            </tr>
          </thead>
          <tbody class="bg-white divide-y divide-gray-200">
            <tr v-for="item in paginatedPatents" :key="item.id" class="hover:bg-gray-50">
              <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900">{{ item.id }}</td>
              <td class="px-6 py-4 text-sm text-gray-900 max-w-md truncate">{{ item.title }}</td>
              <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900">{{ item.patent_no }}</td>
              <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900">{{ item.inventors }}</td>
              <td class="px-6 py-4 whitespace-nowrap text-sm text-gray-900">{{ item.apply_date }}</td>
              <td class="px-6 py-4 whitespace-nowrap text-sm">
                <span v-if="item.status === '初审'" class="badge badge-info">{{ item.status }}</span>
                <span v-else-if="item.status === '实质审查'" class="badge badge-warning">{{ item.status }}</span>
                <span v-else-if="item.status === '已授权'" class="badge badge-success">{{ item.status }}</span>
                <span v-else-if="item.status === '已驳回'" class="badge badge-danger">{{ item.status }}</span>
                <span v-else class="badge badge-info">{{ item.status }}</span>
              </td>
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
          显示 {{ (currentPage - 1) * pageSize + 1 }} 至 {{ Math.min(currentPage * pageSize, filteredPatents.length) }}，共 {{ filteredPatents.length }} 条记录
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

    <el-dialog v-model="dialogVisible" :title="editMode ? '编辑专利' : '新建专利'" width="600px">
      <el-form :model="form" label-width="100px">
        <el-form-item label="专利名称">
          <el-input v-model="form.title" />
        </el-form-item>
        <el-form-item label="专利号">
          <el-input v-model="form.patent_no" />
        </el-form-item>
        <el-form-item label="发明人">
          <el-input v-model="form.inventors" placeholder="多个发明人用分号分隔" />
        </el-form-item>
        <el-form-item label="申请日期">
          <el-date-picker v-model="form.apply_date" type="date" value-format="YYYY-MM-DD" />
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="form.status" placeholder="请选择">
            <el-option label="初审" value="初审" />
            <el-option label="实质审查" value="实质审查" />
            <el-option label="已授权" value="已授权" />
            <el-option label="已驳回" value="已驳回" />
          </el-select>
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
import { patentAPI } from '../api'

const patents = ref<any[]>([])
const dialogVisible = ref(false)
const loading = ref(false)
const editMode = ref(false)
const editId = ref(0)
const searchText = ref('')
const statusFilter = ref('')
const currentPage = ref(1)
const pageSize = ref(20)

const form = ref({
  title: '',
  patent_no: '',
  inventors: '',
  apply_date: '',
  status: ''
})

const filteredPatents = computed(() => {
  return patents.value.filter((item: any) => {
    const matchSearch = !searchText.value || item.title.includes(searchText.value)
    const matchStatus = !statusFilter.value || item.status === statusFilter.value
    return matchSearch && matchStatus
  })
})

const paginatedPatents = computed(() => {
  const start = (currentPage.value - 1) * pageSize.value
  const end = start + pageSize.value
  return filteredPatents.value.slice(start, end)
})

const totalPages = computed(() => Math.ceil(filteredPatents.value.length / pageSize.value))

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

const fetchPatents = async () => {
  try {
    const res: any = await patentAPI.getList()
    patents.value = res || []
  } catch (error) {
    console.error('获取专利列表失败:', error)
    ElMessage.error('获取专利列表失败')
    patents.value = []
  }
}

const handleSubmit = async () => {
  if (!form.value.title) {
    ElMessage.warning('请输入专利名称')
    return
  }
  
  loading.value = true
  try {
    if (editMode.value) {
      await patentAPI.update(editId.value, form.value)
      ElMessage.success('更新成功')
    } else {
      await patentAPI.create(form.value)
      ElMessage.success('创建成功')
    }
    dialogVisible.value = false
    resetForm()
    fetchPatents()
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
      patent_no: row.patent_no,
      inventors: row.inventors,
      apply_date: row.apply_date,
      status: row.status
    }
  }
  dialogVisible.value = true
}

const handleDelete = async (id: number) => {
  try {
    await ElMessageBox.confirm('确定要删除这条专利记录吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    })
    
    await patentAPI.delete(id)
    ElMessage.success('删除成功')
    fetchPatents()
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
    patent_no: '',
    inventors: '',
    apply_date: '',
    status: ''
  }
}

onMounted(() => {
  fetchPatents()
})
</script>
