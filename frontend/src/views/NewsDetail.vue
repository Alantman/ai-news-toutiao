<template>
  <div class="detail-page">
    <div class="back-header">
      <span class="back-btn" @click="goBack">&lt; 返回</span>
    </div>

    <div v-if="loading" class="loading">加载中...</div>

    <div v-else-if="news" class="detail-content">
      <div class="title-row">
        <h1 class="detail-title">{{ news.title }}</h1>
        <span class="favorite-star" :class="{ favorited: isFavorited }" @click.stop="toggleFavorite" :title="isFavorited ? '已收藏' : '收藏'">
          {{ isFavorited ? '★' : '☆' }}
        </span>
      </div>
      <div class="detail-meta">
        <span class="author-name" @click="goUserInfo">{{ news.author }}</span>
        <span>{{ news.publishTime }}</span>
        <span>{{ news.views }} 阅读</span>
      </div>
      <div v-if="news.image" class="detail-image">
        <img :src="news.image" alt="封面图">
      </div>
      <div class="detail-body" v-html="news.content"></div>

      <div v-if="relatedNews.length > 0" class="related-section">
        <h2>相关新闻</h2>
        <div class="related-item" v-for="item in relatedNews" :key="item.id" @click="goDetail(item.id)">
          <div class="related-info">
            <h3>{{ item.title }}</h3>
            <span class="related-meta">{{ item.author }} · {{ item.views }} 阅读</span>
          </div>
          <div class="related-img" v-if="item.image">
            <img :src="item.image" alt="">
          </div>
        </div>
      </div>
    </div>

    <div v-else class="empty">新闻不存在</div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import axios from 'axios'

const API_BASE = 'http://127.0.0.1:8002'

const route = useRoute()
const router = useRouter()

const news = ref(null)
const relatedNews = ref([])
const loading = ref(true)
const isFavorited = ref(false)

const getDetail = async () => {
  loading.value = true
  try {
    const id = route.params.id
    const response = await axios.get(`${API_BASE}/api/news/detail`, { params: { id } })
    if (response.data.code === 200) {
      news.value = response.data.data
      relatedNews.value = response.data.data.relatedNews || []
      checkFavorite()
    }
  } catch (error) {
    console.error('获取新闻详情失败', error)
    news.value = null
  } finally {
    loading.value = false
  }
}

const checkFavorite = async () => {
  const token = localStorage.getItem('token')
  if (!token) return
  try {
    const id = route.params.id
    const response = await axios.get(`${API_BASE}/api/favorites/check`, {
      params: { newsId: id },
      headers: { Authorization: `Bearer ${token}` }
    })
    if (response.data.code === 200) {
      isFavorited.value = response.data.data.isFavorite
    }
  } catch {
    // 未登录或无权限，忽略
  }
}

const toggleFavorite = async () => {
  const token = localStorage.getItem('token')
  if (!token) {
    router.push('/login')
    return
  }
  const id = route.params.id
  const headers = { Authorization: `Bearer ${token}` }
  try {
    if (isFavorited.value) {
      await axios.delete(`${API_BASE}/api/favorites/remove`, {
        params: { newsId: id },
        headers
      })
      isFavorited.value = false
    } else {
      await axios.post(`${API_BASE}/api/favorites/add`,
        { newsId: Number(id) },
        { headers }
      )
      isFavorited.value = true
    }
  } catch (error) {
    console.error('收藏操作失败', error)
  }
}

const goBack = () => {
  router.push('/')
}

const goUserInfo = () => {
  router.push('/user/info')
}

const goDetail = (id) => {
  router.push(`/news/${id}`)
}

onMounted(() => {
  getDetail()
})

// 监听路由参数变化，切换相关新闻时重新加载
watch(() => route.params.id, () => {
  getDetail()
})
</script>

<style scoped>
.detail-page {
  max-width: 800px;
  margin: 0 auto;
  padding: 20px;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
}

.back-header {
  margin-bottom: 20px;
}

.back-btn {
  cursor: pointer;
  color: #ff3b3b;
  font-size: 16px;
}

.back-btn:hover {
  text-decoration: underline;
}

.author-name {
  cursor: pointer;
  color: #ff3b3b;
}

.author-name:hover {
  text-decoration: underline;
}

.loading, .empty {
  text-align: center;
  padding: 60px 0;
  color: #999;
  font-size: 16px;
}

.title-row {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 12px;
  margin-bottom: 15px;
}

.favorite-star {
  flex-shrink: 0;
  font-size: 32px;
  cursor: pointer;
  color: #ccc;
  transition: color 0.2s, transform 0.2s;
  user-select: none;
  line-height: 1;
}

.favorite-star:hover {
  transform: scale(1.2);
}

.favorite-star.favorited {
  color: #ffc107;
}

.detail-title {
  font-size: 28px;
  font-weight: bold;
  color: #1a1a1a;
  margin: 0;
  line-height: 1.4;
  flex: 1;
}

.detail-meta {
  display: flex;
  gap: 20px;
  font-size: 14px;
  color: #999;
  margin-bottom: 20px;
  padding-bottom: 20px;
  border-bottom: 1px solid #f0f0f0;
}

.detail-image {
  margin-bottom: 20px;
  border-radius: 8px;
  overflow: hidden;
}

.detail-image img {
  width: 100%;
  display: block;
}

.detail-body {
  font-size: 16px;
  line-height: 1.8;
  color: #333;
  margin-bottom: 40px;
}

.related-section {
  border-top: 2px solid #ff3b3b;
  padding-top: 20px;
}

.related-section h2 {
  font-size: 20px;
  margin-bottom: 15px;
  color: #1a1a1a;
}

.related-item {
  display: flex;
  gap: 15px;
  padding: 15px 0;
  border-bottom: 1px solid #f0f0f0;
  cursor: pointer;
}

.related-item:hover {
  background: #f9f9f9;
}

.related-info {
  flex: 1;
}

.related-info h3 {
  font-size: 16px;
  font-weight: 500;
  margin-bottom: 8px;
  color: #1a1a1a;
}

.related-meta {
  font-size: 12px;
  color: #999;
}

.related-img {
  width: 120px;
  height: 80px;
  border-radius: 6px;
  overflow: hidden;
  flex-shrink: 0;
  background: #f0f0f0;
}

.related-img img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}
</style>
