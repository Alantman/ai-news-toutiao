<template>
  <div class="user-info-page">
    <div class="back-header">
      <span class="back-btn" @click="goBack">&lt; 返回</span>
    </div>

    <div v-if="loading" class="loading">加载中...</div>

    <div v-else-if="user">
      <!-- 用户信息卡片 -->
      <div class="profile-card">
        <div class="avatar-section">
          <img :src="user.avatar" alt="头像" class="avatar" />
        </div>

        <!-- 查看模式 -->
        <div v-if="!isEditing" class="info-section">
          <div class="info-row">
            <span class="label">用户名</span>
            <span class="value">{{ user.username }}</span>
          </div>
          <div class="info-row">
            <span class="label">昵称</span>
            <span class="value">{{ user.nickname || '未设置' }}</span>
          </div>
          <div class="info-row">
            <span class="label">性别</span>
            <span class="value">{{ genderText }}</span>
          </div>
          <div class="info-row">
            <span class="label">个人简介</span>
            <span class="value bio">{{ user.bio || '这个人很懒，什么都没留下' }}</span>
          </div>

          <div class="action-bar">
            <button class="edit-btn" @click="startEdit">编辑资料</button>
          </div>
        </div>

        <!-- 编辑模式 -->
        <div v-else class="info-section">
          <div class="info-row">
            <span class="label">用户名</span>
            <span class="value">{{ user.username }}</span>
          </div>
          <div class="info-row">
            <span class="label">昵称</span>
            <input v-model="editForm.nickname" class="form-input" placeholder="请输入昵称" />
          </div>
          <div class="info-row">
            <span class="label">性别</span>
            <select v-model="editForm.gender" class="form-input">
              <option value="unknown">未设置</option>
              <option value="male">男</option>
              <option value="female">女</option>
            </select>
          </div>
          <div class="info-row">
            <span class="label">个人简介</span>
            <textarea v-model="editForm.bio" class="form-textarea" placeholder="介绍一下自己" rows="4"></textarea>
          </div>

          <div v-if="saveError" class="error-msg">{{ saveError }}</div>

          <div class="action-bar">
            <button class="save-btn" :disabled="saving" @click="saveEdit">
              {{ saving ? '保存中...' : '保存' }}
            </button>
            <button class="cancel-btn" @click="cancelEdit">取消</button>
          </div>
        </div>
      </div>

      <!-- 修改密码卡片 -->
      <div class="profile-card password-card">
        <h3 class="card-title">修改密码</h3>
        <div class="info-section">
          <div class="info-row">
            <span class="label">旧密码</span>
            <input v-model="pwdForm.oldPassword" type="password" class="form-input" placeholder="请输入旧密码" />
          </div>
          <div class="info-row">
            <span class="label">新密码</span>
            <input v-model="pwdForm.newPassword" type="password" class="form-input" placeholder="至少6位" />
          </div>
          <div class="info-row">
            <span class="label">确认密码</span>
            <input v-model="pwdForm.confirmPassword" type="password" class="form-input" placeholder="再次输入新密码" />
          </div>

          <div v-if="pwdError" class="error-msg">{{ pwdError }}</div>
          <div v-if="pwdSuccess" class="success-msg">{{ pwdSuccess }}</div>

          <div class="action-bar">
            <button class="save-btn" :disabled="changingPwd" @click="changePassword">
              {{ changingPwd ? '修改中...' : '修改密码' }}
            </button>
          </div>
        </div>
      </div>
    </div>

    <div v-else class="empty">
      <p>{{ errorMsg }}</p>
      <router-link to="/login" class="login-link">去登录</router-link>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'

const API_BASE = 'http://127.0.0.1:8002'
const router = useRouter()

const user = ref(null)
const loading = ref(true)
const errorMsg = ref('')

const isEditing = ref(false)
const saving = ref(false)
const saveError = ref('')
const editForm = ref({
  nickname: '',
  gender: 'unknown',
  bio: ''
})

const pwdForm = ref({
  oldPassword: '',
  newPassword: '',
  confirmPassword: ''
})
const changingPwd = ref(false)
const pwdError = ref('')
const pwdSuccess = ref('')

const genderText = computed(() => {
  if (!user.value) return ''
  const map = { male: '男', female: '女', unknown: '未设置' }
  return map[user.value.gender] || '未设置'
})

const getUserInfo = async () => {
  loading.value = true
  const token = localStorage.getItem('token')
  if (!token) {
    errorMsg.value = '请先登录'
    loading.value = false
    return
  }

  try {
    const response = await axios.get(`${API_BASE}/api/user/info`, {
      headers: { Authorization: `Bearer ${token}` }
    })
    if (response.data.code === 200) {
      user.value = response.data.data
      localStorage.setItem('userInfo', JSON.stringify(response.data.data))
    }
  } catch (error) {
    errorMsg.value = error.response?.data?.detail || '获取用户信息失败'
    user.value = null
  } finally {
    loading.value = false
  }
}

const startEdit = () => {
  editForm.value = {
    nickname: user.value.nickname || '',
    gender: user.value.gender || 'unknown',
    bio: user.value.bio || ''
  }
  saveError.value = ''
  isEditing.value = true
}

const cancelEdit = () => {
  isEditing.value = false
  saveError.value = ''
}

