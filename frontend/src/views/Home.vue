<template>
  <div class="app">
    <!-- 头部导航栏 -->
    <div class="header">
      <div class="logo">头条</div>
      <div class="nav">
        <span v-for="item in navList" :key="item.id" :class="{ active: currentNav === item.id }" @click="switchNav(item.id)">
          {{ item.name }}
        </span>
      </div>
      <div class="user-area">
        <template v-if="userInfo">
          <span class="fav-btn" @click="goFavorites">我的收藏</span>
          <span class="user-name">{{ userInfo.username }}</span>
          <span class="logout-btn" @click="logout">退出</span>
        </template>
        <template v-else>
          <router-link to="/login" class="auth-link">登录</router-link>
          <router-link to="/register" class="auth-link register-link">注册</router-link>
        </template>
      </div>
    </div>

    <!-- 主要内容区域 -->
    <div class="main">
      <!-- 左侧热搜榜 -->
      <div class="hot-list">
        <div class="hot-title">热搜榜</div>
        <div class="hot-item" v-for="(item, index) in hotList" :key="index" @click="goDetail(item.id)">
          <span class="hot-rank" :class="getRankClass(index)">{{ index + 1 }}</span>
          <span class="hot-name">{{ item.title }}</span>
          <span class="hot-read">{{ item.readCount }}阅读</span>
        </div>
      </div>

      <!-- 右侧新闻列表 -->
      <div class="news-list">
        <div class="news-card" v-for="(item, index) in newsList" :key="index" @click="goDetail(item.id)">
          <div class="news-content">
            <h3 class="news-title">{{ item.title }}</h3>
            <p class="news-summary">{{ item.summary }}</p>
            <div class="news-meta">
              <span class="news-source">{{ item.source }}</span>
              <span class="news-read">{{ item.readCount }}阅读</span>
            </div>
          </div>
          <div class="news-image" v-if="item.image">
            <img :src="item.image" alt="新闻图片">
          </div>
        </div>

        <!-- 加载更多 -->
        <div class="load-more" @click="loadMore" v-if="hasMore">
          {{ loading ? '加载中...' : '加载更多' }}
        </div>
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

const navList = ref([])
const currentNav = ref(null)

const hotList = ref([])

const newsList = ref([])
const loading = ref(false)
const hasMore = ref(true)
const currentPage = ref(1)
const pageSize = ref(10)

const userInfo = ref(null)

// 初始化用户状态（从 localStorage 读取）
const stored = localStorage.getItem('userInfo')
if (stored) {
  try {
    userInfo.value = JSON.parse(stored)
  } catch {
    localStorage.removeItem('userInfo')
  }
}

const logout = () => {
  localStorage.removeItem('token')
  localStorage.removeItem('userInfo')
  userInfo.value = null
}

// 获取导航分类（从后端加载）
const getCategories = async () => {
  try {
    const response = await axios.get(`${API_BASE}/api/news/categories`)
    if (response.data.code === 200) {
      navList.value = response.data.data
      if (navList.value.length > 0) {
        currentNav.value = navList.value[0].id
        getNewsList(true)
      }
    }
  } catch (error) {
    console.error('获取分类失败，使用默认导航', error)
    navList.value = [
      { id: 1, name: '社会' },
      { id: 2, name: '国内' },
      { id: 3, name: '国际' },
      { id: 4, name: '娱乐' },
      { id: 5, name: '体育' },
      { id: 6, name: '科技' }
    ]
    currentNav.value = 1
    getNewsList(true)
  }
}

// 获取热搜榜
const getHotList = async () => {
  try {
    const response = await axios.get(`${API_BASE}/api/news/hot`)
    if (response.data.code === 200) {
      hotList.value = response.data.data.map(item => ({
        ...item,
        readCount: item.views
      }))
    }
  } catch (error) {
    console.error('获取热搜失败', error)
  }
}

// 获取新闻列表
const getNewsList = async (reset = true) => {
  if (loading.value) return

  loading.value = true

  try {
    const page = reset ? 1 : currentPage.value + 1
    const response = await axios.get(`${API_BASE}/api/news/list`, {
      params: {
        categoryId: currentNav.value,
        page: page,
        pageSize: pageSize.value
      }
    })

    if (response.data.code === 200) {
      const data = response.data.data
      const list = (data.list || []).map(item => ({
        ...item,
        summary: item.content ? item.content.substring(0, 80) : '',
        source: item.author || '未知来源',
        readCount: item.views
      }))

      if (reset) {
        newsList.value = list
        currentPage.value = 1
      } else {
        newsList.value.push(...list)
        currentPage.value = page
      }

      hasMore.value = data.hasMore
    }
  } catch (error) {
    console.error('获取新闻列表失败', error)
  } finally {
    loading.value = false
  }
}

