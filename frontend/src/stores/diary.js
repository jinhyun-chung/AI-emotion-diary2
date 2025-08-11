import { defineStore } from 'pinia'
import { ref } from 'vue'
import api from '../services/api'

export const useDiaryStore = defineStore('diary', () => {
  const entries = ref([])
  const loading = ref(false)
  const error = ref(null)

  // 일기 목록 조회
  const fetchDiaryEntries = async () => {
    loading.value = true
    error.value = null
    
    try {
      const response = await api.get('/diary')
      entries.value = response.data
    } catch (err) {
      error.value = err.message || '일기 목록을 불러오는데 실패했습니다.'
      console.error('일기 목록 조회 실패:', err)
    } finally {
      loading.value = false
    }
  }

  // 새 일기 생성
  const createDiaryEntry = async (diaryData) => {
    loading.value = true
    error.value = null
    
    try {
      const response = await api.post('/diary', diaryData)
      entries.value.unshift(response.data)
      return response.data
    } catch (err) {
      error.value = err.message || '일기 저장에 실패했습니다.'
      console.error('일기 생성 실패:', err)
      throw err
    } finally {
      loading.value = false
    }
  }

  // 일기 삭제
  const deleteDiaryEntry = async (entryId) => {
    loading.value = true
    error.value = null
    
    try {
      await api.delete(`/diary/${entryId}`)
      entries.value = entries.value.filter(entry => entry.id !== entryId)
    } catch (err) {
      error.value = err.message || '일기 삭제에 실패했습니다.'
      console.error('일기 삭제 실패:', err)
      throw err
    } finally {
      loading.value = false
    }
  }

  // 감정 통계 조회
  const fetchEmotionSummary = async () => {
    loading.value = true
    error.value = null
    
    try {
      const response = await api.get('/diary/emotions/summary')
      return response.data
    } catch (err) {
      error.value = err.message || '감정 통계를 불러오는데 실패했습니다.'
      console.error('감정 통계 조회 실패:', err)
      throw err
    } finally {
      loading.value = false
    }
  }

  return {
    entries,
    loading,
    error,
    fetchDiaryEntries,
    createDiaryEntry,
    deleteDiaryEntry,
    fetchEmotionSummary
  }
})




