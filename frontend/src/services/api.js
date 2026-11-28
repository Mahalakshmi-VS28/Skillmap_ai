import axios from 'axios';

const API_BASE = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE,
  headers: { 'Content-Type': 'application/json' },
});

// Attach token to every request
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Handle 401 globally
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token');
      localStorage.removeItem('user');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// ---- Auth ----
export const authAPI = {
  register: (data) => api.post('/api/auth/register', data),
  login: (data) => api.post('/api/auth/login/json', data),
  getMe: () => api.get('/api/auth/me'),
};

// ---- Profile ----
export const profileAPI = {
  get: () => api.get('/api/profile/me'),
  createOrUpdate: (data) => api.post('/api/profile/me', data),
  getSkillsList: () => api.get('/api/profile/skills-list'),
  getCareersList: () => api.get('/api/profile/careers-list'),
};

// ---- Assessment ----
export const assessmentAPI = {
  getQuestions: (skillName) => api.get(`/api/assessment/questions/${encodeURIComponent(skillName)}`),
  submit: (data) => api.post('/api/assessment/submit', data),
  getResults: () => api.get('/api/assessment/results'),
  getSkillResult: (skillName) => api.get(`/api/assessment/results/${encodeURIComponent(skillName)}`),
};

// ---- Analysis ----
export const analysisAPI = {
  getSkillGap: () => api.get('/api/analysis/skill-gap'),
  getCareerRecs: () => api.get('/api/analysis/career-recommendations'),
  getProjects: () => api.get('/api/analysis/projects'),
  getSummary: () => api.get('/api/analysis/summary'),
};

// ---- Roadmap ----
export const roadmapAPI = {
  generate: () => api.get('/api/roadmap/generate'),
  getTasks: () => api.get('/api/roadmap/tasks'),
  updateTask: (taskId, data) => api.patch(`/api/roadmap/tasks/${taskId}`, data),
  getProgress: () => api.get('/api/roadmap/progress'),
};

// ---- Dashboard ----
export const dashboardAPI = {
  getStats: () => api.get('/api/dashboard/stats'),
};

export default api;
