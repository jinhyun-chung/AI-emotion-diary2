<template>
  <div class="px-4 sm:px-6 lg:px-8">
    <!-- 히어로 섹션 -->
    <div class="text-center py-12">
      <h1 class="text-4xl font-bold text-gray-900 mb-4">
        AI와 함께하는 감성 일기장
      </h1>
      <p class="text-xl text-gray-600 mb-8 max-w-2xl mx-auto">
        당신의 일기를 AI가 분석하여 감정 상태를 파악하고, 
        아름다운 시각화로 표현해드립니다.
      </p>
      <router-link 
        to="/diary" 
        class="btn-primary text-lg px-8 py-3 inline-block"
      >
        일기 작성하기
      </router-link>
    </div>

    <!-- 기능 소개 -->
    <div class="grid md:grid-cols-3 gap-8 mb-12">
      <div class="card text-center">
        <div class="w-12 h-12 bg-primary-100 rounded-lg flex items-center justify-center mx-auto mb-4">
          <svg class="w-6 h-6 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path>
          </svg>
        </div>
        <h3 class="text-lg font-semibold text-gray-900 mb-2">일기 작성</h3>
        <p class="text-gray-600">자유롭게 하루의 이야기를 작성하세요.</p>
      </div>

      <div class="card text-center">
        <div class="w-12 h-12 bg-emotion-calm rounded-lg flex items-center justify-center mx-auto mb-4">
          <svg class="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9.663 17h4.673M12 3v1m6.364 1.636l-.707.707M21 12h-1M4 12H3m3.343-5.657l-.707-.707m2.828 9.9a5 5 0 117.072 0l-.548.547A3.374 3.374 0 0014 18.469V19a2 2 0 11-4 0v-.531c0-.895-.356-1.754-.988-2.386l-.548-.547z"></path>
          </svg>
        </div>
        <h3 class="text-lg font-semibold text-gray-900 mb-2">감정 분석</h3>
        <p class="text-gray-600">AI가 일기 내용을 분석하여 감정 상태를 파악합니다.</p>
      </div>

      <div class="card text-center">
        <div class="w-12 h-12 bg-emotion-excited rounded-lg flex items-center justify-center mx-auto mb-4">
          <svg class="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M7 12l3-3 3 3 4-4M8 21l4-4 4 4M3 4h18M4 4h16v12a1 1 0 01-1 1H5a1 1 0 01-1-1V4z"></path>
          </svg>
        </div>
        <h3 class="text-lg font-semibold text-gray-900 mb-2">시각화</h3>
        <p class="text-gray-600">감정 변화를 그래프와 이미지로 시각화합니다.</p>
      </div>
    </div>

    <!-- 최근 일기 목록 -->
    <div class="card">
      <h2 class="text-2xl font-bold text-gray-900 mb-6">최근 일기</h2>
      <div v-if="recentEntries.length === 0" class="text-center py-8">
        <p class="text-gray-500 mb-4">아직 작성된 일기가 없습니다.</p>
        <router-link to="/diary" class="btn-primary">
          첫 번째 일기 작성하기
        </router-link>
      </div>
      <div v-else class="space-y-4">
        <div 
          v-for="entry in recentEntries" 
          :key="entry.id" 
          class="border border-gray-200 rounded-lg p-4 hover:bg-gray-50 transition-colors"
        >
          <div class="flex justify-between items-start">
            <div class="flex-1">
              <p class="text-gray-900 mb-2">{{ entry.content.substring(0, 100) }}...</p>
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
</template>

<script>
import { ref, onMounted } from 'vue'
import { useDiaryStore } from '../stores/diary'

export default {
  name: 'Home',
  setup() {
    const diaryStore = useDiaryStore()
    const recentEntries = ref([])

    const formatDate = (dateString) => {
      return new Date(dateString).toLocaleDateString('ko-KR', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
      })
    }

    onMounted(async () => {
      try {
        await diaryStore.fetchDiaryEntries()
        recentEntries.value = diaryStore.entries.slice(0, 5)
      } catch (error) {
        console.error('일기 목록을 불러오는데 실패했습니다:', error)
      }
    })

    return {
      recentEntries,
      formatDate
    }
  }
}
</script>




