import axios from 'axios'

const http = axios.create({
  baseURL: '/api',
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
})

http.interceptors.request.use((config) => {
  const skipAuthUrls = ['/login/personal', '/user/personal/register', '/email/generate']
  const needSkip = skipAuthUrls.some((url) => (config.url || '').includes(url))
  if (needSkip) {
    return config
  }

  const token = localStorage.getItem('token')
  if (token) {
    config.headers = config.headers || {}
    ;(config.headers as any).token = token
  }
  return config
})

http.interceptors.response.use(
  (response) => response.data,
  (error) => {
    return Promise.reject(error)
  },
)

export function sendEmailCode(email: string) {
  return http.post('/email/generate', { email })
}

export function registerPersonalUser(data: {
  personalUser: {
    username: string
    password: string
    phone: string
    email: string
  }
  patient: {
    patientName: string
    patientGender: number
    idCard: string
    birthDate: string
    nation: string
    maritalStatus: number
    education: number
    occupation: string
    address: string
    phoneNumber: string
    emergencyNumber: string
    emergencyContent: string
  }
  invitationCode: string
  mailCode: string
}) {
  return http.post('/user/personal/register', data)
}

export function login(data: { username: string; password: string }) {
  return http.post('/login/personal', data)
}

export function getPersonalUser() {
  return http.get('/user/personal')
}

export function getPatientById(patientId: number) {
  return http.get(`/patient/${patientId}`)
}

export function updatePatient(data: {
  id: number
  patientName: string
  patientGender: number
  idCard: string
  birthDate: string
  nation: string
  maritalStatus: number
  education: number
  occupation: string
  address: string
  phoneNumber: string
  emergencyNumber: string
  emergencyContent: string
}) {
  return http.put('/patient', data)
}

export function getTodayDailyRecord() {
  return http.get('/patient/daily/today')
}

export function addDailyRecord(data: { patientId: number; recordDate: string; remark?: string }) {
  return http.post('/patient/daily', data)
}

export function updateDailyRecord(data: { id: number; recordDate: string; remark?: string }) {
  return http.put('/patient/daily', data)
}

export function listDailyBody(healthRecordId: number) {
  return http.get('/patient/daily/body', { params: { healthRecordId } })
}

export function addDailyBody(data: {
  healthRecordId: number
  height?: number
  weight?: number
  waist?: number
  temperature?: number
}) {
  return http.post('/patient/daily/body', data)
}

export function updateDailyBody(data: {
  id: number
  height?: number
  weight?: number
  waist?: number
  temperature?: number
}) {
  return http.put('/patient/daily/body', data)
}

export function deleteDailyBody(id: number) {
  return http.delete(`/patient/daily/body/${id}`)
}

export function listDailyBodyHistory(data: { page: number; pageSize: number }) {
  return http.post('/patient/daily/body/history', data)
}

export function listDailyDiet(healthRecordId: number) {
  return http.get('/patient/daily/diet', { params: { healthRecordId } })
}

export function addDailyDiet(data: { healthRecordId: number; content: string; mealTime?: string }) {
  return http.post('/patient/daily/diet', data)
}

export function updateDailyDiet(data: { id: number; content: string; mealTime?: string }) {
  return http.put('/patient/daily/diet', data)
}

export function deleteDailyDiet(id: number) {
  return http.delete(`/patient/daily/diet/${id}`)
}

export function listDailyDietHistory(data: { page: number; pageSize: number }) {
  return http.post('/patient/daily/diet/history', data)
}

export function listDailyExercise(healthRecordId: number) {
  return http.get('/patient/daily/exercise', { params: { healthRecordId } })
}

export function addDailyExercise(data: {
  healthRecordId: number
  exerciseType: string
  durationMinutes: number
  intensity: number
  description?: string
  exerciseTime?: string
}) {
  return http.post('/patient/daily/exercise', data)
}

export function updateDailyExercise(data: {
  id: number
  exerciseType: string
  durationMinutes: number
  intensity: number
  description?: string
  exerciseTime?: string
}) {
  return http.put('/patient/daily/exercise', data)
}

export function deleteDailyExercise(id: number) {
  return http.delete(`/patient/daily/exercise/${id}`)
}

export function listDailySleep(healthRecordId: number) {
  return http.get('/patient/daily/sleep', { params: { healthRecordId } })
}

export function addDailySleep(data: {
  healthRecordId: number
  sleepStart: string
  sleepEnd: string
  quality: number
  durationHours?: number
  awakeCount: number
  otherContent?: string
}) {
  return http.post('/patient/daily/sleep', data)
}

export function updateDailySleep(data: {
  id: number
  sleepStart: string
  sleepEnd: string
  quality: number
  durationHours?: number
  awakeCount: number
  otherContent?: string
}) {
  return http.put('/patient/daily/sleep', data)
}

export function deleteDailySleep(id: number) {
  return http.delete(`/patient/daily/sleep/${id}`)
}

export function listDailyMood(healthRecordId: number) {
  return http.get('/patient/daily/mood', { params: { healthRecordId } })
}

export function addDailyMood(data: {
  healthRecordId: number
  score: number
  description?: string
  descriptionTime?: string
}) {
  return http.post('/patient/daily/mood', data)
}

export function updateDailyMood(data: {
  id: number
  score: number
  description?: string
  descriptionTime?: string
}) {
  return http.put('/patient/daily/mood', data)
}

export function deleteDailyMood(id: number) {
  return http.delete(`/patient/daily/mood/${id}`)
}

