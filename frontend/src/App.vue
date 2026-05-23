<template>
  <div class="app-shell">
    <div class="main-content">
      <router-view />
    </div>
    <div class="tab-bar" v-if="showTabBar">
      <div
        class="tab-item"
        :class="{ active: isActive('/') }"
        @click="goTab('/')"
      >
        <span class="tab-icon">📰</span>
        <span class="tab-label">新闻列表</span>
      </div>
      <div
        class="tab-item"
        :class="{ active: isActive('/ai-qa') }"
        @click="goTab('/ai-qa')"
      >
        <span class="tab-icon">🤖</span>
        <span class="tab-label">AI问答</span>
      </div>
      <div
        class="tab-item"
        :class="{ active: isActive('/user/info') }"
        @click="goTab('/user/info')"
      >
        <span class="tab-icon">👤</span>
        <span class="tab-label">我的</span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'

const router = useRouter()
const route = useRoute()

const hiddenRoutes = ['/login', '/register']

const showTabBar = computed(() => {
  return !hiddenRoutes.includes(route.path)
})

const isActive = (path) => {
  if (path === '/') return route.path === '/'
  return route.path.startsWith(path)
}

const goTab = (path) => {
  if (route.path !== path) {
    router.push(path)
  }
}
</script>

<style>
/* 全局重置 — 确保页面占满且无默认边距 */
html, body {
  margin: 0;
  padding: 0;
  height: 100%;
}

#app {
  height: 100%;
}
</style>

<style scoped>
.app-shell {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
}

.main-content {
  flex: 1;
  padding-bottom: 70px; /* 给底部导航栏留空间 */
}

.tab-bar {
  position: fixed;
  bottom: 0;
  left: 0;
  right: 0;
  height: 60px;
  background: white;
  border-top: 1px solid #eee;
  display: flex;
  justify-content: space-around;
  align-items: center;
  z-index: 1000;
  box-shadow: 0 -2px 8px rgba(0,0,0,0.06);
}

.tab-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 2px;
  cursor: pointer;
  padding: 6px 20px;
  border-radius: 8px;
  transition: color 0.2s;
  color: #999;
  user-select: none;
}

.tab-item:hover {
  color: #666;
}

.tab-item.active {
  color: #ff3b3b;
}

.tab-icon {
  font-size: 22px;
}

.tab-label {
  font-size: 12px;
  font-weight: 500;
}
</style>
