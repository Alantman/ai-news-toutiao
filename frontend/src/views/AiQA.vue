<template>
  <div class="ai-qa-page">
    <div class="qa-container">
      <div class="qa-icon">🤖</div>
      <h2 class="qa-title">AI 智能问答</h2>
      <p class="qa-desc">向 AI 提问，获取智能回答</p>
      <div class="qa-input-area">
        <input
          v-model="question"
          class="qa-input"
          placeholder="请输入你的问题..."
          :disabled="loading"
          @keyup.enter="askQuestion"
        />
        <button class="qa-submit" :disabled="loading" @click="askQuestion">
          {{ loading ? '思考中...' : '发送' }}
        </button>
      </div>

      <div v-if="errorMsg" class="qa-error">{{ errorMsg }}</div>

      <div v-if="reply" class="qa-reply">
        <div class="reply-header">AI 回复</div>
        <div class="reply-content">{{ reply }}</div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import axios from 'axios'

const API_BASE = 'http://127.0.0.1:8002'

const question = ref('')
const reply = ref('')
const loading = ref(false)
const errorMsg = ref('')

const askQuestion = async () => {
  const q = question.value.trim()
  if (!q || loading.value) return

  loading.value = true
  errorMsg.value = ''
  reply.value = ''

  try {
    const response = await axios.post(`${API_BASE}/api/ai/chat`, { question: q })
    if (response.data.code === 200) {
      reply.value = response.data.data.answer
    }
  } catch (error) {
    errorMsg.value = error.response?.data?.detail || '请求失败，请检查后端服务是否正常运行'
  } finally {
    loading.value = false
    question.value = ''
  }
}
</script>

<style scoped>
.ai-qa-page {
  max-width: 700px;
  margin: 0 auto;
  padding: 20px;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
}

.qa-container {
  text-align: center;
  padding-top: 60px;
}

.qa-icon {
  font-size: 64px;
  margin-bottom: 20px;
}

.qa-title {
  font-size: 24px;
  font-weight: bold;
  color: #1a1a1a;
  margin-bottom: 8px;
}

.qa-desc {
  font-size: 14px;
  color: #999;
  margin-bottom: 32px;
}

.qa-input-area {
  display: flex;
  gap: 10px;
  max-width: 500px;
  margin: 0 auto;
}

.qa-input {
  flex: 1;
  height: 44px;
  border: 1px solid #e0e0e0;
  border-radius: 22px;
  padding: 0 20px;
  font-size: 14px;
  outline: none;
  transition: border-color 0.2s;
  box-sizing: border-box;
}

.qa-input:focus {
  border-color: #ff3b3b;
}

.qa-submit {
  height: 44px;
  padding: 0 24px;
  background: #ff3b3b;
  color: white;
  border: none;
  border-radius: 22px;
  font-size: 14px;
  cursor: pointer;
  transition: background 0.2s;
}

.qa-submit:hover:not(:disabled) {
  background: #e53030;
}

.qa-submit:disabled {
  background: #ccc;
  cursor: not-allowed;
}

.qa-error {
  margin-top: 20px;
  background: #fff0f0;
  color: #ff3b3b;
  font-size: 14px;
  padding: 12px 20px;
  border-radius: 8px;
  max-width: 500px;
  margin-left: auto;
  margin-right: auto;
}

.qa-reply {
  margin-top: 30px;
  background: white;
  border-radius: 12px;
  box-shadow: 0 2px 12px rgba(0,0,0,0.08);
  overflow: hidden;
  text-align: left;
}

.reply-header {
  padding: 14px 20px;
  font-size: 14px;
  font-weight: 600;
  color: #ff3b3b;
  border-bottom: 1px solid #f0f0f0;
}

.reply-content {
  padding: 20px;
  font-size: 15px;
  color: #333;
  line-height: 1.6;
  white-space: pre-wrap;
}
</style>