export function listDailyExerciseHistory(data: { page: number; pageSize: number }) {
  return http.post('/patient/daily/exercise/history', data)
}

export function listDailySleepHistory(data: { page: number; pageSize: number }) {
  return http.post('/patient/daily/sleep/history', data)
}

export function listDailyMoodHistory(data: { page: number; pageSize: number }) {
  return http.post('/patient/daily/mood/history', data)
}

export function listPatientHistory(patientId: number) {
  return http.get('/patient/history', { params: { patientId } })
}

export function getPatientHistoryById(id: number) {
  return http.get(`/patient/history/${id}`)
}

export function addPatientHistory(data: {
  patientId: number
  diseaseName: string
  diseaseType: number
  isHereditary: number
  diagnosisDate?: string
  onsetAge: number
  treatmentStatus: number
  isMedicating: number
  medicationDetail?: string
  diagnosisHospital?: string
  diagnosisDoctor?: string
  medicalRecordNo?: string
  severity: number
  remark?: string
}) {
  return http.post('/patient/history', data)
}

export function updatePatientHistory(data: {
  id: number
  diseaseName: string
  diseaseType: number
  isHereditary: number
  diagnosisDate?: string
  onsetAge: number
  treatmentStatus: number
  isMedicating: number
  medicationDetail?: string
  diagnosisHospital?: string
  diagnosisDoctor?: string
  medicalRecordNo?: string
  severity: number
  remark?: string
}) {
  return http.put('/patient/history', data)
}

export function deletePatientHistory(id: number) {
  return http.delete(`/patient/history/${id}`)
}

export function listPatientMedical(patientId: number) {
  return http.get('/patient/medical', { params: { patientId } })
}

export function addPatientMedical(data: {
  patientId: number
  heartRate?: number
  respiratoryRate?: number
  bloodPressureSys?: number
  bloodPressureDia?: number
  lungCapacity?: number
  bodyFatPercentage?: number
  measureDate: string
  measureTime?: string
  measurePosition?: string
  deviceType?: string
  remark?: string
}) {
  return http.post('/patient/medical', data)
}

export function updatePatientMedical(data: {
  id: number
  heartRate?: number
  respiratoryRate?: number
  bloodPressureSys?: number
  bloodPressureDia?: number
  lungCapacity?: number
  bodyFatPercentage?: number
  measureDate: string
  measureTime?: string
  measurePosition?: string
  deviceType?: string
  remark?: string
}) {
  return http.put('/patient/medical', data)
}

export function deletePatientMedical(id: number) {
  return http.delete(`/patient/medical/${id}`)
}

export function listPatientAttachment(patientId: number) {
  return http.get('/patient/attachment', { params: { patientId } })
}

export function addPatientAttachment(data: {
  patientId: number
  file: File
  content?: string
  attachmentDate?: string
}) {
  const formData = new FormData()
  formData.append('patientId', String(data.patientId))
  formData.append('file', data.file)
  if (data.content) formData.append('content', data.content)
  if (data.attachmentDate) formData.append('attachmentDate', data.attachmentDate)
  return http.post('/patient/attachment', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  })
}

export function deletePatientAttachment(id: number) {
  return http.delete(`/patient/attachment/${id}`)
}

export function listPatientHabit(patientId: number) {
  return http.get('/patient/habit', { params: { patientId } })
}

export function getHabitTypes(isActive = 1) {
  return http.get('/habit', { params: { isActive } })
}

export function addPatientHabit(data: {
  patientId: number
  habitTypeId: number
  status: number
  startAge: number
  durationYears?: number
  frequency: number
  quantityDesc?: number
  quitYears?: number
  remark?: string
}) {
  return http.post('/patient/habit', data)
}

export function updatePatientHabit(data: {
  id: number
  status: number
  startAge: number
  durationYears?: number
  frequency: number
  quantityDesc?: number
  quitYears?: number
  remark?: string
}) {
  return http.put('/patient/habit', data)
}

export function listPatientRelative(patientId: number) {
  return http.get('/patient/relative', { params: { patientId } })
}

export function addPatientRelative(data: {
  patientId: number
  relationship: number
  patientName: string
  birthDate: string
}) {
  return http.post('/patient/relative', data)
}

export function updatePatientRelative(data: {
  id: number
  relationship: number
  patientName: string
  birthDate: string
}) {
  return http.put('/patient/relative', data)
}

export function listPatientRelativeHistory(relativeId: number) {
  return http.get('/patient/relative/history', { params: { relativeId } })
}

export function addPatientRelativeHistory(data: {
  relativeId: number
  diseaseName: string
  diseaseType: number
  isHereditary: number
  onsetAge: number
  treatmentStatus: number
  severity: number
  acquisitionMethod: number
  remark?: string
}) {
  return http.post('/patient/relative/history', data)
}

export function updatePatientRelativeHistory(data: {
  id: number
  diseaseName: string
  diseaseType: number
  isHereditary: number
  onsetAge: number
  treatmentStatus: number
  severity: number
  acquisitionMethod: number
  remark?: string
}) {
  return http.put('/patient/relative/history', data)
}

export function deletePatientRelativeHistory(id: number) {
  return http.delete(`/patient/relative/history/${id}`)
}

export function dialogFilter(data: { personasId: number; page: number; pageSize: number }) {
  return http.post('/dialog/filter', data)
}

export function dialogSend(data: { personasId: number; question: string }) {
  return http.post('/dialog/send', data)
}

export default http
