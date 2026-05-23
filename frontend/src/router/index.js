import { createRouter, createWebHistory } from 'vue-router'
import Home from '../views/Home.vue'
import NewsDetail from '../views/NewsDetail.vue'
import Login from '../views/Login.vue'
import Register from '../views/Register.vue'
import UserInfo from '../views/UserInfo.vue'
import Favorites from '../views/Favorites.vue'
import AiQA from '../views/AiQA.vue'

const routes = [
  { path: '/', name: 'Home', component: Home },
  { path: '/news/:id', name: 'NewsDetail', component: NewsDetail },
  { path: '/login', name: 'Login', component: Login },
  { path: '/register', name: 'Register', component: Register },
  { path: '/user/info', name: 'UserInfo', component: UserInfo },
  { path: '/favorites', name: 'Favorites', component: Favorites },
  { path: '/ai-qa', name: 'AiQA', component: AiQA },
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
