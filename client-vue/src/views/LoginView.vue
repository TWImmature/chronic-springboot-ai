<script setup lang="ts">
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { login, registerPersonalUser, sendEmailCode } from '@/api/index'

const router = useRouter()
const isLogin = ref(true)
const loading = ref(false)
const codeSending = ref(false)
const codeCountdown = ref(0)
const message = ref('')
const messageType = ref<'success' | 'error'>('success')

const loginForm = reactive({
  username: '',
  password: '',
})

const registerForm = reactive({
  personalUser: {
    username: '',
    password: '',
    phone: '',
    email: '',
  },
  patient: {
    patientName: '',
    patientGender: 1,
    idCard: '',
    birthDate: '',
    nation: '汉族',
    maritalStatus: 2,
    education: 6,
    occupation: '',
    address: '',
    phoneNumber: '',
    emergencyNumber: '',
    emergencyContent: '',
  },
  invitationCode: '',
  mailCode: '',
})

function showMessage(msg: string, type: 'success' | 'error') {
  message.value = msg
  messageType.value = type
  setTimeout(() => {
    message.value = ''
  }, 3000)
}

async function handleLogin() {
  const username = loginForm.username.trim()
  const password = loginForm.password

  if (!username || !password) {
    showMessage('请输入用户名和密码', 'error')
    return
  }

  loading.value = true
  try {
    const res: any = await login({ username, password })

    if (res?.code === 0) {
      showMessage(res.msg || '系统异常', 'error')
      return
    }

    if (res?.code !== 1) {
      showMessage(res.msg || '登录失败', 'error')
      return
    }

    if (!res.data?.token) {
      showMessage('登录失败：未获取到 token', 'error')
      return
    }

    localStorage.setItem('token', res.data.token)
    localStorage.setItem('user', JSON.stringify(res.data))
    showMessage('登录成功', 'success')
    setTimeout(() => {
      router.push('/home')
    }, 500)
  } catch (error: any) {
    const backendMsg = error?.response?.data?.msg
    showMessage(backendMsg || '登录失败，服务器无响应', 'error')
  } finally {
    loading.value = false
  }
}

async function handleSendCode() {
  const email = registerForm.personalUser.email
  if (!email) {
    showMessage('请先输入邮箱地址', 'error')
    return
  }
  codeSending.value = true
  try {
    const res: any = await sendEmailCode(email)
    if (res.code === 1) {
      showMessage('验证码已发送', 'success')
      codeCountdown.value = 60
      const timer = setInterval(() => {
        codeCountdown.value--
        if (codeCountdown.value <= 0) {
          clearInterval(timer)
        }
      }, 1000)
    } else {
      showMessage(res.msg || '发送失败', 'error')
    }
  } catch {
    showMessage('网络错误，请稍后重试', 'error')
  } finally {
    codeSending.value = false
  }
}

