const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

export const authAPI = {
  async signup(data: { email: string; password: string; full_name: string }) {
    const response = await fetch(`${API_URL}/api/auth/signup`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(data),
    });
    if (!response.ok) {
      throw new Error(`Signup failed: ${response.statusText}`);
    }
    return response.json();
  },

  async login(email: string, password: string) {
    const response = await fetch(`${API_URL}/api/auth/login`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/x-www-form-urlencoded',
      },
      body: new URLSearchParams({ username: email, password }),
    });
    if (!response.ok) {
      throw new Error(`Login failed: ${response.statusText}`);
    }
    return response.json();
  },

  async getCurrentUser() {
    const token = localStorage.getItem('token');
    const response = await fetch(`${API_URL}/api/auth/me`, {
      method: 'GET',
      headers: {
        'Authorization': `Bearer ${token}`,
      },
    });
    if (!response.ok) {
      throw new Error(`Failed to get user: ${response.statusText}`);
    }
    return response.json();
  },
};

export const quizAPI = {
  async getOnboardingQuiz() {
    const token = localStorage.getItem('token');
    const response = await fetch(`${API_URL}/api/quiz/onboarding`, {
      method: 'GET',
      headers: {
        'Authorization': `Bearer ${token}`,
      },
    });
    if (!response.ok) {
      throw new Error(`Failed to load quiz: ${response.statusText}`);
    }
    return response.json();
  },

  async submitOnboardingQuiz(answers: { question_id: number; selected_answer: string }[]) {
    const token = localStorage.getItem('token');
    const response = await fetch(`${API_URL}/api/quiz/onboarding/submit`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`,
      },
      body: JSON.stringify({
        quiz_type: 'onboarding',
        level: 0,
        module: null,
        answers,
      }),
    });
    if (!response.ok) {
      throw new Error(`Failed to submit quiz: ${response.statusText}`);
    }
    return response.json();
  },

  async getModuleQuiz(level: number, module: number) {
    const token = localStorage.getItem('token');
    const response = await fetch(`${API_URL}/api/quiz/module/${level}/${module}`, {
      method: 'GET',
      headers: {
        'Authorization': `Bearer ${token}`,
      },
    });
    if (!response.ok) {
      let detail = '';
      try {
        const errorData = await response.json();
        detail = errorData?.detail || '';
      } catch {}
      throw new Error(detail || `Failed to load module quiz: ${response.statusText}`);
    }
    return response.json();
  },

  async submitModuleQuiz(level: number, module: number, answers: { question_id: number; selected_answer: string }[]) {
    const token = localStorage.getItem('token');
    const response = await fetch(`${API_URL}/api/quiz/module/${level}/${module}/submit`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`,
      },
      body: JSON.stringify({
        quiz_type: 'module',
        level,
        module,
        answers,
      }),
    });
    if (!response.ok) {
      let detail = '';
      try {
        const errorData = await response.json();
        detail = errorData?.detail || '';
      } catch {}
      throw new Error(detail || `Failed to submit module quiz: ${response.statusText}`);
    }
    return response.json();
  },
};

export const dashboardAPI = {
  async getStats() {
    const token = localStorage.getItem('token');
    const response = await fetch(`${API_URL}/api/dashboard`, {
      method: 'GET',
      headers: {
        'Authorization': `Bearer ${token}`,
      },
    });
    if (!response.ok) {
      throw new Error(`Failed to get dashboard stats: ${response.statusText}`);
    }
    return response.json();
  },
};

export const contentAPI = {
  async getLevels() {
    const token = localStorage.getItem('token');
    const response = await fetch(`${API_URL}/api/levels`, {
      method: 'GET',
      headers: {
        'Authorization': `Bearer ${token}`,
      },
    });
    if (!response.ok) {
      throw new Error(`Failed to get levels: ${response.statusText}`);
    }
    return response.json();
  },

  async getLesson(level: number, module: number, lesson: number) {
    const token = localStorage.getItem('token');
    const response = await fetch(`${API_URL}/api/lessons/${level}/${module}/${lesson}`, {
      method: 'GET',
      headers: {
        'Authorization': `Bearer ${token}`,
      },
    });
    if (!response.ok) {
      throw new Error(`Failed to get lesson: ${response.statusText}`);
    }
    return response.json();
  },

  async markLessonComplete(level: number, module: number, lesson: number) {
    const token = localStorage.getItem('token');
    const response = await fetch(`${API_URL}/api/lessons/${level}/${module}/${lesson}/complete`, {
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${token}`,
      },
    });
    if (!response.ok) {
      throw new Error(`Failed to mark lesson complete: ${response.statusText}`);
    }
    return response.json();
  },
};

export const profileAPI = {
  async getProfile() {
    const token = localStorage.getItem('token');
    const response = await fetch(`${API_URL}/api/profile`, {
      method: 'GET',
      headers: {
        'Authorization': `Bearer ${token}`,
      },
    });
    if (!response.ok) {
      throw new Error(`Failed to get profile: ${response.statusText}`);
    }
    return response.json();
  },
};

export const topicAPI = {
  async getAvailableTopics() {
    const token = localStorage.getItem('token');
    const response = await fetch(`${API_URL}/api/topics/available`, {
      method: 'GET',
      headers: {
        'Authorization': `Bearer ${token}`,
      },
    });
    if (!response.ok) {
      throw new Error(`Failed to get topics: ${response.statusText}`);
    }
    return response.json();
  },

  async selectTopic(preferredTopic: string) {
    const token = localStorage.getItem('token');
    const response = await fetch(`${API_URL}/api/topics/select`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`,
      },
      body: JSON.stringify({ preferred_topic: preferredTopic }),
    });
    if (!response.ok) {
      throw new Error(`Failed to select topic: ${response.statusText}`);
    }
    return response.json();
  },
};
