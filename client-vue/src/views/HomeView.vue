<script setup lang="ts">
import { computed, nextTick, onMounted, reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import {
  addPatientHabit,
  addPatientRelative,
  addPatientRelativeHistory,
  addPatientAttachment,
  addPatientMedical,
  addPatientHistory,
  addDailyBody,
  addDailyDiet,
  addDailyExercise,
  addDailyMood,
  addDailyRecord,
  addDailySleep,
  deletePatientAttachment,
  deletePatientMedical,
  deletePatientRelativeHistory,
  deletePatientHistory,
  deleteDailyBody,
  deleteDailyDiet,
  deleteDailyExercise,
  deleteDailyMood,
  deleteDailySleep,
  dialogFilter,
  dialogSend,
  getHabitTypes,
  getPatientHistoryById,
  getPatientById,
  getPersonalUser,
  getTodayDailyRecord,
  listPatientHabit,
  listPatientRelative,
  listPatientRelativeHistory,
  listPatientAttachment,
  listPatientHistory,
  listPatientMedical,
  listDailyBody,
  listDailyBodyHistory,
  listDailyDiet,
  listDailyDietHistory,
  listDailyExercise,
  listDailyExerciseHistory,
  listDailySleepHistory,
  listDailyMoodHistory,
  listDailyMood,
  listDailySleep,
  updatePatientHabit,
  updatePatientMedical,
  updatePatientRelative,
  updatePatientRelativeHistory,
  updatePatientHistory,
  updateDailyBody,
  updateDailyDiet,
  updateDailyExercise,
  updateDailyMood,
  updateDailyRecord,
  updateDailySleep,
  updatePatient,
} from '@/api'

type MenuKey =
  | 'personal-center'
  | 'today-record'
  | 'history-disease'
  | 'check-record'
  | 'diet-record'
  | 'sport-record'
  | 'sleep-record'
  | 'mood-record'
  | 'body-record'
  | 'personal-habit'
  | 'family-manage'
  | 'attachment'
  | 'ai-consult'

const menuItems: Array<{ key: MenuKey; label: string }> = [
  { key: 'personal-center', label: '个人中心' },
  { key: 'today-record', label: '今日记录' },
  { key: 'history-disease', label: '既往病' },
  { key: 'check-record', label: '检查记录' },
  { key: 'personal-habit', label: '个人习惯' },
  { key: 'family-manage', label: '亲属管理' },
  { key: 'attachment', label: '个人附件' },
  { key: 'ai-consult', label: 'AI咨询' },
]

const dailyHistoryMenuItems: Array<{ key: MenuKey; label: string }> = [
  { key: 'diet-record', label: '饮食记录' },
  { key: 'sport-record', label: '运动记录' },
  { key: 'sleep-record', label: '睡眠记录' },
  { key: 'mood-record', label: '心情记录' },
  { key: 'body-record', label: '身体记录' },
]

const dailyHistoryMenuKeys = new Set<MenuKey>(dailyHistoryMenuItems.map((item) => item.key))
const menuItemsBeforeDaily = menuItems.filter((item) => item.key === 'personal-center' || item.key === 'today-record')
const menuItemsAfterDaily = menuItems.filter((item) => item.key !== 'personal-center' && item.key !== 'today-record')

const activeMenu = ref<MenuKey>('personal-center')
const dailyMenuExpanded = ref(true)
const router = useRouter()
const loading = ref(false)
const saving = ref(false)
const todayLoading = ref(false)
const todaySaving = ref(false)

const accountInfo = ref<{
  id: number
  username: string
  phone: string
  email: string
  patientId: number
  level: number
  balance: number
  createTime: string
} | null>(null)

const patientForm = reactive({
  id: 0,
  patientName: '',
  patientGender: 0,
  idCard: '',
  birthDate: '',
  nation: '',
  maritalStatus: 0,
  education: 0,
  occupation: '',
  address: '',
  phoneNumber: '',
  emergencyNumber: '',
  emergencyContent: '',
})

const todayRecord = ref<any | null>(null)
const todayRecordForm = reactive({
  recordDate: getTodayDateString(),
  remark: '',
})

const bodyForm = reactive({
  id: 0,
  height: '',
  weight: '',
  waist: '',
  temperature: '',
})
const bodyList = ref<any[]>([])

const dietForm = reactive({
  content: '',
  mealTime: '',
})
const dietList = ref<any[]>([])

const exerciseForm = reactive({
  exerciseType: '',
  durationMinutes: '',
  intensity: '2',
  description: '',
  exerciseTime: '',
})
const exerciseList = ref<any[]>([])

const sleepForm = reactive({
  sleepStart: '',
  sleepEnd: '',
  quality: '0',
  durationHours: '',
  awakeCount: '0',
  otherContent: '',
})
const sleepList = ref<any[]>([])

const moodForm = reactive({
  score: '0',
  description: '',
  descriptionTime: '',
})
const moodList = ref<any[]>([])

const historyLoading = ref(false)
const historySaving = ref(false)
const historyList = ref<any[]>([])
const historyDetail = ref<any | null>(null)
const historyForm = reactive({
  id: 0,
  diseaseName: '',
  diseaseType: '0',
  isHereditary: '0',
  diagnosisDate: '',
  onsetAge: '',
  treatmentStatus: '1',
  isMedicating: '0',
  medicationDetail: '',
  diagnosisHospital: '',
  diagnosisDoctor: '',
  medicalRecordNo: '',
  severity: '1',
  remark: '',
})

const dietHistoryLoading = ref(false)
const dietHistoryRows = ref<any[]>([])
const dietHistoryTotal = ref(0)
const dietHistoryQuery = reactive({
  page: 1,
  pageSize: 10,
})

const bodyHistoryLoading = ref(false)
const bodyHistoryRows = ref<any[]>([])
const bodyHistoryTotal = ref(0)
const bodyHistoryQuery = reactive({
  page: 1,
  pageSize: 10,
})

const exerciseHistoryLoading = ref(false)
const exerciseHistoryRows = ref<any[]>([])
const exerciseHistoryTotal = ref(0)
const exerciseHistoryQuery = reactive({
  page: 1,
  pageSize: 10,
})

const sleepHistoryLoading = ref(false)
const sleepHistoryRows = ref<any[]>([])
const sleepHistoryTotal = ref(0)
const sleepHistoryQuery = reactive({
  page: 1,
  pageSize: 10,
})

const moodHistoryLoading = ref(false)
const moodHistoryRows = ref<any[]>([])
const moodHistoryTotal = ref(0)
const moodHistoryQuery = reactive({
  page: 1,
  pageSize: 10,
})

const medicalLoading = ref(false)
const medicalSaving = ref(false)
const medicalList = ref<any[]>([])
const medicalForm = reactive({
  id: 0,
  heartRate: '',
  respiratoryRate: '',
  bloodPressureSys: '',
  bloodPressureDia: '',
  lungCapacity: '',
  bodyFatPercentage: '',
  measureDate: getTodayDateString(),
  measureTime: '',
  measurePosition: '',
  deviceType: '',
  remark: '',
})

const attachmentLoading = ref(false)
const attachmentSaving = ref(false)
const attachmentList = ref<any[]>([])
const attachmentForm = reactive({
  content: '',
  attachmentDate: getTodayDateString(),
})
const attachmentFile = ref<File | null>(null)

const habitLoading = ref(false)
const habitSaving = ref(false)
const habitList = ref<any[]>([])
const habitTypes = ref<any[]>([])
const habitForm = reactive({
  id: 0,
  habitTypeId: '',
  status: '1',
  startAge: '',
  durationYears: '',
  frequency: '1',
  quantityDesc: '',
  quitYears: '',
  remark: '',
})

const relativeLoading = ref(false)
const relativeSaving = ref(false)
const relativeList = ref<any[]>([])
const activeRelativeId = ref<number | null>(null)
const relativeForm = reactive({
  id: 0,
  relationship: '1',
  patientName: '',
  birthDate: '',
})

const relativeHistorySaving = ref(false)
const relativeHistoryList = ref<any[]>([])
const relativeHistoryForm = reactive({
  id: 0,
  diseaseName: '',
  diseaseType: '0',
  isHereditary: '0',
  onsetAge: '',
  treatmentStatus: '1',
  severity: '1',
  acquisitionMethod: '1',
  remark: '',
})

const genderOptions = [
  { value: 0, label: '未知' },
  { value: 1, label: '男' },
  { value: 2, label: '女' },
]

const maritalOptions = [
  { value: 0, label: '未知' },
  { value: 1, label: '未婚' },
  { value: 2, label: '已婚' },
  { value: 3, label: '离异' },
]

const educationOptions = [
  { value: 0, label: '未知' },
  { value: 1, label: '无' },
  { value: 2, label: '小学' },
  { value: 3, label: '初中' },
  { value: 4, label: '高中' },
  { value: 5, label: '专科' },
  { value: 6, label: '本科' },
  { value: 7, label: '硕士' },
  { value: 8, label: '博士' },
]

const diseaseTypeOptions = [
  { value: 0, label: '其他' },
  { value: 1, label: '心脑血管疾病' },
  { value: 2, label: '糖尿病' },
  { value: 3, label: '癌症' },
  { value: 4, label: '慢性呼吸系统疾病' },
]

const hereditaryOptions = [
  { value: 0, label: '未知' },
  { value: 1, label: '是' },
  { value: 2, label: '否' },
]

const treatmentStatusOptions = [
  { value: 1, label: '已治愈' },
  { value: 2, label: '治疗中' },
  { value: 3, label: '未治疗' },
  { value: 4, label: '病情稳定' },
  { value: 5, label: '缓解' },
  { value: 6, label: '复发' },
]

const medicatingOptions = [
  { value: 0, label: '否' },
  { value: 1, label: '是' },
]

const severityOptions = [
  { value: 1, label: '轻度' },
  { value: 2, label: '中度' },
  { value: 3, label: '重度' },
]

const habitStatusOptions = [
  { value: 1, label: '持续' },
  { value: 2, label: '改善' },
  { value: 3, label: '偶尔' },
  { value: 4, label: '戒断' },
]

const habitFrequencyOptions = [
  { value: 1, label: '几乎每天' },
  { value: 2, label: '一周4天以上' },
  { value: 3, label: '一周2天以上' },
  { value: 4, label: '一周约一天' },
  { value: 5, label: '很少发生' },
]

const relationshipOptions = [
  { value: 0, label: '其他' },
  { value: 1, label: '父亲' },
  { value: 2, label: '母亲' },
  { value: 3, label: '兄弟' },
  { value: 4, label: '姐妹' },
  { value: 5, label: '儿子' },
  { value: 6, label: '女儿' },
  { value: 7, label: '祖父' },
  { value: 8, label: '祖母' },
  { value: 9, label: '外祖父' },
  { value: 10, label: '外祖母' },
  { value: 11, label: '叔伯' },
  { value: 12, label: '姑姨' },
]

const relativeTreatmentStatusOptions = [
  { value: 1, label: '已治愈' },
  { value: 2, label: '治疗中' },
  { value: 3, label: '未治疗' },
  { value: 4, label: '病情稳定' },
  { value: 5, label: '缓解' },
  { value: 6, label: '复发' },
  { value: 7, label: '带病逝世' },
]

const acquisitionMethodOptions = [
  { value: 0, label: '未知' },
  { value: 1, label: '口述' },
  { value: 2, label: '诊断报告' },
]

function getTodayDateString() {
  const now = new Date()
  const y = now.getFullYear()
  const m = String(now.getMonth() + 1).padStart(2, '0')
  const d = String(now.getDate()).padStart(2, '0')
  return `${y}-${m}-${d}`
}

function getNowHHmm() {
  const now = new Date()
  const h = String(now.getHours()).padStart(2, '0')
  const m = String(now.getMinutes()).padStart(2, '0')
  return `${h}:${m}`
}

function toInputDateTime(value?: string) {
  if (!value) return ''
  return value.length >= 16 ? value.slice(0, 16) : value
}

function withSeconds(time?: string) {
  if (!time) return undefined
  const value = time.trim()
  if (!value) return undefined
  const seg = value.split(':')
  if (seg.length === 2) return `${value}:00`
  return value
}

function withDateTimeSeconds(dt?: string) {
  if (!dt) return undefined
  const value = dt.trim()
  if (!value) return undefined
  if (value.length === 16) return `${value}:00`
  return value
}

function toNumber(value: string | number | null | undefined) {
  if (value === null || value === undefined) return undefined
  const v = String(value).trim()
  if (!v) return undefined
  const n = Number(v)
  return Number.isNaN(n) ? undefined : n
}

function resolveResponse(res: any) {
  if (!res) {
    window.alert('系统异常')
    return { ok: false, data: null }
  }
  if (res.code === 0) {
    window.alert((res.msg && res.msg.length > 20) ? '服务器异常' : (res.msg || '系统异常'))
    return { ok: false, data: null }
  }
  if (res.code !== 1) {
    window.alert(res.msg || '请求失败')
    return { ok: false, data: null }
  }
  return { ok: true, data: res.data }
}

function getRequestErrorMessage(error: any, fallback: string) {
  const msg = error?.response?.data?.msg
  if (msg) return msg
  const status = error?.response?.status
  if (status) return `${fallback}（HTTP ${status}）`
  return fallback
}

async function ensureAccountLoaded() {
  if (accountInfo.value?.patientId) return true
  try {
    const accountRet = resolveResponse(await getPersonalUser())
    if (!accountRet.ok || !accountRet.data) return false
    accountInfo.value = accountRet.data
    return true
  } catch {
    window.alert('网络错误，请稍后重试')
    return false
  }
}

function handleLogout() {
  localStorage.removeItem('token')
  localStorage.removeItem('user')
  router.push('/login')
}

async function loadPersonalCenter() {
  loading.value = true
  try {
    const accountRet = resolveResponse(await getPersonalUser())
    if (!accountRet.ok || !accountRet.data) return
    accountInfo.value = accountRet.data

    const patientRet = resolveResponse(await getPatientById(accountRet.data.patientId))
    if (!patientRet.ok || !patientRet.data) return

    const patientData = patientRet.data
    patientForm.id = patientData.id
    patientForm.patientName = patientData.patientName || ''
    patientForm.patientGender = patientData.patientGender ?? 0
    patientForm.idCard = patientData.idCard || ''
    patientForm.birthDate = patientData.birthDate || ''
    patientForm.nation = patientData.nation || ''
    patientForm.maritalStatus = patientData.maritalStatus ?? 0
    patientForm.education = patientData.education ?? 0
    patientForm.occupation = patientData.occupation || ''
    patientForm.address = patientData.address || ''
    patientForm.phoneNumber = patientData.phoneNumber || ''
    patientForm.emergencyNumber = patientData.emergencyNumber || ''
    patientForm.emergencyContent = patientData.emergencyContent || ''
  } catch {
    window.alert('网络错误，请稍后重试')
  } finally {
    loading.value = false
  }
}

async function handleSavePersonalCenter() {
  if (!patientForm.id) {
    window.alert('患者信息无效，无法保存')
    return
  }
  saving.value = true
  try {
    const ret = resolveResponse(
      await updatePatient({
        id: patientForm.id,
        patientName: patientForm.patientName,
        patientGender: patientForm.patientGender,
        idCard: patientForm.idCard,
        birthDate: patientForm.birthDate,
        nation: patientForm.nation,
        maritalStatus: patientForm.maritalStatus,
        education: patientForm.education,
        occupation: patientForm.occupation,
        address: patientForm.address,
        phoneNumber: patientForm.phoneNumber,
        emergencyNumber: patientForm.emergencyNumber,
        emergencyContent: patientForm.emergencyContent,
      }),
    )
    if (ret.ok) {
      window.alert('保存成功')
    }
  } catch {
    window.alert('网络错误，请稍后重试')
  } finally {
    saving.value = false
  }
}

function resetTodayChildren() {
  bodyList.value = []
  dietList.value = []
  exerciseList.value = []
  sleepList.value = []
  moodList.value = []
  bodyForm.id = 0
  bodyForm.height = ''
  bodyForm.weight = ''
  bodyForm.waist = ''
  bodyForm.temperature = ''
}

async function loadTodayChildren(healthRecordId: number) {
  const bodyRet = resolveResponse(await listDailyBody(healthRecordId))
  if (bodyRet.ok) {
    bodyList.value = Array.isArray(bodyRet.data) ? bodyRet.data : []
    const body = bodyList.value[0]
    if (body) {
      bodyForm.id = body.id
      bodyForm.height = body.height != null ? String(body.height) : ''
      bodyForm.weight = body.weight != null ? String(body.weight) : ''
      bodyForm.waist = body.waist != null ? String(body.waist) : ''
      bodyForm.temperature = body.temperature != null ? String(body.temperature) : ''
    }
  }

  const dietRet = resolveResponse(await listDailyDiet(healthRecordId))
  if (dietRet.ok) dietList.value = Array.isArray(dietRet.data) ? dietRet.data : []

  const exerciseRet = resolveResponse(await listDailyExercise(healthRecordId))
  if (exerciseRet.ok) exerciseList.value = Array.isArray(exerciseRet.data) ? exerciseRet.data : []

  const sleepRet = resolveResponse(await listDailySleep(healthRecordId))
  if (sleepRet.ok) sleepList.value = Array.isArray(sleepRet.data) ? sleepRet.data : []

  const moodRet = resolveResponse(await listDailyMood(healthRecordId))
  if (moodRet.ok) moodList.value = Array.isArray(moodRet.data) ? moodRet.data : []
}

async function loadTodayRecordModule() {
  todayLoading.value = true
  try {
    const ready = await ensureAccountLoaded()
    if (!ready) return
    const ret = resolveResponse(await getTodayDailyRecord())
    if (!ret.ok) return

    if (!ret.data) {
      todayRecord.value = null
      todayRecordForm.recordDate = getTodayDateString()
      todayRecordForm.remark = ''
      resetTodayChildren()
      return
    }

    todayRecord.value = ret.data
    todayRecordForm.recordDate = ret.data.recordDate || getTodayDateString()
    todayRecordForm.remark = ret.data.remark || ''
    resetTodayChildren()
    await loadTodayChildren(ret.data.id)
  } catch {
    window.alert('网络错误，请稍后重试')
  } finally {
    todayLoading.value = false
  }
}

async function handleCreateTodayRecord() {
  if (!accountInfo.value?.patientId) {
    window.alert('未获取到患者信息')
    return
  }
  todaySaving.value = true
  try {
    const ret = resolveResponse(
      await addDailyRecord({
        patientId: accountInfo.value.patientId,
        recordDate: todayRecordForm.recordDate || getTodayDateString(),
        remark: todayRecordForm.remark || undefined,
      }),
    )
    if (ret.ok) {
      window.alert('今日总表已创建')
      await loadTodayRecordModule()
    }
  } catch {
    window.alert('网络错误，请稍后重试')
  } finally {
    todaySaving.value = false
  }
}

async function handleUpdateTodayRecord() {
  if (!todayRecord.value?.id) {
    window.alert('请先创建今日总表')
    return
  }
  todaySaving.value = true
  try {
    const ret = resolveResponse(
      await updateDailyRecord({
        id: todayRecord.value.id,
        recordDate: todayRecordForm.recordDate || getTodayDateString(),
        remark: todayRecordForm.remark || undefined,
      }),
    )
    if (ret.ok) {
      window.alert('今日总表已更新')
      await loadTodayRecordModule()
    }
  } catch {
    window.alert('网络错误，请稍后重试')
  } finally {
    todaySaving.value = false
  }
}

async function handleSaveBody() {
  if (!todayRecord.value?.id) return window.alert('请先创建今日总表')
  try {
    const payload = {
      height: toNumber(bodyForm.height),
      weight: toNumber(bodyForm.weight),
      waist: toNumber(bodyForm.waist),
      temperature: toNumber(bodyForm.temperature),
    }
    if (
      payload.height === undefined &&
      payload.weight === undefined &&
      payload.waist === undefined &&
      payload.temperature === undefined
    ) {
      return window.alert('请至少填写一项身体测量数据')
    }
    const ret = bodyForm.id
      ? resolveResponse(await updateDailyBody({ id: bodyForm.id, ...payload }))
      : resolveResponse(await addDailyBody({ healthRecordId: todayRecord.value.id, ...payload }))

    if (ret.ok) {
      window.alert(bodyForm.id ? '身体测量已更新' : '身体测量已添加')
      await loadTodayChildren(todayRecord.value.id)
    }
  } catch (error: any) {
    window.alert(getRequestErrorMessage(error, '身体测量提交失败'))
  }
}

async function handleDeleteBody(id: number) {
  if (!window.confirm('确认删除该身体测量记录吗？')) return
  try {
    const ret = resolveResponse(await deleteDailyBody(id))
    if (ret.ok && todayRecord.value?.id) await loadTodayChildren(todayRecord.value.id)
  } catch {
    window.alert('网络错误，请稍后重试')
  }
}

async function handleAddDiet() {
  if (!todayRecord.value?.id) return window.alert('请先创建今日总表')
  if (!dietForm.content.trim()) return window.alert('请输入饮食描述')
  try {
    const ret = resolveResponse(
      await addDailyDiet({
        healthRecordId: todayRecord.value.id,
        content: dietForm.content.trim(),
        mealTime: withSeconds(dietForm.mealTime),
      }),
    )
    if (ret.ok) {
      dietForm.content = ''
      dietForm.mealTime = ''
      await loadTodayChildren(todayRecord.value.id)
    }
  } catch {
    window.alert('网络错误，请稍后重试')
  }
}

async function handleEditDiet(item: any) {
  const content = window.prompt('饮食描述', item.content || '')
  if (content === null) return
  const mealTime = window.prompt('饮食时间（HH:mm）', (item.mealTime || '').slice(0, 5))
  if (mealTime === null) return
  try {
    const ret = resolveResponse(
      await updateDailyDiet({
        id: item.id,
        content: content.trim(),
        mealTime: withSeconds(mealTime),
      }),
    )
    if (ret.ok && todayRecord.value?.id) await loadTodayChildren(todayRecord.value.id)
  } catch {
    window.alert('网络错误，请稍后重试')
  }
}

async function handleDeleteDiet(id: number) {
  if (!window.confirm('确认删除该饮食记录吗？')) return
  try {
    const ret = resolveResponse(await deleteDailyDiet(id))
    if (ret.ok && todayRecord.value?.id) await loadTodayChildren(todayRecord.value.id)
  } catch {
    window.alert('网络错误，请稍后重试')
  }
}

async function handleAddExercise() {
  if (!todayRecord.value?.id) return window.alert('请先创建今日总表')
  const exerciseType = String(exerciseForm.exerciseType ?? '').trim()
  const durationText = String(exerciseForm.durationMinutes ?? '').trim()
  const intensityNum = Number(exerciseForm.intensity)
  const durationNum = Number(durationText)

  if (!exerciseType) return window.alert('请输入运动类型')
  if (!durationText) return window.alert('请输入运动时长')
  if (Number.isNaN(durationNum) || durationNum <= 0) return window.alert('运动时长必须大于 0')
  if (Number.isNaN(intensityNum) || intensityNum < 1 || intensityNum > 5) {
    return window.alert('运动强度需在 1~5 之间')
  }
  try {
    const ret = resolveResponse(
      await addDailyExercise({
        healthRecordId: todayRecord.value.id,
        exerciseType,
        durationMinutes: durationNum,
        intensity: intensityNum,
        description: exerciseForm.description.trim() || undefined,
        exerciseTime: withSeconds(exerciseForm.exerciseTime || getNowHHmm()),
      }),
    )
    if (ret.ok) {
      exerciseForm.exerciseType = ''
      exerciseForm.durationMinutes = ''
      exerciseForm.intensity = '2'
      exerciseForm.description = ''
      exerciseForm.exerciseTime = ''
      await loadTodayChildren(todayRecord.value.id)
    }
  } catch (error: any) {
    window.alert(getRequestErrorMessage(error, '运动记录提交失败'))
  }
}

async function handleEditExercise(item: any) {
  const exerciseType = window.prompt('运动类型', item.exerciseType || '')
  if (exerciseType === null) return
  const durationMinutes = window.prompt('时长（分钟）', String(item.durationMinutes || ''))
  if (durationMinutes === null) return
  const intensity = window.prompt('强度（1-5）', String(item.intensity || 2))
  if (intensity === null) return
  const description = window.prompt('描述', item.description || '')
  if (description === null) return
  const exerciseTime = window.prompt('运动时间（HH:mm）', (item.exerciseTime || '').slice(0, 5))
  if (exerciseTime === null) return
  try {
    const ret = resolveResponse(
      await updateDailyExercise({
        id: item.id,
        exerciseType: exerciseType.trim(),
        durationMinutes: Number(durationMinutes),
        intensity: Number(intensity),
        description: description.trim() || undefined,
        exerciseTime: withSeconds(exerciseTime),
      }),
    )
    if (ret.ok && todayRecord.value?.id) await loadTodayChildren(todayRecord.value.id)
  } catch {
    window.alert('网络错误，请稍后重试')
  }
}

async function handleDeleteExercise(id: number) {
  if (!window.confirm('确认删除该运动记录吗？')) return
  try {
    const ret = resolveResponse(await deleteDailyExercise(id))
    if (ret.ok && todayRecord.value?.id) await loadTodayChildren(todayRecord.value.id)
  } catch {
    window.alert('网络错误，请稍后重试')
  }
}

async function handleAddSleep() {
  if (!todayRecord.value?.id) return window.alert('请先创建今日总表')
  if (!sleepForm.sleepStart || !sleepForm.sleepEnd) return window.alert('请填写入睡和醒来时间')
  try {
    const ret = resolveResponse(
      await addDailySleep({
        healthRecordId: todayRecord.value.id,
        sleepStart: withDateTimeSeconds(sleepForm.sleepStart) || sleepForm.sleepStart,
        sleepEnd: withDateTimeSeconds(sleepForm.sleepEnd) || sleepForm.sleepEnd,
        quality: Number(sleepForm.quality),
        durationHours: toNumber(sleepForm.durationHours),
        awakeCount: Number(sleepForm.awakeCount || 0),
        otherContent: sleepForm.otherContent.trim() || undefined,
      }),
    )
    if (ret.ok) {
      sleepForm.sleepStart = ''
      sleepForm.sleepEnd = ''
      sleepForm.quality = '0'
      sleepForm.durationHours = ''
      sleepForm.awakeCount = '0'
      sleepForm.otherContent = ''
      await loadTodayChildren(todayRecord.value.id)
    }
  } catch {
    window.alert('网络错误，请稍后重试')
  }
}

async function handleEditSleep(item: any) {
  const sleepStart = window.prompt('入睡时间（YYYY-MM-DDTHH:mm）', toInputDateTime(item.sleepStart))
  if (sleepStart === null) return
  const sleepEnd = window.prompt('醒来时间（YYYY-MM-DDTHH:mm）', toInputDateTime(item.sleepEnd))
  if (sleepEnd === null) return
  const quality = window.prompt('质量（-3~3）', String(item.quality ?? 0))
  if (quality === null) return
  const durationHours = window.prompt('实际睡眠时长（小时，可空）', String(item.durationHours ?? ''))
  if (durationHours === null) return
  const awakeCount = window.prompt('夜醒次数', String(item.awakeCount ?? 0))
  if (awakeCount === null) return
  const otherContent = window.prompt('其他说明', item.otherContent || item.otherCount || '')
  if (otherContent === null) return
  try {
    const ret = resolveResponse(
      await updateDailySleep({
        id: item.id,
        sleepStart: withDateTimeSeconds(sleepStart) || '',
        sleepEnd: withDateTimeSeconds(sleepEnd) || '',
        quality: Number(quality),
        durationHours: toNumber(durationHours),
        awakeCount: Number(awakeCount),
        otherContent: otherContent.trim() || undefined,
      }),
    )
    if (ret.ok && todayRecord.value?.id) await loadTodayChildren(todayRecord.value.id)
  } catch {
    window.alert('网络错误，请稍后重试')
  }
}

async function handleDeleteSleep(id: number) {
  if (!window.confirm('确认删除该睡眠记录吗？')) return
  try {
    const ret = resolveResponse(await deleteDailySleep(id))
    if (ret.ok && todayRecord.value?.id) await loadTodayChildren(todayRecord.value.id)
  } catch {
    window.alert('网络错误，请稍后重试')
  }
}

async function handleAddMood() {
  if (!todayRecord.value?.id) return window.alert('请先创建今日总表')
  try {
    const ret = resolveResponse(
      await addDailyMood({
        healthRecordId: todayRecord.value.id,
        score: Number(moodForm.score),
        description: moodForm.description.trim() || undefined,
        descriptionTime: withSeconds(moodForm.descriptionTime),
      }),
    )
    if (ret.ok) {
      moodForm.score = '0'
      moodForm.description = ''
      moodForm.descriptionTime = ''
      await loadTodayChildren(todayRecord.value.id)
    }
  } catch {
    window.alert('网络错误，请稍后重试')
  }
}

async function handleEditMood(item: any) {
  const score = window.prompt('评分（-3~3）', String(item.score ?? 0))
  if (score === null) return
  const description = window.prompt('描述', item.description || '')
  if (description === null) return
  const descriptionTime = window.prompt('时间（HH:mm）', (item.descriptionTime || '').slice(0, 5))
  if (descriptionTime === null) return
  try {
    const ret = resolveResponse(
      await updateDailyMood({
        id: item.id,
        score: Number(score),
        description: description.trim() || undefined,
        descriptionTime: withSeconds(descriptionTime),
      }),
    )
    if (ret.ok && todayRecord.value?.id) await loadTodayChildren(todayRecord.value.id)
  } catch {
    window.alert('网络错误，请稍后重试')
  }
}

async function handleDeleteMood(id: number) {
  if (!window.confirm('确认删除该心情记录吗？')) return
  try {
    const ret = resolveResponse(await deleteDailyMood(id))
    if (ret.ok && todayRecord.value?.id) await loadTodayChildren(todayRecord.value.id)
  } catch {
    window.alert('网络错误，请稍后重试')
  }
}

function resetHistoryForm() {
  historyForm.id = 0
  historyForm.diseaseName = ''
  historyForm.diseaseType = '0'
  historyForm.isHereditary = '0'
  historyForm.diagnosisDate = ''
  historyForm.onsetAge = ''
  historyForm.treatmentStatus = '1'
  historyForm.isMedicating = '0'
  historyForm.medicationDetail = ''
  historyForm.diagnosisHospital = ''
  historyForm.diagnosisDoctor = ''
  historyForm.medicalRecordNo = ''
  historyForm.severity = '1'
  historyForm.remark = ''
}

function fillHistoryForm(item: any) {
  historyForm.id = item.id || 0
  historyForm.diseaseName = item.diseaseName || ''
  historyForm.diseaseType = String(item.diseaseType ?? 0)
  historyForm.isHereditary = String(item.isHereditary ?? 0)
  historyForm.diagnosisDate = item.diagnosisDate || ''
  historyForm.onsetAge = item.onsetAge != null ? String(item.onsetAge) : ''
  historyForm.treatmentStatus = String(item.treatmentStatus ?? 1)
  historyForm.isMedicating = String(item.isMedicating ?? 0)
  historyForm.medicationDetail = item.medicationDetail || ''
  historyForm.diagnosisHospital = item.diagnosisHospital || ''
  historyForm.diagnosisDoctor = item.diagnosisDoctor || ''
  historyForm.medicalRecordNo = item.medicalRecordNo || ''
  historyForm.severity = String(item.severity ?? 1)
  historyForm.remark = item.remark && item.remark !== 'null' ? item.remark : ''
}

function getOptionLabel(options: Array<{ value: number; label: string }>, value: number) {
  const item = options.find((x) => x.value === value)
  return item ? item.label : '未知'
}

async function loadHistoryDisease() {
  historyLoading.value = true
  try {
    const ready = await ensureAccountLoaded()
    if (!ready || !accountInfo.value?.patientId) return
    const ret = resolveResponse(await listPatientHistory(accountInfo.value.patientId))
    if (!ret.ok) return
    historyList.value = Array.isArray(ret.data) ? ret.data : []
    historyDetail.value = null
    resetHistoryForm()
  } catch (error: any) {
    window.alert(getRequestErrorMessage(error, '既往病列表加载失败'))
  } finally {
    historyLoading.value = false
  }
}

async function handleViewHistoryDetail(id: number) {
  try {
    const ret = resolveResponse(await getPatientHistoryById(id))
    if (!ret.ok || !ret.data) return
    historyDetail.value = ret.data
    fillHistoryForm(ret.data)
  } catch (error: any) {
    window.alert(getRequestErrorMessage(error, '既往病详情加载失败'))
  }
}

async function handleSaveHistoryDisease() {
  const diseaseName = historyForm.diseaseName.trim()
  const onsetAgeNumber = toNumber(historyForm.onsetAge)
  if (!accountInfo.value?.patientId) return window.alert('未获取到患者信息')
  if (!diseaseName) return window.alert('请输入疾病名称')
  if (onsetAgeNumber === undefined) return window.alert('请输入发病年龄')

  historySaving.value = true
  try {
    const payload = {
      diseaseName,
      diseaseType: Number(historyForm.diseaseType),
      isHereditary: Number(historyForm.isHereditary),
      diagnosisDate: historyForm.diagnosisDate || undefined,
      onsetAge: onsetAgeNumber,
      treatmentStatus: Number(historyForm.treatmentStatus),
      isMedicating: Number(historyForm.isMedicating),
      medicationDetail: historyForm.medicationDetail.trim() || undefined,
      diagnosisHospital: historyForm.diagnosisHospital.trim() || undefined,
      diagnosisDoctor: historyForm.diagnosisDoctor.trim() || undefined,
      medicalRecordNo: historyForm.medicalRecordNo.trim() || undefined,
      severity: Number(historyForm.severity),
      remark: historyForm.remark.trim() || undefined,
    }

    const ret = historyForm.id
      ? resolveResponse(await updatePatientHistory({ id: historyForm.id, ...payload }))
      : resolveResponse(
          await addPatientHistory({
            patientId: accountInfo.value.patientId,
            ...payload,
          }),
        )

    if (!ret.ok) return
    window.alert(historyForm.id ? '既往病已更新' : '既往病已添加')
    await loadHistoryDisease()
  } catch (error: any) {
    window.alert(getRequestErrorMessage(error, '既往病保存失败'))
  } finally {
    historySaving.value = false
  }
}

async function handleDeleteHistoryDisease(id: number) {
  if (!window.confirm('确认删除该既往病记录吗？')) return
  try {
    const ret = resolveResponse(await deletePatientHistory(id))
    if (!ret.ok) return
    window.alert('删除成功')
    if (historyDetail.value?.id === id) historyDetail.value = null
    await loadHistoryDisease()
  } catch (error: any) {
    window.alert(getRequestErrorMessage(error, '既往病删除失败'))
  }
}

async function loadDietHistory() {
  dietHistoryLoading.value = true
  try {
    const ret = resolveResponse(await listDailyDietHistory({ page: dietHistoryQuery.page, pageSize: dietHistoryQuery.pageSize }))
    if (!ret.ok) return
    dietHistoryTotal.value = Number(ret.data?.total || 0)
    dietHistoryRows.value = Array.isArray(ret.data?.rows) ? ret.data.rows : []
  } catch (error: any) {
    window.alert(getRequestErrorMessage(error, '饮食记录加载失败'))
  } finally {
    dietHistoryLoading.value = false
  }
}

async function loadBodyHistory() {
  bodyHistoryLoading.value = true
  try {
    const ret = resolveResponse(await listDailyBodyHistory({ page: bodyHistoryQuery.page, pageSize: bodyHistoryQuery.pageSize }))
    if (!ret.ok) return
    bodyHistoryTotal.value = Number(ret.data?.total || 0)
    bodyHistoryRows.value = Array.isArray(ret.data?.rows) ? ret.data.rows : []
  } catch (error: any) {
    window.alert(getRequestErrorMessage(error, '身体记录加载失败'))
  } finally {
    bodyHistoryLoading.value = false
  }
}

async function loadExerciseHistory() {
  exerciseHistoryLoading.value = true
  try {
    const ret = resolveResponse(await listDailyExerciseHistory({ page: exerciseHistoryQuery.page, pageSize: exerciseHistoryQuery.pageSize }))
    if (!ret.ok) return
    exerciseHistoryTotal.value = Number(ret.data?.total || 0)
    exerciseHistoryRows.value = Array.isArray(ret.data?.rows) ? ret.data.rows : []
  } catch (error: any) {
    window.alert(getRequestErrorMessage(error, '运动历史加载失败'))
  } finally {
    exerciseHistoryLoading.value = false
  }
}

async function loadSleepHistory() {
  sleepHistoryLoading.value = true
  try {
    const ret = resolveResponse(await listDailySleepHistory({ page: sleepHistoryQuery.page, pageSize: sleepHistoryQuery.pageSize }))
    if (!ret.ok) return
    sleepHistoryTotal.value = Number(ret.data?.total || 0)
    sleepHistoryRows.value = Array.isArray(ret.data?.rows) ? ret.data.rows : []
  } catch (error: any) {
    window.alert(getRequestErrorMessage(error, '睡眠历史加载失败'))
  } finally {
    sleepHistoryLoading.value = false
  }
}

async function loadMoodHistory() {
  moodHistoryLoading.value = true
  try {
    const ret = resolveResponse(await listDailyMoodHistory({ page: moodHistoryQuery.page, pageSize: moodHistoryQuery.pageSize }))
    if (!ret.ok) return
    moodHistoryTotal.value = Number(ret.data?.total || 0)
    moodHistoryRows.value = Array.isArray(ret.data?.rows) ? ret.data.rows : []
  } catch (error: any) {
    window.alert(getRequestErrorMessage(error, '心情历史加载失败'))
  } finally {
    moodHistoryLoading.value = false
  }
}

function resetMedicalForm() {
  medicalForm.id = 0
  medicalForm.heartRate = ''
  medicalForm.respiratoryRate = ''
  medicalForm.bloodPressureSys = ''
  medicalForm.bloodPressureDia = ''
  medicalForm.lungCapacity = ''
  medicalForm.bodyFatPercentage = ''
  medicalForm.measureDate = getTodayDateString()
  medicalForm.measureTime = ''
  medicalForm.measurePosition = ''
  medicalForm.deviceType = ''
  medicalForm.remark = ''
}

function fillMedicalForm(item: any) {
  medicalForm.id = item.id || 0
  medicalForm.heartRate = item.heartRate != null ? String(item.heartRate) : ''
  medicalForm.respiratoryRate = item.respiratoryRate != null ? String(item.respiratoryRate) : ''
  medicalForm.bloodPressureSys = item.bloodPressureSys != null ? String(item.bloodPressureSys) : ''
  medicalForm.bloodPressureDia = item.bloodPressureDia != null ? String(item.bloodPressureDia) : ''
  medicalForm.lungCapacity = item.lungCapacity != null ? String(item.lungCapacity) : ''
  medicalForm.bodyFatPercentage = item.bodyFatPercentage != null ? String(item.bodyFatPercentage) : ''
  medicalForm.measureDate = item.measureDate || getTodayDateString()
  medicalForm.measureTime = item.measureTime ? String(item.measureTime).slice(0, 5) : ''
  medicalForm.measurePosition = item.measurePosition || ''
  medicalForm.deviceType = item.deviceType || ''
  medicalForm.remark = item.remark && item.remark !== 'null' ? item.remark : ''
}

async function loadMedicalRecords() {
  medicalLoading.value = true
  try {
    const ready = await ensureAccountLoaded()
    if (!ready || !accountInfo.value?.patientId) return
    const ret = resolveResponse(await listPatientMedical(accountInfo.value.patientId))
    if (!ret.ok) return
    medicalList.value = Array.isArray(ret.data) ? ret.data : []
  } catch (error: any) {
    window.alert(getRequestErrorMessage(error, '检查记录加载失败'))
  } finally {
    medicalLoading.value = false
  }
}

async function handleSaveMedicalRecord() {
  if (!accountInfo.value?.patientId) return window.alert('未获取到患者信息')
  if (!medicalForm.measureDate) return window.alert('请填写测量日期')

  const payload = {
    heartRate: toNumber(medicalForm.heartRate),
    respiratoryRate: toNumber(medicalForm.respiratoryRate),
    bloodPressureSys: toNumber(medicalForm.bloodPressureSys),
    bloodPressureDia: toNumber(medicalForm.bloodPressureDia),
    lungCapacity: toNumber(medicalForm.lungCapacity),
    bodyFatPercentage: toNumber(medicalForm.bodyFatPercentage),
    measureDate: medicalForm.measureDate,
    measureTime: withSeconds(medicalForm.measureTime),
    measurePosition: medicalForm.measurePosition.trim() || undefined,
    deviceType: medicalForm.deviceType.trim() || undefined,
    remark: medicalForm.remark.trim() || undefined,
  }

  medicalSaving.value = true
  try {
    const ret = medicalForm.id
      ? resolveResponse(await updatePatientMedical({ id: medicalForm.id, ...payload }))
      : resolveResponse(await addPatientMedical({ patientId: accountInfo.value.patientId, ...payload }))
    if (!ret.ok) return
    window.alert(medicalForm.id ? '检查记录已更新' : '检查记录已添加')
    resetMedicalForm()
    await loadMedicalRecords()
  } catch (error: any) {
    window.alert(getRequestErrorMessage(error, '检查记录保存失败'))
  } finally {
    medicalSaving.value = false
  }
}

async function handleDeleteMedicalRecord(id: number) {
  if (!window.confirm('确认删除该检查记录吗？')) return
  try {
    const ret = resolveResponse(await deletePatientMedical(id))
    if (!ret.ok) return
    window.alert('删除成功')
    if (medicalForm.id === id) resetMedicalForm()
    await loadMedicalRecords()
  } catch (error: any) {
    window.alert(getRequestErrorMessage(error, '检查记录删除失败'))
  }
}

function formatFileSize(size?: number) {
  if (size == null || Number.isNaN(size)) return '-'
  if (size < 1024) return `${size} B`
  if (size < 1024 * 1024) return `${(size / 1024).toFixed(1)} KB`
  return `${(size / (1024 * 1024)).toFixed(2)} MB`
}

function handleAttachmentFileChange(event: Event) {
  const target = event.target as HTMLInputElement
  const file = target.files && target.files[0] ? target.files[0] : null
  attachmentFile.value = file
}

async function loadAttachments() {
  attachmentLoading.value = true
  try {
    const ready = await ensureAccountLoaded()
    if (!ready || !accountInfo.value?.patientId) return
    const ret = resolveResponse(await listPatientAttachment(accountInfo.value.patientId))
    if (!ret.ok) return
    attachmentList.value = Array.isArray(ret.data) ? ret.data : []
  } catch (error: any) {
    window.alert(getRequestErrorMessage(error, '附件列表加载失败'))
  } finally {
    attachmentLoading.value = false
  }
}

async function handleUploadAttachment() {
  if (!accountInfo.value?.patientId) return window.alert('未获取到患者信息')
  if (!attachmentFile.value) return window.alert('请选择文件')
  attachmentSaving.value = true
  try {
    const ret = resolveResponse(
      await addPatientAttachment({
        patientId: accountInfo.value.patientId,
        file: attachmentFile.value,
        content: attachmentForm.content.trim() || undefined,
        attachmentDate: attachmentForm.attachmentDate || undefined,
      }),
    )
    if (!ret.ok) return
    window.alert('附件上传成功')
    attachmentForm.content = ''
    attachmentForm.attachmentDate = getTodayDateString()
    attachmentFile.value = null
    await loadAttachments()
  } catch (error: any) {
    window.alert(getRequestErrorMessage(error, '附件上传失败'))
  } finally {
    attachmentSaving.value = false
  }
}

async function handleDeleteAttachment(id: number) {
  if (!window.confirm('确认删除该附件吗？')) return
  try {
    const ret = resolveResponse(await deletePatientAttachment(id))
    if (!ret.ok) return
    window.alert('附件已删除')
    await loadAttachments()
  } catch (error: any) {
    window.alert(getRequestErrorMessage(error, '附件删除失败'))
  }
}

function resetHabitForm() {
  habitForm.id = 0
  habitForm.habitTypeId = ''
  habitForm.status = '1'
  habitForm.startAge = ''
  habitForm.durationYears = ''
  habitForm.frequency = '1'
  habitForm.quantityDesc = ''
  habitForm.quitYears = ''
  habitForm.remark = ''
}

function getHabitTypeById(id: number) {
  return habitTypes.value.find((item) => item.id === id) || null
}

function getHabitTypeName(id: number) {
  const item = getHabitTypeById(id)
  return item?.habitName || `类型#${id}`
}

function getHabitStatusLabel(value: number) {
  return habitStatusOptions.find((x) => x.value === value)?.label || '未知'
}

function getHabitFrequencyLabel(value: number) {
  return habitFrequencyOptions.find((x) => x.value === value)?.label || '未知'
}

function fillHabitForm(item: any) {
  habitForm.id = item.id || 0
  habitForm.habitTypeId = String(item.habitTypeId || '')
  habitForm.status = String(item.status ?? 1)
  habitForm.startAge = item.startAge != null ? String(item.startAge) : ''
  habitForm.durationYears = item.durationYears != null ? String(item.durationYears) : ''
  habitForm.frequency = String(item.frequency ?? 1)
  habitForm.quantityDesc = item.quantityDesc != null ? String(item.quantityDesc) : ''
  habitForm.quitYears = item.quitYears != null ? String(item.quitYears) : ''
  habitForm.remark = item.remark && item.remark !== 'null' ? item.remark : ''
}

function handleHabitTypeChange() {
  const habitTypeId = toNumber(habitForm.habitTypeId)
  if (!habitTypeId) return
  const selected = getHabitTypeById(habitTypeId)
  if (selected?.unitMeasurement === '次') {
    habitForm.quantityDesc = '1'
  }
}

async function loadHabitModule() {
  habitLoading.value = true
  try {
    const ready = await ensureAccountLoaded()
    if (!ready || !accountInfo.value?.patientId) return
    const [typeRes, habitRes] = await Promise.all([
      getHabitTypes(1),
      listPatientHabit(accountInfo.value.patientId),
    ])
    const typeRet = resolveResponse(typeRes)
    if (typeRet.ok) habitTypes.value = Array.isArray(typeRet.data) ? typeRet.data : []
    const habitRet = resolveResponse(habitRes)
    if (habitRet.ok) habitList.value = Array.isArray(habitRet.data) ? habitRet.data : []
  } catch (error: any) {
    window.alert(getRequestErrorMessage(error, '个人习惯加载失败'))
  } finally {
    habitLoading.value = false
  }
}

async function handleSaveHabit() {
  if (!accountInfo.value?.patientId) return window.alert('未获取到患者信息')
  const habitTypeId = toNumber(habitForm.habitTypeId)
  const startAge = toNumber(habitForm.startAge)
  if (!habitTypeId) return window.alert('请选择习惯类型')
  if (startAge === undefined) return window.alert('请输入开始年龄')

  const selectedType = getHabitTypeById(habitTypeId)
  const unitIsTimes = selectedType?.unitMeasurement === '次'
  const quantityValue = unitIsTimes ? 1 : toNumber(habitForm.quantityDesc)

  const payload = {
    status: Number(habitForm.status),
    startAge,
    durationYears: toNumber(habitForm.durationYears),
    frequency: Number(habitForm.frequency),
    quantityDesc: quantityValue,
    quitYears: toNumber(habitForm.quitYears),
    remark: habitForm.remark.trim() || undefined,
  }

  habitSaving.value = true
  try {
    const ret = habitForm.id
      ? resolveResponse(await updatePatientHabit({ id: habitForm.id, ...payload }))
      : resolveResponse(await addPatientHabit({ patientId: accountInfo.value.patientId, habitTypeId, ...payload }))
    if (!ret.ok) return
    window.alert(habitForm.id ? '个人习惯已更新' : '个人习惯已添加')
    resetHabitForm()
    await loadHabitModule()
  } catch (error: any) {
    window.alert(getRequestErrorMessage(error, '个人习惯保存失败'))
  } finally {
    habitSaving.value = false
  }
}

function resetRelativeForm() {
  relativeForm.id = 0
  relativeForm.relationship = '1'
  relativeForm.patientName = ''
  relativeForm.birthDate = ''
}

function fillRelativeForm(item: any) {
  relativeForm.id = item.id || 0
  relativeForm.relationship = String(item.relationship ?? 0)
  relativeForm.patientName = item.patientName || ''
  relativeForm.birthDate = item.birthDate || ''
}

function resetRelativeHistoryForm() {
  relativeHistoryForm.id = 0
  relativeHistoryForm.diseaseName = ''
  relativeHistoryForm.diseaseType = '0'
  relativeHistoryForm.isHereditary = '0'
  relativeHistoryForm.onsetAge = ''
  relativeHistoryForm.treatmentStatus = '1'
  relativeHistoryForm.severity = '1'
  relativeHistoryForm.acquisitionMethod = '1'
  relativeHistoryForm.remark = ''
}

function fillRelativeHistoryForm(item: any) {
  relativeHistoryForm.id = item.id || 0
  relativeHistoryForm.diseaseName = item.diseaseName || ''
  relativeHistoryForm.diseaseType = String(item.diseaseType ?? 0)
  relativeHistoryForm.isHereditary = String(item.isHereditary ?? 0)
  relativeHistoryForm.onsetAge = item.onsetAge != null ? String(item.onsetAge) : ''
  relativeHistoryForm.treatmentStatus = String(item.treatmentStatus ?? 1)
  relativeHistoryForm.severity = String(item.severity ?? 1)
  relativeHistoryForm.acquisitionMethod = String(item.acquisitionMethod ?? 1)
  relativeHistoryForm.remark = item.remark && item.remark !== 'null' ? item.remark : ''
}

async function loadRelativeHistory(relativeId: number) {
  const ret = resolveResponse(await listPatientRelativeHistory(relativeId))
  if (!ret.ok) return
  relativeHistoryList.value = Array.isArray(ret.data) ? ret.data : []
}

async function handleRefreshRelativeHistory() {
  if (!activeRelativeId.value) return
  await loadRelativeHistory(activeRelativeId.value)
}

async function loadFamilyModule() {
  relativeLoading.value = true
  try {
    const ready = await ensureAccountLoaded()
    if (!ready || !accountInfo.value?.patientId) return
    const ret = resolveResponse(await listPatientRelative(accountInfo.value.patientId))
    if (!ret.ok) return
    relativeList.value = Array.isArray(ret.data) ? ret.data : []
    if (relativeList.value.length) {
      const firstId = Number(relativeList.value[0].id)
      activeRelativeId.value = firstId
      await loadRelativeHistory(firstId)
    } else {
      activeRelativeId.value = null
      relativeHistoryList.value = []
    }
  } catch (error: any) {
    window.alert(getRequestErrorMessage(error, '亲属信息加载失败'))
  } finally {
    relativeLoading.value = false
  }
}

async function handleSelectRelative(id: number) {
  activeRelativeId.value = id
  resetRelativeHistoryForm()
  try {
    await loadRelativeHistory(id)
  } catch (error: any) {
    window.alert(getRequestErrorMessage(error, '亲属病史加载失败'))
  }
}

async function handleSaveRelative() {
  if (!accountInfo.value?.patientId) return window.alert('未获取到患者信息')
  const relationship = Number(relativeForm.relationship)
  const patientName = relativeForm.patientName.trim()
  if (!patientName) return window.alert('请输入亲属姓名')
  if (!relativeForm.birthDate) return window.alert('请选择出生日期')

  relativeSaving.value = true
  try {
    const ret = relativeForm.id
      ? resolveResponse(
          await updatePatientRelative({
            id: relativeForm.id,
            relationship,
            patientName,
            birthDate: relativeForm.birthDate,
          }),
        )
      : resolveResponse(
          await addPatientRelative({
            patientId: accountInfo.value.patientId,
            relationship,
            patientName,
            birthDate: relativeForm.birthDate,
          }),
        )
    if (!ret.ok) return
    window.alert(relativeForm.id ? '亲属信息已更新' : '亲属信息已添加')
    resetRelativeForm()
    await loadFamilyModule()
  } catch (error: any) {
    window.alert(getRequestErrorMessage(error, '亲属信息保存失败'))
  } finally {
    relativeSaving.value = false
  }
}

async function handleSaveRelativeHistory() {
  const relativeId = activeRelativeId.value
  if (!relativeId) return window.alert('请先选择亲属')
  const onsetAge = toNumber(relativeHistoryForm.onsetAge)
  const diseaseName = relativeHistoryForm.diseaseName.trim()
  if (!diseaseName) return window.alert('请输入疾病名称')
  if (onsetAge === undefined) return window.alert('请输入发病年龄')

  const payload = {
    diseaseName,
    diseaseType: Number(relativeHistoryForm.diseaseType),
    isHereditary: Number(relativeHistoryForm.isHereditary),
    onsetAge,
    treatmentStatus: Number(relativeHistoryForm.treatmentStatus),
    severity: Number(relativeHistoryForm.severity),
    acquisitionMethod: Number(relativeHistoryForm.acquisitionMethod),
    remark: relativeHistoryForm.remark.trim() || undefined,
  }

  relativeHistorySaving.value = true
  try {
    const ret = relativeHistoryForm.id
      ? resolveResponse(await updatePatientRelativeHistory({ id: relativeHistoryForm.id, ...payload }))
      : resolveResponse(await addPatientRelativeHistory({ relativeId, ...payload }))
    if (!ret.ok) return
    window.alert(relativeHistoryForm.id ? '亲属病史已更新' : '亲属病史已添加')
    resetRelativeHistoryForm()
    await loadRelativeHistory(relativeId)
  } catch (error: any) {
    window.alert(getRequestErrorMessage(error, '亲属病史保存失败'))
  } finally {
    relativeHistorySaving.value = false
  }
}

async function handleDeleteRelativeHistory(id: number) {
  if (!window.confirm('确认删除该亲属病史吗？')) return
  try {
    const ret = resolveResponse(await deletePatientRelativeHistory(id))
    if (!ret.ok) return
    window.alert('删除成功')
    if (relativeHistoryForm.id === id) resetRelativeHistoryForm()
    if (activeRelativeId.value) await loadRelativeHistory(activeRelativeId.value)
  } catch (error: any) {
    window.alert(getRequestErrorMessage(error, '亲属病史删除失败'))
  }
}

function isDailyHistoryActive() {
  return dailyHistoryMenuKeys.has(activeMenu.value)
}

function toggleDailyHistoryMenu() {
  dailyMenuExpanded.value = !dailyMenuExpanded.value
}

function switchMenu(key: MenuKey) {
  activeMenu.value = key
  if (key === 'personal-center') loadPersonalCenter()
  if (key === 'today-record') loadTodayRecordModule()
  if (key === 'history-disease') loadHistoryDisease()
  if (key === 'diet-record') loadDietHistory()
  if (key === 'body-record') loadBodyHistory()
  if (key === 'sport-record') loadExerciseHistory()
  if (key === 'sleep-record') loadSleepHistory()
  if (key === 'mood-record') loadMoodHistory()
  if (key === 'check-record') loadMedicalRecords()
  if (key === 'attachment') loadAttachments()
  if (key === 'personal-habit') loadHabitModule()
  if (key === 'family-manage') loadFamilyModule()
  if (key === 'ai-consult') loadAiConsult()
}

const aiMessages = ref<any[]>([])
const aiHistoryTotal = ref(0)
const aiHistoryQuery = reactive({ page: 1, pageSize: 10 })
const aiHistoryLoading = ref(false)
const aiSending = ref(false)
const aiInputText = ref('')
const aiPersonasId = ref<number | null>(null)
const aiExpandedContents = ref<Set<number>>(new Set())

function toggleAiContent(id: number) {
  if (aiExpandedContents.value.has(id)) {
    aiExpandedContents.value.delete(id)
  } else {
    aiExpandedContents.value.add(id)
  }
}

function isAiContentExpanded(id: number) {
  return aiExpandedContents.value.has(id)
}

async function loadAiConsult() {
  await ensureAccountLoaded()
  if (!accountInfo.value?.patientId) return
  if (!aiPersonasId.value) {
    try {
      const patientRet = resolveResponse(await getPatientById(accountInfo.value.patientId))
      if (patientRet.ok && patientRet.data?.personasId) {
        aiPersonasId.value = patientRet.data.personasId
      } else {
        return
      }
    } catch {
      window.alert('获取患者信息失败')
      return
    }
  }
  await loadAiHistory(true)
  nextTick(() => scrollToAiBottom())
}

async function handleAiRefresh() {
  await loadAiHistory(true)
  nextTick(() => scrollToAiBottom())
}

async function loadAiHistory(reset = false) {
  if (!aiPersonasId.value) return
  if (reset) {
    aiHistoryQuery.page = 1
    aiMessages.value = []
    aiExpandedContents.value.clear()
  }
  aiHistoryLoading.value = true
  try {
    const ret = resolveResponse(
      await dialogFilter({
        personasId: aiPersonasId.value,
        page: aiHistoryQuery.page,
        pageSize: aiHistoryQuery.pageSize,
      }),
    )
    if (!ret.ok) return
    aiHistoryTotal.value = Number(ret.data?.total || 0)
    const rows = Array.isArray(ret.data?.rows) ? ret.data.rows : []
    if (reset) {
      aiMessages.value = rows.reverse()
    } else {
      aiMessages.value = [...rows.reverse(), ...aiMessages.value]
    }
  } catch (error: any) {
    window.alert(getRequestErrorMessage(error, 'AI对话历史加载失败'))
  } finally {
    aiHistoryLoading.value = false
  }
}

async function loadAiMoreHistory() {
  const container = document.querySelector('.ai-chat-messages')
  const prevScrollHeight = container ? container.scrollHeight : 0
  const prevScrollTop = container ? container.scrollTop : 0
  aiHistoryQuery.page++
  await loadAiHistory(false)
  nextTick(() => {
    if (container) {
      const newScrollHeight = container.scrollHeight
      container.scrollTop = prevScrollTop + (newScrollHeight - prevScrollHeight)
    }
  })
}

function scrollToAiBottom() {
  const container = document.querySelector('.ai-chat-messages')
  if (container) {
    container.scrollTop = container.scrollHeight
  }
}

async function handleAiSend() {
  const question = aiInputText.value.trim()
  if (!question) return window.alert('请输入咨询内容')
  if (!aiPersonasId.value) return window.alert('未获取到患者信息')

  aiSending.value = true
  const tempUserMsg = { id: Date.now(), question, answer: '', content: '', createTime: new Date().toISOString(), _pending: true }
  aiMessages.value.push(tempUserMsg)
  aiInputText.value = ''
  setTimeout(scrollToAiBottom, 50)

  try {
    const ret = resolveResponse(
      await dialogSend({
        personasId: aiPersonasId.value,
        question,
      }),
    )
    if (!ret.ok) {
      aiMessages.value = aiMessages.value.filter((m) => m.id !== tempUserMsg.id)
      aiInputText.value = question
      return
    }
    const idx = aiMessages.value.findIndex((m) => m.id === tempUserMsg.id)
    if (idx >= 0) {
      aiMessages.value[idx] = ret.data
    } else {
      aiMessages.value.push(ret.data)
    }
    aiHistoryTotal.value++
    setTimeout(scrollToAiBottom, 50)
  } catch (error: any) {
    aiMessages.value = aiMessages.value.filter((m) => m.id !== tempUserMsg.id)
    aiInputText.value = question
    window.alert(getRequestErrorMessage(error, '发送失败'))
  } finally {
    aiSending.value = false
  }
}

function renderAiAnswer(text: string) {
  if (!text) return ''
  let html = text
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
  html = html.replace(/^(###)\s+(.+)$/gm, '<h4>$2</h4>')
  html = html.replace(/^(##)\s+(.+)$/gm, '<h3>$2</h3>')
  html = html.replace(/^(#)\s+(.+)$/gm, '<h2>$2</h2>')
  html = html.replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')
  html = html.replace(/\[(.+?)\]/g, '<span class="ai-tag">$1</span>')
  html = html.replace(/\n/g, '<br/>')
  return html
}

const pageTitle = computed(() => {
  const selected = [...menuItems, ...dailyHistoryMenuItems].find((item) => item.key === activeMenu.value)
  return selected ? selected.label : ''
})

onMounted(() => {
  loadPersonalCenter()
})
</script>

<template>
  <div class="layout">
    <aside class="sidebar">
      <h1 class="system-title">日日安-患者中心</h1>
      <nav class="menu">
        <button
          v-for="item in menuItemsBeforeDaily"
          :key="item.key"
          class="menu-item"
          :class="{ active: activeMenu === item.key }"
          @click="switchMenu(item.key)"
        >
          {{ item.label }}
        </button>

        <button class="menu-item menu-parent" :class="{ active: isDailyHistoryActive() }" @click="toggleDailyHistoryMenu">
          <span>历史日常记录</span>
          <span class="menu-arrow">{{ dailyMenuExpanded ? 'v' : '>' }}</span>
        </button>
        <div v-if="dailyMenuExpanded" class="menu-sub-list">
          <button
            v-for="item in dailyHistoryMenuItems"
            :key="item.key"
            class="menu-item menu-sub-item"
            :class="{ active: activeMenu === item.key }"
            @click="switchMenu(item.key)"
          >
            {{ item.label }}
          </button>
        </div>

        <button
          v-for="item in menuItemsAfterDaily"
          :key="item.key"
          class="menu-item"
          :class="{ active: activeMenu === item.key }"
          @click="switchMenu(item.key)"
        >
          {{ item.label }}
        </button>
      </nav>
    </aside>

    <main class="content">
      <div class="content-header">
        <h2>{{ pageTitle }}</h2>
        <button v-if="activeMenu === 'personal-center'" type="button" class="btn-light" @click="handleLogout">退出登录</button>
      </div>

      <div v-if="activeMenu === 'personal-center'" class="personal-center">
        <section class="card">
          <h3>账户信息</h3>
          <div v-if="loading" class="tip">数据加载中...</div>
          <div v-else-if="accountInfo" class="grid">
            <div class="field"><span>用户名</span><strong>{{ accountInfo.username }}</strong></div>
            <div class="field"><span>手机号</span><strong>{{ accountInfo.phone }}</strong></div>
            <div class="field"><span>邮箱</span><strong>{{ accountInfo.email }}</strong></div>
          </div>
        </section>

        <section class="card">
          <h3>患者基础信息</h3>
          <form class="form" @submit.prevent="handleSavePersonalCenter">
            <div class="row"><label>姓名</label><input v-model="patientForm.patientName" type="text" /></div>
            <div class="row">
              <label>性别</label>
              <select v-model="patientForm.patientGender">
                <option v-for="item in genderOptions" :key="item.value" :value="item.value">
                  {{ item.label }}
                </option>
              </select>
            </div>
            <div class="row"><label>身份证号</label><input v-model="patientForm.idCard" type="text" /></div>
            <div class="row"><label>出生日期</label><input v-model="patientForm.birthDate" type="date" /></div>
            <div class="row"><label>民族</label><input v-model="patientForm.nation" type="text" /></div>
            <div class="row">
              <label>婚姻状况</label>
              <select v-model="patientForm.maritalStatus">
                <option v-for="item in maritalOptions" :key="item.value" :value="item.value">
                  {{ item.label }}
                </option>
              </select>
            </div>
            <div class="row">
              <label>文化程度</label>
              <select v-model="patientForm.education">
                <option v-for="item in educationOptions" :key="item.value" :value="item.value">
                  {{ item.label }}
                </option>
              </select>
            </div>
            <div class="row"><label>职业</label><input v-model="patientForm.occupation" type="text" /></div>
            <div class="row row-full"><label>地址</label><input v-model="patientForm.address" type="text" /></div>
            <div class="row"><label>联系电话</label><input v-model="patientForm.phoneNumber" type="text" /></div>
            <div class="row"><label>紧急联系电话</label><input v-model="patientForm.emergencyNumber" type="text" /></div>
            <div class="row row-full"><label>紧急联系人说明</label><input v-model="patientForm.emergencyContent" type="text" /></div>
            <div class="actions">
              <button type="submit" class="btn-save" :disabled="loading || saving">
                {{ saving ? '保存中...' : '保存信息' }}
              </button>
            </div>
          </form>
        </section>
      </div>

      <div v-else-if="activeMenu === 'today-record'" class="today-record-wrap">
        <section class="card">
          <div class="tip" v-if="todayLoading">数据加载中...</div>
          <form class="form" @submit.prevent>
            <div class="row">
              <label>记录日期</label>
              <input v-model="todayRecordForm.recordDate" type="date" :max="getTodayDateString()" />
            </div>
            <div class="row row-full"><label>备注</label><input v-model="todayRecordForm.remark" type="text" placeholder="可选" /></div>
            <div class="actions">
              <button v-if="!todayRecord" type="button" class="btn-save" :disabled="todaySaving || todayLoading" @click="handleCreateTodayRecord">
                {{ todaySaving ? '创建中...' : '创建今日总表' }}
              </button>
              <button v-else type="button" class="btn-save" :disabled="todaySaving || todayLoading" @click="handleUpdateTodayRecord">
                {{ todaySaving ? '保存中...' : '更新今日备注' }}
              </button>
              <button type="button" class="btn-light" @click="loadTodayRecordModule">刷新</button>
            </div>
          </form>

        </section>

        <template v-if="todayRecord">
          <section class="card">
            <form class="section-head" @submit.prevent="handleSaveBody">
              <h3>身体测量</h3>
              <button type="submit" class="btn-save">{{ bodyForm.id ? '更新' : '添加' }}</button>
            </form>
            <form class="mini-form" @submit.prevent="handleSaveBody">
              <input v-model="bodyForm.height" type="number" step="0.1" placeholder="身高(cm)" />
              <input v-model="bodyForm.weight" type="number" step="0.1" placeholder="体重(kg)" />
              <input v-model="bodyForm.waist" type="number" step="0.1" placeholder="腰围(cm)" />
              <input v-model="bodyForm.temperature" type="number" step="0.1" placeholder="体温(℃)" />
            </form>
            <div class="table-wrap" v-if="bodyList.length">
              <table class="table">
                <thead><tr><th>身高</th><th>体重</th><th>腰围</th><th>体温</th><th>操作</th></tr></thead>
                <tbody>
                  <tr v-for="item in bodyList" :key="item.id">
                    <td>{{ item.height }}</td><td>{{ item.weight }}</td><td>{{ item.waist }}</td><td>{{ item.temperature }}</td>
                    <td><button class="btn-danger" @click="handleDeleteBody(item.id)">删除</button></td>
                  </tr>
                </tbody>
              </table>
            </div>
          </section>

          <section class="card">
            <div class="section-head">
              <h3>饮食记录</h3>
              <button type="button" class="btn-save" @click="handleAddDiet">添加</button>
            </div>
            <form class="mini-form" @submit.prevent="handleAddDiet">
              <input v-model="dietForm.content" type="text" placeholder="饮食描述" />
              <input v-model="dietForm.mealTime" type="time" />
            </form>
            <div class="table-wrap" v-if="dietList.length">
              <table class="table">
                <thead><tr><th>内容</th><th>时间</th><th>操作</th></tr></thead>
                <tbody>
                  <tr v-for="item in dietList" :key="item.id">
                    <td>{{ item.content }}</td><td>{{ item.mealTime }}</td>
                    <td><button class="btn-light" @click="handleEditDiet(item)">编辑</button><button class="btn-danger" @click="handleDeleteDiet(item.id)">删除</button></td>
                  </tr>
                </tbody>
              </table>
            </div>
          </section>

          <section class="card">
            <form class="section-head" @submit.prevent="handleAddExercise">
              <h3>运动记录</h3>
              <button type="submit" class="btn-save">添加</button>
            </form>
            <form class="mini-form" @submit.prevent="handleAddExercise">
              <input v-model="exerciseForm.exerciseType" type="text" placeholder="运动类型" />
              <input v-model="exerciseForm.durationMinutes" type="number" placeholder="时长(分钟)" />
              <input v-model="exerciseForm.intensity" type="number" min="1" max="5" placeholder="强度(1-5)" />
              <input v-model="exerciseForm.exerciseTime" type="time" />
              <input v-model="exerciseForm.description" type="text" placeholder="描述(可选)" />
            </form>
            <div class="table-wrap" v-if="exerciseList.length">
              <table class="table">
                <thead><tr><th>类型</th><th>时长</th><th>强度</th><th>时间</th><th>描述</th><th>操作</th></tr></thead>
                <tbody>
                  <tr v-for="item in exerciseList" :key="item.id">
                    <td>{{ item.exerciseType }}</td><td>{{ item.durationMinutes }}</td><td>{{ item.intensity }}</td><td>{{ item.exerciseTime }}</td><td>{{ item.description }}</td>
                    <td><button class="btn-light" @click="handleEditExercise(item)">编辑</button><button class="btn-danger" @click="handleDeleteExercise(item.id)">删除</button></td>
                  </tr>
                </tbody>
              </table>
            </div>
          </section>

          <section class="card">
            <div class="section-head">
              <h3>睡眠记录</h3>
              <button type="button" class="btn-save" @click="handleAddSleep">添加</button>
            </div>
            <div class="tip">建议记录在今日内醒来的睡眠。</div>
            <form class="mini-form" @submit.prevent="handleAddSleep">
              <input v-model="sleepForm.sleepStart" type="datetime-local" />
              <input v-model="sleepForm.sleepEnd" type="datetime-local" />
              <input v-model="sleepForm.quality" type="number" min="-3" max="3" placeholder="质量(-3~3)" />
              <input v-model="sleepForm.durationHours" type="number" step="0.1" placeholder="时长(小时,可选)" />
              <input v-model="sleepForm.awakeCount" type="number" min="0" placeholder="夜醒次数" />
              <input v-model="sleepForm.otherContent" type="text" placeholder="其他说明(可选)" />
            </form>
            <div class="table-wrap" v-if="sleepList.length">
              <table class="table">
                <thead><tr><th>入睡</th><th>醒来</th><th>质量</th><th>时长</th><th>夜醒</th><th>说明</th><th>操作</th></tr></thead>
                <tbody>
                  <tr v-for="item in sleepList" :key="item.id">
                    <td>{{ item.sleepStart }}</td><td>{{ item.sleepEnd }}</td><td>{{ item.quality }}</td><td>{{ item.durationHours }}</td><td>{{ item.awakeCount }}</td><td>{{ item.otherContent || item.otherCount }}</td>
                    <td><button class="btn-light" @click="handleEditSleep(item)">编辑</button><button class="btn-danger" @click="handleDeleteSleep(item.id)">删除</button></td>
                  </tr>
                </tbody>
              </table>
            </div>
          </section>

          <section class="card">
            <div class="section-head">
              <h3>心情记录</h3>
              <button type="button" class="btn-save" @click="handleAddMood">添加</button>
            </div>
            <form class="mini-form" @submit.prevent="handleAddMood">
              <input v-model="moodForm.score" type="number" min="-3" max="3" placeholder="评分(-3~3)" />
              <input v-model="moodForm.description" type="text" placeholder="描述(可选)" />
              <input v-model="moodForm.descriptionTime" type="time" />
            </form>
            <div class="table-wrap" v-if="moodList.length">
              <table class="table">
                <thead><tr><th>评分</th><th>描述</th><th>时间</th><th>操作</th></tr></thead>
                <tbody>
                  <tr v-for="item in moodList" :key="item.id">
                    <td>{{ item.score }}</td><td>{{ item.description }}</td><td>{{ item.descriptionTime }}</td>
                    <td><button class="btn-light" @click="handleEditMood(item)">编辑</button><button class="btn-danger" @click="handleDeleteMood(item.id)">删除</button></td>
                  </tr>
                </tbody>
              </table>
            </div>
          </section>
        </template>
      </div>

      <div v-else-if="activeMenu === 'diet-record'" class="diet-record-wrap">
        <section class="card">
          <div class="section-head">
            <h3>历史饮食记录</h3>
            <button type="button" class="btn-light" @click="loadDietHistory">刷新</button>
          </div>
          <div class="tip">共 {{ dietHistoryTotal }} 条，当前每页 {{ dietHistoryQuery.pageSize }} 条</div>
          <div v-if="dietHistoryLoading" class="tip">数据加载中...</div>
          <div v-else-if="dietHistoryRows.length" class="table-wrap">
            <table class="table">
              <thead>
                <tr>
                  <th>记录日期</th>
                  <th>饮食内容</th>
                  <th>饮食时间</th>
                  <th>创建时间</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="item in dietHistoryRows" :key="item.id">
                  <td>{{ item.recordDate || '-' }}</td>
                  <td>{{ item.content || '-' }}</td>
                  <td>{{ item.mealTime || '-' }}</td>
                  <td>{{ item.createTime || '-' }}</td>
                </tr>
              </tbody>
            </table>
          </div>
          <div v-else class="tip">暂无饮食记录。</div>
        </section>
      </div>

      <div v-else-if="activeMenu === 'sport-record'" class="sport-record-wrap">
        <section class="card">
          <div class="section-head">
            <h3>运动历史记录</h3>
            <button type="button" class="btn-light" @click="loadExerciseHistory">刷新</button>
          </div>
          <div class="tip">共 {{ exerciseHistoryTotal }} 条，当前每页 {{ exerciseHistoryQuery.pageSize }} 条</div>
          <div v-if="exerciseHistoryLoading" class="tip">数据加载中...</div>
          <div v-else-if="exerciseHistoryRows.length" class="table-wrap">
            <table class="table">
              <thead>
                <tr>
                  <th>记录日期</th>
                  <th>运动类型</th>
                  <th>时长(分钟)</th>
                  <th>强度</th>
                  <th>时间</th>
                  <th>描述</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="item in exerciseHistoryRows" :key="item.id">
                  <td>{{ item.recordDate || '-' }}</td>
                  <td>{{ item.exerciseType || '-' }}</td>
                  <td>{{ item.durationMinutes ?? '-' }}</td>
                  <td>{{ item.intensity ?? '-' }}</td>
                  <td>{{ item.exerciseTime || '-' }}</td>
                  <td>{{ item.description || '-' }}</td>
                </tr>
              </tbody>
            </table>
          </div>
          <div v-else class="tip">暂无运动历史记录。</div>
        </section>
      </div>

      <div v-else-if="activeMenu === 'sleep-record'" class="sleep-record-wrap">
        <section class="card">
          <div class="section-head">
            <h3>睡眠历史记录</h3>
            <button type="button" class="btn-light" @click="loadSleepHistory">刷新</button>
          </div>
          <div class="tip">共 {{ sleepHistoryTotal }} 条，当前每页 {{ sleepHistoryQuery.pageSize }} 条</div>
          <div v-if="sleepHistoryLoading" class="tip">数据加载中...</div>
          <div v-else-if="sleepHistoryRows.length" class="table-wrap">
            <table class="table">
              <thead>
                <tr>
                  <th>记录日期</th>
                  <th>入睡时间</th>
                  <th>醒来时间</th>
                  <th>质量</th>
                  <th>时长(小时)</th>
                  <th>夜醒次数</th>
                  <th>说明</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="item in sleepHistoryRows" :key="item.id">
                  <td>{{ item.recordDate || '-' }}</td>
                  <td>{{ item.sleepStart || '-' }}</td>
                  <td>{{ item.sleepEnd || '-' }}</td>
                  <td>{{ item.quality ?? '-' }}</td>
                  <td>{{ item.durationHours ?? '-' }}</td>
                  <td>{{ item.awakeCount ?? '-' }}</td>
                  <td>{{ item.otherContent || '-' }}</td>
                </tr>
              </tbody>
            </table>
          </div>
          <div v-else class="tip">暂无睡眠历史记录。</div>
        </section>
      </div>

      <div v-else-if="activeMenu === 'mood-record'" class="mood-record-wrap">
        <section class="card">
          <div class="section-head">
            <h3>心情历史记录</h3>
            <button type="button" class="btn-light" @click="loadMoodHistory">刷新</button>
          </div>
          <div class="tip">共 {{ moodHistoryTotal }} 条，当前每页 {{ moodHistoryQuery.pageSize }} 条</div>
          <div v-if="moodHistoryLoading" class="tip">数据加载中...</div>
          <div v-else-if="moodHistoryRows.length" class="table-wrap">
            <table class="table">
              <thead>
                <tr>
                  <th>记录日期</th>
                  <th>评分</th>
                  <th>描述</th>
                  <th>描述时间</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="item in moodHistoryRows" :key="item.id">
                  <td>{{ item.recordDate || '-' }}</td>
                  <td>{{ item.score ?? '-' }}</td>
                  <td>{{ item.description || '-' }}</td>
                  <td>{{ item.descriptionTime || '-' }}</td>
                </tr>
              </tbody>
            </table>
          </div>
          <div v-else class="tip">暂无心情历史记录。</div>
        </section>
      </div>

      <div v-else-if="activeMenu === 'body-record'" class="body-record-wrap">
        <section class="card">
          <div class="section-head">
            <h3>身体历史记录</h3>
            <button type="button" class="btn-light" @click="loadBodyHistory">刷新</button>
          </div>
          <div class="tip">共 {{ bodyHistoryTotal }} 条，当前每页 {{ bodyHistoryQuery.pageSize }} 条</div>
          <div v-if="bodyHistoryLoading" class="tip">数据加载中...</div>
          <div v-else-if="bodyHistoryRows.length" class="table-wrap">
            <table class="table">
              <thead>
                <tr>
                  <th>身高(cm)</th>
                  <th>体重(kg)</th>
                  <th>腰围(cm)</th>
                  <th>体温(℃)</th>
                  <th>创建时间</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="item in bodyHistoryRows" :key="item.id">
                  <td>{{ item.height ?? '-' }}</td>
                  <td>{{ item.weight ?? '-' }}</td>
                  <td>{{ item.waist ?? '-' }}</td>
                  <td>{{ item.temperature ?? '-' }}</td>
                  <td>{{ item.createTime || '-' }}</td>
                </tr>
              </tbody>
            </table>
          </div>
          <div v-else class="tip">暂无身体历史记录。</div>
        </section>
      </div>

      <div v-else-if="activeMenu === 'check-record'" class="check-record-wrap">
        <section class="card">
          <div class="section-head">
            <h3>检查记录列表</h3>
            <button type="button" class="btn-light" @click="loadMedicalRecords">刷新</button>
          </div>
          <div v-if="medicalLoading" class="tip">数据加载中...</div>
          <div v-else-if="medicalList.length" class="table-wrap">
            <table class="table">
              <thead>
                <tr>
                  <th>日期</th>
                  <th>时间</th>
                  <th>心率</th>
                  <th>呼吸频率</th>
                  <th>血压</th>
                  <th>肺活量</th>
                  <th>体脂率</th>
                  <th>操作</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="item in medicalList" :key="item.id">
                  <td>{{ item.measureDate || '-' }}</td>
                  <td>{{ item.measureTime || '-' }}</td>
                  <td>{{ item.heartRate ?? '-' }}</td>
                  <td>{{ item.respiratoryRate ?? '-' }}</td>
                  <td>{{ item.bloodPressureSys ?? '-' }}/{{ item.bloodPressureDia ?? '-' }}</td>
                  <td>{{ item.lungCapacity ?? '-' }}</td>
                  <td>{{ item.bodyFatPercentage ?? '-' }}</td>
                  <td>
                    <button class="btn-light" @click="fillMedicalForm(item)">编辑</button>
                    <button class="btn-danger" @click="handleDeleteMedicalRecord(item.id)">删除</button>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
          <div v-else class="tip">暂无检查记录。</div>
        </section>

        <section class="card">
          <div class="section-head">
            <h3>{{ medicalForm.id ? '编辑检查记录' : '新增检查记录' }}</h3>
            <button type="button" class="btn-light" @click="resetMedicalForm">清空</button>
          </div>
          <form class="form" @submit.prevent="handleSaveMedicalRecord">
            <div class="row"><label>测量日期</label><input v-model="medicalForm.measureDate" type="date" :max="getTodayDateString()" /></div>
            <div class="row"><label>测量时间</label><input v-model="medicalForm.measureTime" type="time" /></div>
            <div class="row"><label>心率(bpm)</label><input v-model="medicalForm.heartRate" type="number" min="0" placeholder="可选" /></div>
            <div class="row"><label>呼吸频率(次/分)</label><input v-model="medicalForm.respiratoryRate" type="number" min="0" placeholder="可选" /></div>
            <div class="row"><label>收缩压(mmHg)</label><input v-model="medicalForm.bloodPressureSys" type="number" min="0" placeholder="可选" /></div>
            <div class="row"><label>舒张压(mmHg)</label><input v-model="medicalForm.bloodPressureDia" type="number" min="0" placeholder="可选" /></div>
            <div class="row"><label>肺活量(ml)</label><input v-model="medicalForm.lungCapacity" type="number" min="0" placeholder="可选" /></div>
            <div class="row"><label>体脂率(%)</label><input v-model="medicalForm.bodyFatPercentage" type="number" step="0.1" min="0" placeholder="可选" /></div>
            <div class="row"><label>测量姿势/部位</label><input v-model="medicalForm.measurePosition" type="text" placeholder="可选，如坐姿" /></div>
            <div class="row"><label>设备类型</label><input v-model="medicalForm.deviceType" type="text" placeholder="可选" /></div>
            <div class="row row-full"><label>备注</label><input v-model="medicalForm.remark" type="text" placeholder="可选" /></div>
            <div class="actions">
              <button type="submit" class="btn-save" :disabled="medicalSaving">
                {{ medicalSaving ? '提交中...' : medicalForm.id ? '更新' : '添加' }}
              </button>
            </div>
          </form>
        </section>
      </div>

      <div v-else-if="activeMenu === 'history-disease'" class="history-wrap">
        <section class="card">
          <div class="section-head">
            <h3>既往病列表</h3>
            <button type="button" class="btn-light" @click="loadHistoryDisease">刷新</button>
          </div>
          <div class="tip" v-if="historyLoading">数据加载中...</div>
          <div class="table-wrap" v-else-if="historyList.length">
            <table class="table">
              <thead>
                <tr>
                  <th>疾病名称</th>
                  <th>分类</th>
                  <th>治疗状态</th>
                  <th>严重程度</th>
                  <th>操作</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="item in historyList" :key="item.id">
                  <td>{{ item.diseaseName }}</td>
                  <td>{{ getOptionLabel(diseaseTypeOptions, item.diseaseType) }}</td>
                  <td>{{ getOptionLabel(treatmentStatusOptions, item.treatmentStatus) }}</td>
                  <td>{{ getOptionLabel(severityOptions, item.severity) }}</td>
                  <td>
                    <button class="btn-light" @click="handleViewHistoryDetail(item.id)">查看详情</button>
                    <button class="btn-danger" @click="handleDeleteHistoryDisease(item.id)">删除</button>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
          <div v-else class="tip">暂无既往病记录，可在下方添加。</div>
        </section>

        <section class="card">
          <div class="section-head">
            <h3>{{ historyForm.id ? '编辑既往病' : '新增既往病' }}</h3>
            <button type="button" class="btn-light" @click="resetHistoryForm">清空</button>
          </div>
          <form class="form" @submit.prevent="handleSaveHistoryDisease">
            <div class="row">
              <label>疾病名称</label>
              <input v-model="historyForm.diseaseName" type="text" placeholder="请输入疾病名称" />
            </div>
            <div class="row">
              <label>疾病分类</label>
              <select v-model="historyForm.diseaseType">
                <option v-for="item in diseaseTypeOptions" :key="item.value" :value="String(item.value)">
                  {{ item.label }}
                </option>
              </select>
            </div>
            <div class="row">
              <label>是否遗传性</label>
              <select v-model="historyForm.isHereditary">
                <option v-for="item in hereditaryOptions" :key="item.value" :value="String(item.value)">
                  {{ item.label }}
                </option>
              </select>
            </div>
            <div class="row">
              <label>发病年龄</label>
              <input v-model="historyForm.onsetAge" type="number" min="0" placeholder="请输入发病年龄" />
            </div>
            <div class="row">
              <label>诊断日期</label>
              <input v-model="historyForm.diagnosisDate" type="date" />
            </div>
            <div class="row">
              <label>治疗状态</label>
              <select v-model="historyForm.treatmentStatus">
                <option v-for="item in treatmentStatusOptions" :key="item.value" :value="String(item.value)">
                  {{ item.label }}
                </option>
              </select>
            </div>
            <div class="row">
              <label>是否在服药</label>
              <select v-model="historyForm.isMedicating">
                <option v-for="item in medicatingOptions" :key="item.value" :value="String(item.value)">
                  {{ item.label }}
                </option>
              </select>
            </div>
            <div class="row">
              <label>严重程度</label>
              <select v-model="historyForm.severity">
                <option v-for="item in severityOptions" :key="item.value" :value="String(item.value)">
                  {{ item.label }}
                </option>
              </select>
            </div>
            <div class="row row-full">
              <label>服药详情</label>
              <input v-model="historyForm.medicationDetail" type="text" placeholder="可选" />
            </div>
            <div class="row">
              <label>诊断医院</label>
              <input v-model="historyForm.diagnosisHospital" type="text" placeholder="可选" />
            </div>
            <div class="row">
              <label>诊断医生</label>
              <input v-model="historyForm.diagnosisDoctor" type="text" placeholder="可选" />
            </div>
            <div class="row">
              <label>病历号</label>
              <input v-model="historyForm.medicalRecordNo" type="text" placeholder="可选" />
            </div>
            <div class="row row-full">
              <label>备注</label>
              <input v-model="historyForm.remark" type="text" placeholder="可选" />
            </div>
            <div class="actions">
              <button type="submit" class="btn-save" :disabled="historySaving">
                {{ historySaving ? '提交中...' : historyForm.id ? '更新' : '添加' }}
              </button>
            </div>
          </form>
        </section>

        <section class="card" v-if="historyDetail">
          <h3>完整详情</h3>
          <div class="detail-grid">
            <div class="field"><span>疾病名称</span><strong>{{ historyDetail.diseaseName }}</strong></div>
            <div class="field"><span>疾病分类</span><strong>{{ getOptionLabel(diseaseTypeOptions, historyDetail.diseaseType) }}</strong></div>
            <div class="field"><span>遗传性</span><strong>{{ getOptionLabel(hereditaryOptions, historyDetail.isHereditary) }}</strong></div>
            <div class="field"><span>诊断日期</span><strong>{{ historyDetail.diagnosisDate || '-' }}</strong></div>
            <div class="field"><span>发病年龄</span><strong>{{ historyDetail.onsetAge }}</strong></div>
            <div class="field"><span>治疗状态</span><strong>{{ getOptionLabel(treatmentStatusOptions, historyDetail.treatmentStatus) }}</strong></div>
            <div class="field"><span>是否服药</span><strong>{{ getOptionLabel(medicatingOptions, historyDetail.isMedicating) }}</strong></div>
            <div class="field"><span>严重程度</span><strong>{{ getOptionLabel(severityOptions, historyDetail.severity) }}</strong></div>
            <div class="field"><span>服药详情</span><strong>{{ historyDetail.medicationDetail || '-' }}</strong></div>
            <div class="field"><span>诊断医院</span><strong>{{ historyDetail.diagnosisHospital || '-' }}</strong></div>
            <div class="field"><span>诊断医生</span><strong>{{ historyDetail.diagnosisDoctor || '-' }}</strong></div>
            <div class="field"><span>病历号</span><strong>{{ historyDetail.medicalRecordNo || '-' }}</strong></div>
            <div class="field"><span>备注</span><strong>{{ historyDetail.remark && historyDetail.remark !== 'null' ? historyDetail.remark : '-' }}</strong></div>
          </div>
        </section>
      </div>

      <div v-else-if="activeMenu === 'attachment'" class="attachment-wrap">
        <section class="card">
          <div class="section-head">
            <h3>上传附件</h3>
            <button type="button" class="btn-light" @click="loadAttachments">刷新列表</button>
          </div>
          <form class="form" @submit.prevent="handleUploadAttachment">
            <div class="row row-full">
              <label>选择文件</label>
              <input type="file" @change="handleAttachmentFileChange" />
            </div>
            <div class="row">
              <label>附件日期</label>
              <input v-model="attachmentForm.attachmentDate" type="date" />
            </div>
            <div class="row">
              <label>说明</label>
              <input v-model="attachmentForm.content" type="text" placeholder="可选" />
            </div>
            <div class="actions">
              <button type="submit" class="btn-save" :disabled="attachmentSaving">
                {{ attachmentSaving ? '上传中...' : '上传附件' }}
              </button>
            </div>
          </form>
        </section>

        <section class="card">
          <h3>附件列表</h3>
          <div v-if="attachmentLoading" class="tip">数据加载中...</div>
          <div v-else-if="attachmentList.length" class="table-wrap">
            <table class="table">
              <thead>
                <tr>
                  <th>文件名</th>
                  <th>类型</th>
                  <th>大小</th>
                  <th>说明</th>
                  <th>附件日期</th>
                  <th>操作</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="item in attachmentList" :key="item.id">
                  <td>{{ item.fileName || '-' }}</td>
                  <td>{{ item.fileType || '-' }}</td>
                  <td>{{ formatFileSize(item.fileSize) }}</td>
                  <td>{{ item.content || '-' }}</td>
                  <td>{{ item.attachmentDate || '-' }}</td>
                  <td>
                    <a v-if="item.fileUrl" :href="item.fileUrl" target="_blank" rel="noreferrer" class="btn-light">查看</a>
                    <button class="btn-danger" @click="handleDeleteAttachment(item.id)">删除</button>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
          <div v-else class="tip">暂无附件记录。</div>
        </section>
      </div>

      <div v-else-if="activeMenu === 'personal-habit'" class="habit-wrap">
        <section class="card">
          <div class="section-head">
            <h3>个人习惯列表</h3>
            <button type="button" class="btn-light" @click="loadHabitModule">刷新</button>
          </div>
          <div v-if="habitLoading" class="tip">数据加载中...</div>
          <div v-else-if="habitList.length" class="table-wrap">
            <table class="table">
              <thead>
                <tr>
                  <th>习惯类型</th>
                  <th>状态</th>
                  <th>开始年龄</th>
                  <th>频率</th>
                  <th>数量</th>
                  <th>严重程度</th>
                  <th>备注</th>
                  <th>操作</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="item in habitList" :key="item.id">
                  <td>{{ getHabitTypeName(item.habitTypeId) }}</td>
                  <td>{{ getHabitStatusLabel(item.status) }}</td>
                  <td>{{ item.startAge ?? '-' }}</td>
                  <td>{{ getHabitFrequencyLabel(item.frequency) }}</td>
                  <td>{{ item.quantityDesc ?? '-' }}</td>
                  <td>{{ getOptionLabel(severityOptions, item.severity || 0) }}</td>
                  <td>{{ item.remark || '-' }}</td>
                  <td><button class="btn-light" @click="fillHabitForm(item)">编辑</button></td>
                </tr>
              </tbody>
            </table>
          </div>
          <div v-else class="tip">暂无个人习惯记录。</div>
        </section>

        <section class="card">
          <div class="section-head">
            <h3>{{ habitForm.id ? '编辑个人习惯' : '新增个人习惯' }}</h3>
            <button type="button" class="btn-light" @click="resetHabitForm">清空</button>
          </div>
          <form class="form" @submit.prevent="handleSaveHabit">
            <div class="row">
              <label>习惯类型</label>
              <select v-model="habitForm.habitTypeId" @change="handleHabitTypeChange" :disabled="!!habitForm.id">
                <option value="">请选择</option>
                <option v-for="item in habitTypes" :key="item.id" :value="String(item.id)">
                  {{ item.habitName }}（单位: {{ item.unitMeasurement || '-' }}）
                </option>
              </select>
            </div>
            <div class="row">
              <label>状态</label>
              <select v-model="habitForm.status">
                <option v-for="item in habitStatusOptions" :key="item.value" :value="String(item.value)">
                  {{ item.label }}
                </option>
              </select>
            </div>
            <div class="row"><label>开始年龄</label><input v-model="habitForm.startAge" type="number" min="0" /></div>
            <div class="row">
              <label>频率</label>
              <select v-model="habitForm.frequency">
                <option v-for="item in habitFrequencyOptions" :key="item.value" :value="String(item.value)">
                  {{ item.label }}
                </option>
              </select>
            </div>
            <div class="row"><label>持续年限</label><input v-model="habitForm.durationYears" type="number" step="0.1" min="0" placeholder="可选" /></div>
            <div class="row"><label>数量描述</label><input v-model="habitForm.quantityDesc" type="number" min="0" placeholder="可选" /></div>
            <div class="row"><label>戒除年限</label><input v-model="habitForm.quitYears" type="number" step="0.1" min="0" placeholder="可选" /></div>
            <div class="row row-full"><label>备注</label><input v-model="habitForm.remark" type="text" placeholder="可选" /></div>
            <div class="actions">
              <button type="submit" class="btn-save" :disabled="habitSaving">
                {{ habitSaving ? '提交中...' : habitForm.id ? '更新' : '添加' }}
              </button>
            </div>
          </form>
        </section>
      </div>

      <div v-else-if="activeMenu === 'family-manage'" class="family-wrap">
        <section class="card">
          <div class="section-head">
            <h3>亲属列表</h3>
            <button type="button" class="btn-light" @click="loadFamilyModule">刷新</button>
          </div>
          <div v-if="relativeLoading" class="tip">数据加载中...</div>
          <div v-else-if="relativeList.length" class="table-wrap">
            <table class="table">
              <thead>
                <tr>
                  <th>关系</th>
                  <th>姓名</th>
                  <th>出生日期</th>
                  <th>操作</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="item in relativeList" :key="item.id">
                  <td>{{ getOptionLabel(relationshipOptions, item.relationship) }}</td>
                  <td>{{ item.patientName }}</td>
                  <td>{{ item.birthDate }}</td>
                  <td>
                    <button class="btn-light" @click="fillRelativeForm(item)">编辑</button>
                    <button class="btn-light" @click="handleSelectRelative(item.id)">查看病史</button>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
          <div v-else class="tip">暂无亲属信息，请先添加。</div>
        </section>

        <section class="card">
          <div class="section-head">
            <h3>{{ relativeForm.id ? '编辑亲属' : '新增亲属' }}</h3>
            <button type="button" class="btn-light" @click="resetRelativeForm">清空</button>
          </div>
          <form class="form" @submit.prevent="handleSaveRelative">
            <div class="row">
              <label>关系</label>
              <select v-model="relativeForm.relationship">
                <option v-for="item in relationshipOptions" :key="item.value" :value="String(item.value)">
                  {{ item.label }}
                </option>
              </select>
            </div>
            <div class="row"><label>姓名</label><input v-model="relativeForm.patientName" type="text" /></div>
            <div class="row"><label>出生日期</label><input v-model="relativeForm.birthDate" type="date" /></div>
            <div class="actions">
              <button type="submit" class="btn-save" :disabled="relativeSaving">
                {{ relativeSaving ? '提交中...' : relativeForm.id ? '更新' : '添加' }}
              </button>
            </div>
          </form>
        </section>

        <section class="card">
          <div class="section-head">
            <h3>亲属病史{{ activeRelativeId ? `（亲属ID：${activeRelativeId}）` : '' }}</h3>
            <button type="button" class="btn-light" :disabled="!activeRelativeId" @click="handleRefreshRelativeHistory">刷新</button>
          </div>
          <div v-if="activeRelativeId && relativeHistoryList.length" class="table-wrap">
            <table class="table">
              <thead>
                <tr>
                  <th>疾病名称</th>
                  <th>分类</th>
                  <th>遗传性</th>
                  <th>发病年龄</th>
                  <th>治疗状态</th>
                  <th>严重程度</th>
                  <th>获取方式</th>
                  <th>操作</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="item in relativeHistoryList" :key="item.id">
                  <td>{{ item.diseaseName }}</td>
                  <td>{{ getOptionLabel(diseaseTypeOptions, item.diseaseType) }}</td>
                  <td>{{ getOptionLabel(hereditaryOptions, item.isHereditary) }}</td>
                  <td>{{ item.onsetAge }}</td>
                  <td>{{ getOptionLabel(relativeTreatmentStatusOptions, item.treatmentStatus) }}</td>
                  <td>{{ getOptionLabel(severityOptions, item.severity) }}</td>
                  <td>{{ getOptionLabel(acquisitionMethodOptions, item.acquisitionMethod) }}</td>
                  <td>
                    <button class="btn-light" @click="fillRelativeHistoryForm(item)">编辑</button>
                    <button class="btn-danger" @click="handleDeleteRelativeHistory(item.id)">删除</button>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
          <div v-else class="tip">{{ activeRelativeId ? '暂无亲属病史记录。' : '请先从上方选择亲属查看或维护病史。' }}</div>
        </section>

        <section class="card">
          <div class="section-head">
            <h3>{{ relativeHistoryForm.id ? '编辑亲属病史' : '新增亲属病史' }}</h3>
            <button type="button" class="btn-light" @click="resetRelativeHistoryForm">清空</button>
          </div>
          <form class="form" @submit.prevent="handleSaveRelativeHistory">
            <div class="row"><label>疾病名称</label><input v-model="relativeHistoryForm.diseaseName" type="text" /></div>
            <div class="row">
              <label>疾病分类</label>
              <select v-model="relativeHistoryForm.diseaseType">
                <option v-for="item in diseaseTypeOptions" :key="item.value" :value="String(item.value)">{{ item.label }}</option>
              </select>
            </div>
            <div class="row">
              <label>是否遗传性</label>
              <select v-model="relativeHistoryForm.isHereditary">
                <option v-for="item in hereditaryOptions" :key="item.value" :value="String(item.value)">{{ item.label }}</option>
              </select>
            </div>
            <div class="row"><label>发病年龄</label><input v-model="relativeHistoryForm.onsetAge" type="number" min="0" /></div>
            <div class="row">
              <label>治疗状态</label>
              <select v-model="relativeHistoryForm.treatmentStatus">
                <option v-for="item in relativeTreatmentStatusOptions" :key="item.value" :value="String(item.value)">{{ item.label }}</option>
              </select>
            </div>
            <div class="row">
              <label>严重程度</label>
              <select v-model="relativeHistoryForm.severity">
                <option v-for="item in severityOptions" :key="item.value" :value="String(item.value)">{{ item.label }}</option>
              </select>
            </div>
            <div class="row">
              <label>获取方式</label>
              <select v-model="relativeHistoryForm.acquisitionMethod">
                <option v-for="item in acquisitionMethodOptions" :key="item.value" :value="String(item.value)">{{ item.label }}</option>
              </select>
            </div>
            <div class="row row-full"><label>备注</label><input v-model="relativeHistoryForm.remark" type="text" placeholder="可选" /></div>
            <div class="actions">
              <button type="submit" class="btn-save" :disabled="relativeHistorySaving || !activeRelativeId">
                {{ relativeHistorySaving ? '提交中...' : relativeHistoryForm.id ? '更新' : '添加' }}
              </button>
            </div>
          </form>
        </section>
      </div>

      <div v-else-if="activeMenu === 'ai-consult'" class="ai-consult-wrap">
        <div class="ai-chat-container">
          <div class="ai-chat-toolbar">
            <span class="ai-toolbar-title">共 {{ aiHistoryTotal }} 条对话</span>
            <button class="btn-light" @click="handleAiRefresh" :disabled="aiHistoryLoading">
              {{ aiHistoryLoading ? '刷新中...' : '刷新' }}
            </button>
          </div>
          <div class="ai-chat-messages" ref="aiChatRef">
            <div v-if="aiHistoryLoading && aiMessages.length === 0" class="tip" style="text-align:center;padding:40px 0;">加载中...</div>
            <div v-else-if="aiMessages.length === 0" class="ai-empty">
              <div class="ai-empty-icon">💬</div>
              <p>暂无对话记录，输入您的问题开始咨询</p>
            </div>
            <template v-else>
              <div v-if="aiMessages.length < aiHistoryTotal" class="ai-load-more">
                <button class="btn-light" @click="loadAiMoreHistory" :disabled="aiHistoryLoading">
                  {{ aiHistoryLoading ? '加载中...' : '加载更多历史对话' }}
                </button>
              </div>
              <div v-for="msg in aiMessages" :key="msg.id" class="ai-message-group">
                <div class="ai-msg ai-msg-user">
                  <div class="ai-msg-bubble ai-msg-bubble-user">
                    <div class="ai-msg-text">{{ msg.question }}</div>
                    <div class="ai-msg-time">{{ msg.createTime }}</div>
                  </div>
                  <div class="ai-avatar ai-avatar-user">我</div>
                </div>
                <div v-if="msg.answer || msg._pending" class="ai-msg ai-msg-ai">
                  <div class="ai-avatar ai-avatar-ai">AI</div>
                  <div class="ai-msg-bubble ai-msg-bubble-ai">
                    <template v-if="msg._pending && !msg.answer">
                      <div class="ai-typing">
                        <span></span><span></span><span></span>
                      </div>
                    </template>
                    <template v-else>
                      <div class="ai-msg-text" v-html="renderAiAnswer(msg.answer)"></div>
                      <div v-if="msg.content" class="ai-content-toggle">
                        <button class="btn-content-toggle" @click="toggleAiContent(msg.id)">
                          {{ isAiContentExpanded(msg.id) ? '收起详情 ▲' : '查看详情 ▼' }}
                        </button>
                      </div>
                      <div v-if="msg.content && isAiContentExpanded(msg.id)" class="ai-content-detail">
                        <pre>{{ msg.content }}</pre>
                      </div>
                    </template>
                  </div>
                </div>
              </div>
            </template>
          </div>
          <div class="ai-chat-input">
            <div class="ai-input-wrap">
              <textarea
                v-model="aiInputText"
                placeholder="请输入健康咨询问题..."
                rows="1"
                @keydown.enter.exact.prevent="handleAiSend"
                :disabled="aiSending"
              ></textarea>
              <button class="btn-ai-send" @click="handleAiSend" :disabled="aiSending || !aiInputText.trim()">
                <span v-if="aiSending">AI思考中</span>
                <span v-else>发送</span>
              </button>
            </div>
          </div>
        </div>
      </div>

      <div v-else class="placeholder"><p>该模块暂未开发。</p></div>
    </main>
  </div>
</template>

<style scoped>
.layout { display: flex; min-height: 100vh; width: 100%; background: #f4f6f8; }
.sidebar { width: 240px; background: #fff; border-right: 1px solid #e7ebf0; padding: 20px 12px; }
.system-title { font-size: 16px; font-weight: 600; color: #1a1a1a; margin-bottom: 16px; padding: 0 8px; }
.menu { display: flex; flex-direction: column; gap: 6px; }
.menu-item { border: none; background: #f7f9fb; color: #4a5568; text-align: left; padding: 10px 12px; border-radius: 6px; cursor: pointer; font-size: 14px; }
.menu-item.active { background: #e8f2ff; color: #1677ff; font-weight: 500; }
.menu-parent { display: flex; align-items: center; justify-content: space-between; }
.menu-arrow { font-size: 12px; color: #64748b; }
.menu-sub-list { display: flex; flex-direction: column; gap: 6px; margin: 2px 0 4px 14px; padding-left: 10px; border-left: 2px solid #e7ebf0; }
.menu-sub-item { padding-left: 20px; font-size: 13px; }
.content { flex: 1; padding: 20px; }
.content-header { margin-bottom: 12px; display: flex; align-items: center; justify-content: space-between; gap: 10px; }
.content-header h2 { font-size: 20px; color: #1a1a1a; }
.placeholder { background: #fff; border: 1px solid #e7ebf0; border-radius: 8px; min-height: 320px; display: flex; align-items: center; justify-content: center; color: #8c96a3; }
.personal-center, .today-record-wrap, .history-wrap, .diet-record-wrap, .sport-record-wrap, .sleep-record-wrap, .mood-record-wrap, .body-record-wrap, .check-record-wrap, .attachment-wrap, .habit-wrap, .family-wrap { display: flex; flex-direction: column; gap: 12px; }
.card { background: #fff; border: 1px solid #e7ebf0; border-radius: 8px; padding: 16px; }
.card h3 { font-size: 16px; margin-bottom: 10px; }
.section-head { display: flex; align-items: center; justify-content: space-between; gap: 12px; margin-bottom: 10px; }
.section-head h3 { margin-bottom: 0; }
.tip { color: #8c96a3; font-size: 13px; margin-top: 8px; }
.grid { display: grid; grid-template-columns: repeat(3, minmax(180px, 1fr)); gap: 12px; }
.field { background: #f8fafc; border-radius: 6px; padding: 10px; display: flex; flex-direction: column; gap: 4px; }
.field span { color: #8c96a3; font-size: 12px; }
.field strong { color: #1a1a1a; font-size: 14px; word-break: break-all; }
.form { display: grid; grid-template-columns: repeat(2, minmax(220px, 1fr)); gap: 12px 16px; }
.row { display: flex; flex-direction: column; gap: 6px; }
.row-full { grid-column: 1 / -1; }
.row label { color: #4a5568; font-size: 14px; }
.row input, .row select, .mini-form input { height: 38px; border: 1px solid #d9dfe6; border-radius: 6px; padding: 0 10px; font-size: 14px; outline: none; }
.row input:focus, .row select:focus, .mini-form input:focus { border-color: #1677ff; }
.actions { grid-column: 1 / -1; display: flex; gap: 8px; justify-content: flex-end; margin-top: 4px; }
.btn-save, .btn-light, .btn-danger { height: 34px; border: none; border-radius: 6px; padding: 0 14px; cursor: pointer; }
.btn-save { background: #1677ff; color: #fff; }
.btn-light { background: #eef2f6; color: #334155; }
.btn-danger { background: #ffeaea; color: #dc2626; }
.mini-form { display: grid; grid-template-columns: repeat(6, minmax(120px, 1fr)); gap: 8px; margin-bottom: 10px; }
.mini-form .btn-save { width: 100%; }
.table-wrap { overflow-x: auto; }
.table { width: 100%; border-collapse: collapse; }
.table th, .table td { border-bottom: 1px solid #edf2f7; padding: 8px; text-align: left; font-size: 13px; }
.table th { color: #64748b; font-weight: 500; white-space: nowrap; }
.table td { color: #334155; }
.table td .btn-light, .table td .btn-danger { margin-right: 6px; }
.detail-grid { display: grid; grid-template-columns: repeat(3, minmax(180px, 1fr)); gap: 12px; }
@media (max-width: 1024px) {
  .sidebar { width: 190px; }
  .grid { grid-template-columns: repeat(2, minmax(180px, 1fr)); }
  .detail-grid { grid-template-columns: repeat(2, minmax(180px, 1fr)); }
  .mini-form { grid-template-columns: repeat(3, minmax(140px, 1fr)); }
}
@media (max-width: 768px) {
  .layout { flex-direction: column; }
  .sidebar { width: 100%; }
  .form, .mini-form, .grid, .detail-grid { grid-template-columns: 1fr; }
}
.ai-consult-wrap { height: calc(100vh - 100px); }
.ai-chat-container { display: flex; flex-direction: column; height: 100%; background: #fff; border: 1px solid #e7ebf0; border-radius: 8px; overflow: hidden; }
.ai-chat-toolbar { display: flex; align-items: center; justify-content: space-between; padding: 10px 16px; border-bottom: 1px solid #e7ebf0; background: #fafbfc; }
.ai-toolbar-title { font-size: 13px; color: #64748b; }
.ai-chat-messages { flex: 1; overflow-y: auto; padding: 20px; display: flex; flex-direction: column; gap: 6px; }
.ai-empty { display: flex; flex-direction: column; align-items: center; justify-content: center; flex: 1; color: #8c96a3; gap: 12px; }
.ai-empty-icon { font-size: 48px; }
.ai-empty p { font-size: 14px; }
.ai-load-more { text-align: center; padding: 10px 0; }
.ai-message-group { display: flex; flex-direction: column; gap: 8px; }
.ai-msg { display: flex; align-items: flex-start; gap: 10px; }
.ai-msg-user { justify-content: flex-end; }
.ai-msg-ai { justify-content: flex-start; }
.ai-avatar { width: 36px; height: 36px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 13px; font-weight: 600; flex-shrink: 0; }
.ai-avatar-user { background: #1677ff; color: #fff; }
.ai-avatar-ai { background: linear-gradient(135deg, #667eea, #764ba2); color: #fff; }
.ai-msg-bubble { max-width: 70%; padding: 12px 16px; border-radius: 12px; line-height: 1.6; word-break: break-word; }
.ai-msg-bubble-user { background: #1677ff; color: #fff; border-bottom-right-radius: 4px; }
.ai-msg-bubble-ai { background: #f0f4f8; color: #1a1a1a; border-bottom-left-radius: 4px; }
.ai-msg-text { font-size: 14px; }
.ai-msg-time { font-size: 11px; opacity: 0.7; margin-top: 6px; text-align: right; }
.ai-msg-bubble-ai .ai-msg-time { text-align: left; color: #8c96a3; }
.ai-msg-bubble-user .ai-msg-time { color: rgba(255,255,255,0.8); }
.ai-msg-bubble-ai .ai-msg-text :deep(h2) { font-size: 16px; font-weight: 600; margin: 8px 0 4px; }
.ai-msg-bubble-ai .ai-msg-text :deep(h3) { font-size: 15px; font-weight: 600; margin: 6px 0 4px; }
.ai-msg-bubble-ai .ai-msg-text :deep(h4) { font-size: 14px; font-weight: 600; margin: 4px 0 2px; }
.ai-msg-bubble-ai .ai-msg-text :deep(strong) { font-weight: 600; }
.ai-msg-bubble-ai .ai-msg-text :deep(.ai-tag) { display: inline-block; background: #e0e7ff; color: #4338ca; border-radius: 4px; padding: 1px 6px; font-size: 12px; margin: 0 2px; }
.ai-content-toggle { margin-top: 8px; }
.btn-content-toggle { background: none; border: 1px solid #cbd5e1; border-radius: 6px; padding: 4px 12px; cursor: pointer; font-size: 12px; color: #4a5568; transition: all 0.2s; }
.btn-content-toggle:hover { border-color: #1677ff; color: #1677ff; }
.ai-content-detail { margin-top: 8px; background: #fff; border: 1px solid #e2e8f0; border-radius: 6px; overflow: hidden; }
.ai-content-detail pre { margin: 0; padding: 12px; font-size: 12px; line-height: 1.5; white-space: pre-wrap; word-break: break-all; color: #334155; max-height: 300px; overflow-y: auto; }
.ai-typing { display: flex; gap: 4px; padding: 4px 0; align-items: center; }
.ai-typing span { display: inline-block; width: 8px; height: 8px; border-radius: 50%; background: #94a3b8; animation: ai-bounce 1.4s infinite ease-in-out both; }
.ai-typing span:nth-child(1) { animation-delay: -0.32s; }
.ai-typing span:nth-child(2) { animation-delay: -0.16s; }
@keyframes ai-bounce { 0%, 80%, 100% { transform: scale(0); } 40% { transform: scale(1); } }
.ai-chat-input { border-top: 1px solid #e7ebf0; padding: 12px 16px; background: #fff; }
.ai-input-wrap { display: flex; gap: 10px; align-items: flex-end; }
.ai-input-wrap textarea { flex: 1; border: 1px solid #d9dfe6; border-radius: 8px; padding: 10px 14px; font-size: 14px; resize: none; outline: none; min-height: 42px; max-height: 120px; line-height: 1.5; font-family: inherit; }
.ai-input-wrap textarea:focus { border-color: #1677ff; box-shadow: 0 0 0 2px rgba(22,119,255,0.1); }
.btn-ai-send { height: 42px; border: none; border-radius: 8px; padding: 0 20px; cursor: pointer; font-size: 14px; font-weight: 500; background: #1677ff; color: #fff; transition: background 0.2s; white-space: nowrap; }
.btn-ai-send:hover:not(:disabled) { background: #0958d9; }
.btn-ai-send:disabled { background: #a0c4ff; cursor: not-allowed; }
</style>
