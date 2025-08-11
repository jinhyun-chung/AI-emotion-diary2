<template>
  <div class="px-4 sm:px-6 lg:px-8">
    <div class="max-w-4xl mx-auto">
      <h1 class="text-3xl font-bold text-gray-900 mb-8">오늘의 일기</h1>
      
      <!-- 일기 작성 폼 -->
      <div class="card mb-8">
        <form @submit.prevent="submitDiary">
          <div class="mb-6">
            <label for="diary-content" class="block text-sm font-medium text-gray-700 mb-2">
              오늘 하루는 어땠나요?
            </label>
            <textarea
              id="diary-content"
              v-model="diaryContent"
              rows="8"
              class="input-field resize-none"
              placeholder="오늘 있었던 일, 느낀 감정, 생각 등을 자유롭게 작성해주세요..."
              :disabled="isSubmitting"
            ></textarea>
          </div>
          
          <div class="flex justify-end">
            <button
              type="submit"
              class="btn-primary"
              :disabled="isSubmitting || !diaryContent.trim()"
            >
              <span v-if="isSubmitting" class="flex items-center">
                <svg class="animate-spin -ml-1 mr-3 h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                  <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                  <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                </svg>
                분석 중...
              </span>
              <span v-else>일기 저장하기</span>
            </button>
          </div>
        </form>
      </div>

      <!-- 분석 결과 -->
      <div v-if="analysisResult" class="card">
        <h2 class="text-2xl font-bold text-gray-900 mb-6">감정 분석 결과</h2>
        
        <div class="grid md:grid-cols-2 gap-8">
          <!-- 감정 정보 -->
          <div>
            <h3 class="text-lg font-semibold text-gray-900 mb-4">감정 상태</h3>
            <div class="space-y-4">
              <div class="flex items-center justify-between">
                <span class="text-gray-600">주요 감정:</span>
                <span class="font-medium text-gray-900">{{ analysisResult.emotion_label }}</span>
              </div>
              <div class="flex items-center justify-between">
                <span class="text-gray-600">감정 점수:</span>
                <span class="font-medium text-gray-900">{{ analysisResult.emotion_score }}/10</span>
              </div>
              <div class="flex items-center justify-between">
                <span class="text-gray-600">신뢰도:</span>
                <span class="font-medium text-gray-900">{{ (analysisResult.emotion_confidence * 100).toFixed(1) }}%</span>
              </div>
            </div>
            
            <!-- 감정 점수 시각화 -->
            <div class="mt-6">
              <div class="flex items-center justify-between mb-2">
                <span class="text-sm text-gray-600">감정 강도</span>
                <span class="text-sm font-medium text-gray-900">{{ analysisResult.emotion_score }}/10</span>
              </div>
              <div class="w-full bg-gray-200 rounded-full h-2">
                <div 
                  class="bg-gradient-to-r from-red-500 via-yellow-500 to-green-500 h-2 rounded-full transition-all duration-500"
                  :style="{ width: `${(analysisResult.emotion_score / 10) * 100}%` }"
                ></div>
              </div>
            </div>
          </div>

          <!-- 감정 이미지 -->
          <div>
            <h3 class="text-lg font-semibold text-gray-900 mb-4">감정 이미지</h3>
            <div v-if="analysisResult.image_url" class="aspect-square rounded-lg overflow-hidden">
              <img 
                :src="analysisResult.image_url" 
                alt="감정 이미지" 
                class="w-full h-full object-cover"
              >
            </div>
            <div v-else class="aspect-square bg-gray-100 rounded-lg flex items-center justify-center">
              <p class="text-gray-500">이미지 생성 중...</p>
            </div>
          </div>
        </div>
      </div>

      <!-- 최근 일기 목록 -->
      <div class="card mt-8">
        <h2 class="text-2xl font-bold text-gray-900 mb-6">최근 일기</h2>
        <div v-if="recentEntries.length === 0" class="text-center py-8">
          <p class="text-gray-500">아직 작성된 일기가 없습니다.</p>
        </div>
        <div v-else class="space-y-4">
          <div 
            v-for="entry in recentEntries" 
            :key="entry.id" 
            class="border border-gray-200 rounded-lg p-4 hover:bg-gray-50 transition-colors"
          >
            <div class="flex justify-between items-start">
              <div class="flex-1">
                <p class="text-gray-900 mb-2">{{ entry.content.substring(0, 150) }}...</p>
                <div class="flex items-center space-x-4 text-sm text-gray-500">
                  <span>{{ formatDate(entry.date) }}</span>
                  <span v-if="entry.emotion_label" class="px-2 py-1 bg-gray-100 rounded-full">
                    {{ entry.emotion_label }}
                  </span>
                </div>
              </div>
              <div v-if="entry.image_url" class="ml-4">
                <img :src="entry.image_url" alt="감정 이미지" class="w-16 h-16 object-cover rounded-lg">
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { useDiaryStore } from '../stores/diary'

export default {
  name: 'Diary',
  setup() {
    const diaryStore = useDiaryStore()
    const diaryContent = ref('')
    const isSubmitting = ref(false)
    const analysisResult = ref(null)
    const recentEntries = ref([])

    const formatDate = (dateString) => {
      return new Date(dateString).toLocaleDateString('ko-KR', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
      })
    }

    const submitDiary = async () => {
      if (!diaryContent.value.trim()) return

      isSubmitting.value = true
      try {
        const result = await diaryStore.createDiaryEntry({
          content: diaryContent.value
        })
        analysisResult.value = result
        diaryContent.value = ''
        
        // 최근 일기 목록 새로고침
        await diaryStore.fetchDiaryEntries()
        recentEntries.value = diaryStore.entries.slice(0, 3)
        
        // 성공 메시지
        alert('일기가 성공적으로 저장되었습니다!')
      } catch (error) {
        console.error('일기 저장에 실패했습니다:', error)
        alert('일기 저장에 실패했습니다. 다시 시도해주세요.')
      } finally {
        isSubmitting.value = false
      }
    }

    onMounted(async () => {
      try {
        await diaryStore.fetchDiaryEntries()
        recentEntries.value = diaryStore.entries.slice(0, 3)
      } catch (error) {
        console.error('일기 목록을 불러오는데 실패했습니다:', error)
      }
    })

    return {
      diaryContent,
      isSubmitting,
      analysisResult,
      recentEntries,
      formatDate,
      submitDiary
    }
  }
}
</script>




