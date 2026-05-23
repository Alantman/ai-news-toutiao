<template>
  <div class="favorites-page">
    <div class="back-header">
      <span class="back-btn" @click="goBack">&lt; 返回首页</span>
    </div>

    <div class="page-title">
      <h1>我的收藏</h1>
      <span class="total-count" v-if="total > 0">共 {{ total }} 条</span>
      <button class="clear-btn" v-if="total > 0" @click="clearAll" :disabled="clearing">
        {{ clearing ? '清空中...' : '清空收藏' }}
      </button>
    </div>

    <div v-if="loading && list.length === 0" class="loading">加载中...</div>

    <div v-else-if="list.length === 0" class="empty">
      <p>暂无收藏的新闻</p>
      <span class="go-home" @click="goBack">去看看新闻</span>
    </div>

    <div v-else class="fav-list">
      <div class="news-card" v-for="item in list" :key="item.favoriteId">
        <div class="news-content" @click="goDetail(item.id)">
          <h3 class="news-title">{{ item.title }}</h3>
          <p class="news-desc">{{ item.description || '' }}</p>
          <div class="news-meta">
            <span class="news-source">{{ item.author || '未知来源' }}</span>
            <span class="news-views">{{ item.views }} 阅读</span>
            <span class="fav-time">收藏于 {{ formatTime(item.favoriteTime) }}</span>
          </div>
        </div>
        <div class="news-image" v-if="item.image" @click="goDetail(item.id)">
          <img :src="item.image" alt="新闻图片">
        </div>
        <button class="remove-btn" @click.stop="removeFavorite(item)" :disabled="removing === item.favoriteId">
          {{ removing === item.favoriteId ? '取消中...' : '取消收藏' }}
        </button>
      </div>

      <div class="load-more" @click="loadMore" v-if="hasMore">
        {{ loading ? '加载中...' : '加载更多' }}
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'

const API_BASE = 'http://127.0.0.1:8002'
const router = useRouter()

const list = ref([])
const loading = ref(false)
const hasMore = ref(false)
const total = ref(0)
const currentPage = ref(1)
const pageSize = ref(10)
const removing = ref(null)
const clearing = ref(false)

const getFavorites = async (reset = true) => {
  const token = localStorage.getItem('token')
  if (!token) {
    router.push('/login')
    return
  }

  if (loading.value) return
  loading.value = true

  try {
    const page = reset ? 1 : currentPage.value + 1
    const response = await axios.get(`${API_BASE}/api/favorites/list`, {
      params: { page, pageSize: pageSize.value },
      headers: { Authorization: `Bearer ${token}` }
    })

    if (response.data.code === 200) {
      const data = response.data.data
      if (reset) {
        list.value = data.list || []
        currentPage.value = 1
      } else {
        list.value.push(...(data.list || []))
        currentPage.value = page
      }
      total.value = data.total
      hasMore.value = data.hasMore
    }
  } catch (error) {
    console.error('获取收藏列表失败', error)
    if (error.response?.status === 401) {
      localStorage.removeItem('token')
      router.push('/login')
    }
  } finally {
    loading.value = false
  }
}

const removeFavorite = async (item) => {
  const token = localStorage.getItem('token')
  if (!token) return

  removing.value = item.favoriteId
  try {
    await axios.delete(`${API_BASE}/api/favorites/remove`, {
      params: { newsId: item.id },
      headers: { Authorization: `Bearer ${token}` }
    })
    list.value = list.value.filter(i => i.favoriteId !== item.favoriteId)
    total.value--
  } catch (error) {
    console.error('取消收藏失败', error)
  } finally {
    removing.value = null
  }
}

const clearAll = async () => {
  if (!confirm('确定要清空所有收藏吗？此操作不可撤销。')) return

  const token = localStorage.getItem('token')
  if (!token) return

  clearing.value = true
  try {
    await axios.delete(`${API_BASE}/api/favorites/clear`, {
      headers: { Authorization: `Bearer ${token}` }
    })
    list.value = []
    total.value = 0
    hasMore.value = false
  } catch (error) {
    console.error('清空收藏失败', error)
  } finally {
    clearing.value = false
  }
}

const loadMore = () => {
  if (!hasMore.value || loading.value) return
  getFavorites(false)
}