// 切换导航
const switchNav = (id) => {
  if (currentNav.value === id) return
  currentNav.value = id
  getNewsList(true)
}

// 加载更多
const loadMore = () => {
  if (!hasMore.value || loading.value) return
  getNewsList(false)
}

// 跳转详情
const goDetail = (id) => {
  router.push(`/news/${id}`)
}

// 跳转收藏列表
const goFavorites = () => {
  router.push('/favorites')
}

// 获取排名样式
const getRankClass = (index) => {
  if (index === 0) return 'rank-1'
  if (index === 1) return 'rank-2'
  if (index === 2) return 'rank-3'
  return ''
}

onMounted(() => {
  getCategories()
  getHotList()
})
</script>

<style scoped>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

.app {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  background: #f5f5f5;
  min-height: 100vh;
}

/* 头部样式 */
.header {
  background: white;
  padding: 15px 20px;
  border-radius: 8px;
  margin-bottom: 20px;
  display: flex;
  align-items: center;
  box-shadow: 0 1px 3px rgba(0,0,0,0.1);
}

.logo {
  font-size: 28px;
  font-weight: bold;
  color: #ff3b3b;
  margin-right: 40px;
  cursor: pointer;
}

.nav {
  display: flex;
  gap: 25px;
  font-size: 16px;
  flex: 1;
}

.nav span {
  cursor: pointer;
  color: #333;
  transition: color 0.3s;
}

.nav span:hover,
.nav span.active {
  color: #ff3b3b;
}

/* 用户区域 */
.user-area {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-left: auto;
  font-size: 14px;
}

.user-name {
  color: #333;
  font-weight: 500;
}

.fav-btn {
  color: #ff3b3b;
  cursor: pointer;
  font-weight: 500;
}

.fav-btn:hover {
  color: #e53030;
}

.logout-btn {
  color: #999;
  cursor: pointer;
}

.logout-btn:hover {
  color: #ff3b3b;
}

.auth-link {
  color: #333;
  text-decoration: none;
  padding: 4px 12px;
  border-radius: 4px;
  transition: color 0.2s;
}

.auth-link:hover {
  color: #ff3b3b;
}

.register-link {
  background: #ff3b3b;
  color: white;
}

.register-link:hover {
  background: #e53030;
  color: white;
}

/* 主要内容区域 */
.main {
  display: flex;
  gap: 20px;
}

/* 热搜榜样式 */
.hot-list {
  width: 280px;
  background: white;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.1);
  height: fit-content;
}

.hot-title {
  font-size: 20px;
  font-weight: bold;
  padding-bottom: 15px;
  border-bottom: 2px solid #ff3b3b;
  margin-bottom: 15px;
}

.hot-item {
  display: flex;
  align-items: center;
  padding: 12px 0;
  border-bottom: 1px solid #f0f0f0;
  cursor: pointer;
}

.hot-item:hover {
  background: #f9f9f9;
}

.hot-rank {
  width: 30px;
  font-size: 16px;
  font-weight: bold;
  color: #999;
}

.hot-rank.rank-1 {
  color: #ff3b3b;
}

.hot-rank.rank-2 {
  color: #ff6b3b;
}

.hot-rank.rank-3 {
  color: #ff9b3b;
}

.hot-name {
  flex: 1;
  font-size: 14px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.hot-read {
  font-size: 12px;
  color: #999;
}

/* 新闻列表样式 */
.news-list {
  flex: 1;
}

.news-card {
  background: white;
  border-radius: 8px;
  padding: 20px;
  margin-bottom: 15px;
  display: flex;
  gap: 20px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.1);
  transition: transform 0.2s;
  cursor: pointer;
}

.news-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 4px 12px rgba(0,0,0,0.15);
}

.news-content {
  flex: 1;
}

.news-title {
  font-size: 18px;
  font-weight: 600;
  margin-bottom: 10px;
  color: #1a1a1a;
}

.news-summary {
  font-size: 14px;
  color: #666;
  line-height: 1.5;
  margin-bottom: 12px;
}

.news-meta {
  display: flex;
  gap: 20px;
  font-size: 12px;
  color: #999;
}

.news-image {
  width: 120px;
  height: 80px;
  background: #f0f0f0;
  border-radius: 6px;
  overflow: hidden;
}

.news-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.load-more {
  text-align: center;
  padding: 15px;
  background: white;
  border-radius: 8px;
  cursor: pointer;
  color: #ff3b3b;
  font-size: 14px;
}

.load-more:hover {
  background: #f9f9f9;
}

/* 响应式 */
@media (max-width: 768px) {
  .main {
    flex-direction: column;
  }

  .hot-list {
    width: 100%;
  }

  .nav {
    gap: 12px;
    font-size: 14px;
  }

  .logo {
    font-size: 22px;
    margin-right: 20px;
  }
}
</style>