const saveEdit = async () => {
  saving.value = true
  saveError.value = ''

  const token = localStorage.getItem('token')
  try {
    const response = await axios.put(
      `${API_BASE}/api/user/update`,
      editForm.value,
      { headers: { Authorization: `Bearer ${token}` } }
    )
    if (response.data.code === 200) {
      user.value = { ...user.value, ...response.data.data }
      localStorage.setItem('userInfo', JSON.stringify(user.value))
      isEditing.value = false
    }
  } catch (error) {
    saveError.value = error.response?.data?.message || '保存失败'
  } finally {
    saving.value = false
  }
}

const changePassword = async () => {
  pwdError.value = ''
  pwdSuccess.value = ''

  if (!pwdForm.value.oldPassword) {
    pwdError.value = '请输入旧密码'
    return
  }
  if (!pwdForm.value.newPassword || pwdForm.value.newPassword.length < 6) {
    pwdError.value = '新密码至少需要6位'
    return
  }
  if (pwdForm.value.newPassword !== pwdForm.value.confirmPassword) {
    pwdError.value = '两次密码输入不一致'
    return
  }

  changingPwd.value = true
  const token = localStorage.getItem('token')
  try {
    const response = await axios.put(
      `${API_BASE}/api/user/update/password`,
      {
        oldPassword: pwdForm.value.oldPassword,
        newPassword: pwdForm.value.newPassword
      },
      { headers: { Authorization: `Bearer ${token}` } }
    )
    if (response.data.code === 200) {
      pwdSuccess.value = '密码修改成功'
      pwdForm.value = { oldPassword: '', newPassword: '', confirmPassword: '' }
    }
  } catch (error) {
    pwdError.value = error.response?.data?.message || '修改密码失败'
  } finally {
    changingPwd.value = false
  }
}

const goBack = () => {
  router.push('/')
}

onMounted(() => {
  getUserInfo()
})
</script>

<style scoped>
.user-info-page {
  max-width: 500px;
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

.loading {
  text-align: center;
  padding: 60px 0;
  color: #999;
  font-size: 16px;
}

.profile-card {
  background: white;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 2px 12px rgba(0,0,0,0.08);
  margin-bottom: 20px;
}

.password-card .avatar-section {
  display: none;
}

.card-title {
  font-size: 18px;
  font-weight: bold;
  color: #1a1a1a;
  padding: 20px 24px 0;
  margin: 0;
}

.avatar-section {
  background: linear-gradient(135deg, #ff3b3b, #ff6b3b);
  padding: 40px 0;
  display: flex;
  justify-content: center;
}

.avatar {
  width: 100px;
  height: 100px;
  border-radius: 50%;
  border: 4px solid rgba(255,255,255,0.4);
  object-fit: cover;
  background: white;
}

.info-section {
  padding: 24px;
}

.info-row {
  display: flex;
  align-items: center;
  padding: 14px 0;
  border-bottom: 1px solid #f5f5f5;
}

.info-row:last-of-type {
  border-bottom: none;
}

.label {
  width: 70px;
  color: #999;
  font-size: 14px;
  flex-shrink: 0;
}

.value {
  color: #1a1a1a;
  font-size: 14px;
  flex: 1;
}

.value.bio {
  line-height: 1.5;
}

.form-input {
  flex: 1;
  height: 36px;
  border: 1px solid #e0e0e0;
  border-radius: 6px;
  padding: 0 10px;
  font-size: 14px;
  outline: none;
  transition: border-color 0.2s;
  box-sizing: border-box;
}

.form-input:focus {
  border-color: #ff3b3b;
}

.form-textarea {
  flex: 1;
  border: 1px solid #e0e0e0;
  border-radius: 6px;
  padding: 8px 10px;
  font-size: 14px;
  outline: none;
  resize: vertical;
  font-family: inherit;
  transition: border-color 0.2s;
  box-sizing: border-box;
}

.form-textarea:focus {
  border-color: #ff3b3b;
}

.error-msg {
  background: #fff0f0;
  color: #ff3b3b;
  font-size: 13px;
  padding: 10px 12px;
  border-radius: 6px;
  margin-top: 12px;
}

.success-msg {
  background: #f0fff0;
  color: #2e7d32;
  font-size: 13px;
  padding: 10px 12px;
  border-radius: 6px;
  margin-top: 12px;
}

.action-bar {
  display: flex;
  gap: 12px;
  margin-top: 20px;
}

.edit-btn {
  width: 100%;
  height: 40px;
  background: #ff3b3b;
  color: white;
  border: none;
  border-radius: 6px;
  font-size: 14px;
  cursor: pointer;
  transition: background 0.2s;
}

.edit-btn:hover {
  background: #e53030;
}

.save-btn {
  flex: 1;
  height: 40px;
  background: #ff3b3b;
  color: white;
  border: none;
  border-radius: 6px;
  font-size: 14px;
  cursor: pointer;
  transition: background 0.2s;
}

.save-btn:hover {
  background: #e53030;
}

.save-btn:disabled {
  background: #ccc;
  cursor: not-allowed;
}

.cancel-btn {
  flex: 1;
  height: 40px;
  background: #f5f5f5;
  color: #666;
  border: none;
  border-radius: 6px;
  font-size: 14px;
  cursor: pointer;
  transition: background 0.2s;
}

.cancel-btn:hover {
  background: #e8e8e8;
}

.empty {
  text-align: center;
  padding: 60px 0;
  color: #999;
  font-size: 16px;
}

.login-link {
  display: inline-block;
  margin-top: 16px;
  color: #ff3b3b;
  text-decoration: none;
  font-size: 14px;
}

.login-link:hover {
  text-decoration: underline;
}
</style>