const goDetail = (id) => {
  router.push(`/news/${id}`)
}

const goBack = () => {
  router.push('/')
}

const formatTime = (time) => {
  if (!time) return ''
  const d = new Date(time)
  const pad = n => String(n).padStart(2, '0')
  return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())} ${pad(d.getHours())}:${pad(d.getMinutes())}`
}

onMounted(() => {
  getFavorites()
})
</script>

<style scoped>
.favorites-page {
  max-width: 800px;
  margin: 0 auto;
  padding: 20px;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
}

.back-header {
  margin-bottom: 15px;
}

.back-btn {
  cursor: pointer;
  color: #ff3b3b;
  font-size: 16px;
}

.back-btn:hover {
  text-decoration: underline;
}

.page-title {
  display: flex;
  align-items: baseline;
  gap: 12px;
  margin-bottom: 24px;
  padding-bottom: 16px;
  border-bottom: 2px solid #ff3b3b;
}

.page-title h1 {
  font-size: 24px;
  font-weight: bold;
  color: #1a1a1a;
  margin: 0;
}

.total-count {
  font-size: 14px;
  color: #999;
  flex: 1;
}

.clear-btn {
  padding: 6px 16px;
  background: #fff;
  color: #ff3b3b;
  border: 1px solid #ff3b3b;
  border-radius: 4px;
  font-size: 13px;
  cursor: pointer;
  transition: all 0.2s;
  white-space: nowrap;
}

.clear-btn:hover {
  background: #ff3b3b;
  color: white;
}

.clear-btn:disabled {
  border-color: #ccc;
  color: #ccc;
  background: #f9f9f9;
  cursor: not-allowed;
}

.loading {
  text-align: center;
  padding: 60px 0;
  color: #999;
  font-size: 16px;
}

.empty {
  text-align: center;
  padding: 80px 0;
  color: #999;
}

.empty p {
  font-size: 16px;
  margin-bottom: 16px;
}

.go-home {
  color: #ff3b3b;
  cursor: pointer;
  font-size: 14px;
}

.go-home:hover {
  text-decoration: underline;
}

.fav-list {
  display: flex;
  flex-direction: column;
  gap: 0;
}

.news-card {
  background: white;
  border-radius: 8px;
  padding: 20px;
  margin-bottom: 15px;
  display: flex;
  gap: 16px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.1);
  transition: transform 0.2s;
  align-items: flex-start;
}

.news-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0,0,0,0.15);
}

.news-content {
  flex: 1;
  cursor: pointer;
  min-width: 0;
}

.news-title {
  font-size: 18px;
  font-weight: 600;
  margin: 0 0 8px 0;
  color: #1a1a1a;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.news-desc {
  font-size: 14px;
  color: #666;
  line-height: 1.5;
  margin: 0 0 10px 0;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.news-meta {
  display: flex;
  gap: 16px;
  font-size: 12px;
  color: #999;
  flex-wrap: wrap;
}

.fav-time {
  color: #ff3b3b;
}

.news-image {
  width: 100px;
  height: 70px;
  border-radius: 6px;
  overflow: hidden;
  flex-shrink: 0;
  cursor: pointer;
  background: #f0f0f0;
}

.news-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.remove-btn {
  flex-shrink: 0;
  align-self: center;
  padding: 6px 14px;
  background: #fff;
  color: #ff3b3b;
  border: 1px solid #ff3b3b;
  border-radius: 4px;
  font-size: 13px;
  cursor: pointer;
  transition: all 0.2s;
  white-space: nowrap;
}

.remove-btn:hover {
  background: #ff3b3b;
  color: white;
}

.remove-btn:disabled {
  border-color: #ccc;
  color: #ccc;
  background: #f9f9f9;
  cursor: not-allowed;
}

.load-more {
  text-align: center;
  padding: 15px;
  background: white;
  border-radius: 8px;
  cursor: pointer;
  color: #ff3b3b;
  font-size: 14px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.1);
}

.load-more:hover {
  background: #f9f9f9;
}

@media (max-width: 600px) {
  .news-card {
    flex-wrap: wrap;
  }

  .news-image {
    width: 100%;
    height: 160px;
    order: -1;
  }

  .remove-btn {
    width: 100%;
    margin-top: 8px;
  }
}
</style>
