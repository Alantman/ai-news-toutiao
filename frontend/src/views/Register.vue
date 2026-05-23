<template>
  <div class="auth-page">
    <div class="back-header">
      <span class="back-btn" @click="goBack">&lt; 返回</span>
    </div>

    <div class="auth-card">
      <h2 class="auth-title">注册账号</h2>

      <div class="form-group">
        <label>用户名</label>
        <input v-model="username" type="text" placeholder="请输入用户名" @keyup.enter="register" />
      </div>

      <div class="form-group">
        <label>密码</label>
        <input v-model="password" type="password" placeholder="请输入密码" @keyup.enter="register" />
      </div>

      <div class="form-group">
        <label>确认密码</label>
        <input v-model="confirmPassword" type="password" placeholder="请再次输入密码" @keyup.enter="register" />
      </div>

      <div v-if="errorMsg" class="error-msg">{{ errorMsg }}</div>

      <button class="auth-btn" :disabled="loading" @click="register">
        {{ loading ? '注册中...' : '注册' }}
      </button>

      <div class="auth-switch">
        已有账号？
        <router-link to="/login">去登录</router-link>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'

const API_BASE = 'http://127.0.0.1:8002'
const router = useRouter()

const username = ref('')
const password = ref('')
const confirmPassword = ref('')
const loading = ref(false)
const errorMsg = ref('')

const register = async () => {
  errorMsg.value = ''

  if (!username.value.trim()) {
    errorMsg.value = '请输入用户名'
    return
  }
  if (!password.value) {
    errorMsg.value = '请输入密码'
    return
  }
  if (password.value !== confirmPassword.value) {
    errorMsg.value = '两次密码不一致'
    return
  }

  loading.value = true
  try {
    const response = await axios.post(`${API_BASE}/api/user/register`, {
      username: username.value.trim(),
      password: password.value
    })
    if (response.data.code === 200) {
      localStorage.setItem('token', response.data.data.token)
      localStorage.setItem('userInfo', JSON.stringify(response.data.data.userInfo))
      router.push('/')
    } else {
      errorMsg.value = response.data.message || '注册失败'
    }
  } catch (error) {
    errorMsg.value = error.response?.data?.detail || '注册失败，请稍后重试'
  } finally {
    loading.value = false
  }
}

const goBack = () => {
  router.push('/')
}
</script>

<style scoped>
.auth-page {
  max-width: 420px;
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

.auth-card {
  background: white;
  border-radius: 8px;
  padding: 32px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.1);
}

.auth-title {
  font-size: 24px;
  font-weight: bold;
  color: #1a1a1a;
  text-align: center;
  margin-bottom: 28px;
}

.form-group {
  margin-bottom: 18px;
}

.form-group label {
  display: block;
  font-size: 14px;
  color: #333;
  margin-bottom: 6px;
}

.form-group input {
  width: 100%;
  height: 42px;
  border: 1px solid #e0e0e0;
  border-radius: 6px;
  padding: 0 12px;
  font-size: 14px;
  outline: none;
  transition: border-color 0.2s;
  box-sizing: border-box;
}

.form-group input:focus {
  border-color: #ff3b3b;
}

.error-msg {
  background: #fff0f0;
  color: #ff3b3b;
  font-size: 13px;
  padding: 10px 12px;
  border-radius: 6px;
  margin-bottom: 16px;
}

.auth-btn {
  width: 100%;
  height: 44px;
  background: #ff3b3b;
  color: white;
  border: none;
  border-radius: 6px;
  font-size: 16px;
  cursor: pointer;
  transition: background 0.2s;
  margin-top: 4px;
}

.auth-btn:hover {
  background: #e53030;
}

.auth-btn:disabled {
  background: #ccc;
  cursor: not-allowed;
}

.auth-switch {
  text-align: center;
  margin-top: 20px;
  font-size: 14px;
  color: #999;
}

.auth-switch a {
  color: #ff3b3b;
  text-decoration: none;
}

.auth-switch a:hover {
  text-decoration: underline;
}
</style>