async function handleRegister() {
  const { personalUser, patient, invitationCode, mailCode } = registerForm
  if (!personalUser.username || !personalUser.password || !personalUser.phone || !personalUser.email) {
    showMessage('请填写完整的个人信息', 'error')
    return
  }
  if (!patient.patientName || !patient.idCard || !patient.phoneNumber) {
    showMessage('请填写完整的患者信息', 'error')
    return
  }
  if (!invitationCode) {
    showMessage('请输入邀请码', 'error')
    return
  }
  if (!mailCode) {
    showMessage('请输入邮箱验证码', 'error')
    return
  }
  loading.value = true
  try {
    const data = {
      personalUser: { ...personalUser },
      patient: { ...patient },
      invitationCode,
      mailCode,
    }
    const res: any = await registerPersonalUser(data)
    if (res.code === 1) {
      showMessage('注册成功，请登录', 'success')
      isLogin.value = true
      loginForm.username = personalUser.username
      loginForm.password = ''
    } else {
      showMessage(res.msg || '注册失败', 'error')
    }
  } catch {
    showMessage('网络错误，请稍后重试', 'error')
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="login-container">
    <div class="login-card">
      <div class="login-header">
        <h1>日日安</h1>
      </div>

      <div class="tabs">
        <button :class="{ active: isLogin }" @click="isLogin = true">登录</button>
        <button :class="{ active: !isLogin }" @click="isLogin = false">注册</button>
      </div>

      <div v-if="message" :class="['message', messageType]">{{ message }}</div>

      <form v-if="isLogin" class="form" @submit.prevent="handleLogin">
        <div class="form-group">
          <label>用户名</label>
          <input v-model="loginForm.username" type="text" placeholder="请输入用户名" />
        </div>
        <div class="form-group">
          <label>密码</label>
          <input v-model="loginForm.password" type="password" placeholder="请输入密码" />
        </div>
        <button class="btn-primary" :disabled="loading" type="submit">
          {{ loading ? '登录中...' : '登录' }}
        </button>
      </form>

      <form v-else class="form register-form" @submit.prevent="handleRegister">
        <div class="section-title">账号信息</div>
        <div class="form-row">
          <div class="form-group">
            <label>用户名</label>
            <input v-model="registerForm.personalUser.username" type="text" placeholder="请输入用户名" />
          </div>
          <div class="form-group">
            <label>密码</label>
            <input v-model="registerForm.personalUser.password" type="password" placeholder="请输入密码" />
          </div>
        </div>
        <div class="form-row">
          <div class="form-group">
            <label>手机号</label>
            <input v-model="registerForm.personalUser.phone" type="text" placeholder="请输入手机号" />
          </div>
          <div class="form-group">
            <label>邮箱</label>
            <div class="input-with-btn">
              <input v-model="registerForm.personalUser.email" type="email" placeholder="请输入邮箱" />
              <button
                type="button"
                class="btn-code"
                :disabled="codeSending || codeCountdown > 0"
                @click="handleSendCode"
              >
                {{ codeCountdown > 0 ? `${codeCountdown}s` : '获取验证码' }}
              </button>
            </div>
          </div>
        </div>

        <div class="section-title">患者信息</div>
        <div class="form-row">
          <div class="form-group">
            <label>姓名</label>
            <input v-model="registerForm.patient.patientName" type="text" placeholder="请输入姓名" />
          </div>
          <div class="form-group">
            <label>性别</label>
            <select v-model="registerForm.patient.patientGender">
              <option :value="1">男</option>
              <option :value="0">女</option>
            </select>
          </div>
        </div>
        <div class="form-row">
          <div class="form-group">
            <label>身份证号</label>
            <input v-model="registerForm.patient.idCard" type="text" placeholder="请输入身份证号" />
          </div>
          <div class="form-group">
            <label>出生日期</label>
            <input v-model="registerForm.patient.birthDate" type="date" />
          </div>
        </div>
        <div class="form-row">
          <div class="form-group">
            <label>民族</label>
            <input v-model="registerForm.patient.nation" type="text" placeholder="请输入民族" />
          </div>
          <div class="form-group">
            <label>婚姻状况</label>
            <select v-model="registerForm.patient.maritalStatus">
              <option :value="1">未婚</option>
              <option :value="2">已婚</option>
              <option :value="3">离异</option>
              <option :value="4">丧偶</option>
            </select>
          </div>
        </div>
        <div class="form-row">
          <div class="form-group">
            <label>学历</label>
            <select v-model="registerForm.patient.education">
              <option :value="1">小学</option>
              <option :value="2">初中</option>
              <option :value="3">高中</option>
              <option :value="4">大专</option>
              <option :value="5">本科</option>
              <option :value="6">硕士</option>
              <option :value="7">博士</option>
            </select>
          </div>
          <div class="form-group">
            <label>职业</label>
            <input v-model="registerForm.patient.occupation" type="text" placeholder="请输入职业" />
          </div>
        </div>
        <div class="form-group">
          <label>地址</label>
          <input v-model="registerForm.patient.address" type="text" placeholder="请输入地址" />
        </div>
        <div class="form-row">
          <div class="form-group">
            <label>联系电话</label>
            <input v-model="registerForm.patient.phoneNumber" type="text" placeholder="请输入联系电话" />
          </div>
          <div class="form-group">
            <label>紧急联系电话</label>
            <input v-model="registerForm.patient.emergencyNumber" type="text" placeholder="请输入紧急联系电话" />
          </div>
        </div>
        <div class="form-group">
          <label>紧急联系人</label>
          <input v-model="registerForm.patient.emergencyContent" type="text" placeholder="如：父亲：张三之父" />
        </div>

        <div class="section-title">验证信息</div>
        <div class="form-row">
          <div class="form-group">
            <label>邀请码</label>
            <input v-model="registerForm.invitationCode" type="text" placeholder="请输入邀请码" />
          </div>
          <div class="form-group">
            <label>邮箱验证码</label>
            <input v-model="registerForm.mailCode" type="text" placeholder="请输入邮箱验证码" />
          </div>
        </div>

        <button class="btn-primary" :disabled="loading" type="submit">
          {{ loading ? '注册中...' : '注册' }}
        </button>
      </form>
    </div>
  </div>
</template>

<style scoped>
.login-container {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: #f0f2f5;
  padding: 20px;
}

.login-card {
  background: #fff;
  border-radius: 8px;
  box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
  padding: 40px;
  width: 100%;
  max-width: 560px;
}

.login-header {
  text-align: center;
  margin-bottom: 32px;
}

.login-header h1 {
  font-size: 24px;
  font-weight: 600;
  color: #1a1a1a;
  margin-bottom: 8px;
}

.login-header p {
  font-size: 14px;
  color: #999;
}

.tabs {
  display: flex;
  border-bottom: 2px solid #f0f0f0;
  margin-bottom: 24px;
}

.tabs button {
  flex: 1;
  padding: 12px;
  border: none;
  background: none;
  font-size: 16px;
  color: #999;
  cursor: pointer;
  transition: all 0.3s;
  border-bottom: 2px solid transparent;
  margin-bottom: -2px;
}

.tabs button.active {
  color: #4096ff;
  border-bottom-color: #4096ff;
  font-weight: 500;
}

.message {
  padding: 10px 16px;
  border-radius: 6px;
  margin-bottom: 20px;
  font-size: 14px;
}

.message.success {
  background: #f6ffed;
  color: #52c41a;
  border: 1px solid #b7eb8f;
}

.message.error {
  background: #fff2f0;
  color: #ff4d4f;
  border: 1px solid #ffccc7;
}

.form {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.register-form {
  max-height: 60vh;
  overflow-y: auto;
  padding-right: 4px;
}

.section-title {
  font-size: 15px;
  font-weight: 600;
  color: #1a1a1a;
  padding-bottom: 8px;
  border-bottom: 1px solid #f0f0f0;
  margin-top: 4px;
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.form-group label {
  font-size: 14px;
  color: #333;
  font-weight: 500;
}

.form-group input,
.form-group select {
  height: 40px;
  padding: 0 12px;
  border: 1px solid #d9d9d9;
  border-radius: 6px;
  font-size: 14px;
  color: #333;
  background: #fff;
  transition: border-color 0.3s;
  outline: none;
  width: 100%;
}

.form-group input:focus,
.form-group select:focus {
  border-color: #4096ff;
  box-shadow: 0 0 0 2px rgba(64, 150, 255, 0.1);
}

.form-group input::placeholder {
  color: #bfbfbf;
}

.input-with-btn {
  display: flex;
  gap: 8px;
}

.input-with-btn input {
  flex: 1;
}

.btn-code {
  height: 40px;
  padding: 0 12px;
  border: 1px solid #4096ff;
  border-radius: 6px;
  background: #fff;
  color: #4096ff;
  font-size: 13px;
  cursor: pointer;
  white-space: nowrap;
  transition: all 0.3s;
}

.btn-code:hover:not(:disabled) {
  background: #4096ff;
  color: #fff;
}

.btn-code:disabled {
  color: #d9d9d9;
  border-color: #d9d9d9;
  cursor: not-allowed;
}

.btn-primary {
  height: 44px;
  border: none;
  border-radius: 6px;
  background: #4096ff;
  color: #fff;
  font-size: 16px;
  font-weight: 500;
  cursor: pointer;
  transition: background 0.3s;
  margin-top: 8px;
}

.btn-primary:hover:not(:disabled) {
  background: #1677ff;
}

.btn-primary:disabled {
  background: #a0cfff;
  cursor: not-allowed;
}
</style>
