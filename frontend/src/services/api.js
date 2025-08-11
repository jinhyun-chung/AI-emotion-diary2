import axios from 'axios'

const api = axios.create({
  baseURL: '/api/v1',
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
})

// 요청 인터셉터
api.interceptors.request.use(
  (config) => {
    // 요청 전에 수행할 작업
    console.log('API 요청:', config.method?.toUpperCase(), config.url)
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// 응답 인터셉터
api.interceptors.response.use(
  (response) => {
    // 응답 데이터를 가공
    return response
  },
  (error) => {
    // 응답 에러 처리
    console.error('API 에러:', error.response?.status, error.response?.data)
    
    if (error.response?.status === 500) {
      console.error('서버 내부 오류가 발생했습니다.')
    } else if (error.response?.status === 404) {
      console.error('요청한 리소스를 찾을 수 없습니다.')
    } else if (error.response?.status === 401) {
      console.error('인증이 필요합니다.')
    }
    
    return Promise.reject(error)
  }
)

export default api




