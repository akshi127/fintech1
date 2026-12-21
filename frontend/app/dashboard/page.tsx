'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import {
  TrendingUp,
  BookOpen,
  Award,
  Target,
  BarChart3,
  LogOut,
  Loader,
  TrendingDown,
  Lock,
  CheckCircle,
} from 'lucide-react';
import { dashboardAPI, contentAPI, authAPI } from '@/lib/api';
import { formatPercentage } from '@/lib/utils';
import ChatbotWidget from '@/components/ChatbotWidget';

export default function DashboardPage() {
  const router = useRouter();
  const [stats, setStats] = useState<any>(null);
  const [levels, setLevels] = useState<any[]>([]);
  const [user, setUser] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadDashboard();
  }, []);

  const loadDashboard = async () => {
    try {
      const [statsRes, levelsRes, userRes] = await Promise.all([
        dashboardAPI.getStats(),
        contentAPI.getLevels(),
        authAPI.getCurrentUser(),
      ]);

      setStats(statsRes);
      setLevels(levelsRes);
      setUser(userRes);
    } catch (error) {
      console.error('Failed to load dashboard:', error);
      router.push('/login');
    } finally {
      setLoading(false);
    }
  };

  const handleLogout = () => {
    localStorage.removeItem('token');
    router.push('/');
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <Loader className="h-8 w-8 text-primary-600 animate-spin" />
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow-sm sticky top-0 z-40">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center space-x-2">
              <TrendingUp className="h-8 w-8 text-primary-600" />
              <span className="text-2xl font-bold bg-gradient-to-r from-primary-600 to-purple-600 bg-clip-text text-transparent">
                FinTech Academy
              </span>
            </div>
            <div className="flex items-center gap-4">
              <span className="text-gray-700">Welcome, {user?.full_name || user?.email}</span>
              <button
                onClick={handleLogout}
                className="flex items-center gap-2 px-4 py-2 text-gray-700 hover:text-red-600 transition"
              >
                <LogOut className="h-5 w-5" />
                Logout
              </button>
            </div>
          </div>
        </div>
      </header>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Stats Overview */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
          <StatCard
            icon={<Target className="h-6 w-6" />}
            title="Current Level"
            value={`Level ${stats?.current_level || 1}`}
            color="blue"
          />
          <StatCard
            icon={<BookOpen className="h-6 w-6" />}
            title="Lessons Completed"
            value={stats?.total_lessons_completed || 0}
            color="green"
          />
          <StatCard
            icon={<Award className="h-6 w-6" />}
            title="Quizzes Taken"
            value={stats?.total_quizzes_taken || 0}
            color="purple"
          />
          <StatCard
            icon={<BarChart3 className="h-6 w-6" />}
            title="Overall Progress"
            value={formatPercentage(stats?.overall_progress || 0)}
            color="orange"
          />
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Main Content */}
          <div className="lg:col-span-2 space-y-6">
            {/* Progress Bar */}
            <div className="bg-white rounded-xl shadow-md p-6">
              <h2 className="text-xl font-bold text-gray-900 mb-4">Your Learning Journey</h2>
              <div className="mb-2 flex justify-between text-sm">
                <span className="text-gray-600">Overall Progress</span>
                <span className="font-semibold text-primary-600">
                  {formatPercentage(stats?.overall_progress || 0)}
                </span>
              </div>
              <div className="h-4 bg-gray-200 rounded-full overflow-hidden">
                <div
                  className="h-full bg-gradient-to-r from-primary-500 to-purple-500 transition-all duration-500"
                  style={{ width: `${stats?.overall_progress || 0}%` }}
                />
              </div>
            </div>

            {/* AI Insights */}
            <div className="bg-gradient-to-r from-blue-500 to-purple-500 rounded-xl shadow-md p-6 text-white">
              <h2 className="text-xl font-bold mb-3 flex items-center gap-2">
                <TrendingUp className="h-6 w-6" />
                AI Insights
              </h2>
              <p className="text-white/90">{stats?.ai_insights || 'No insights available'}</p>
            </div>

            {/* Levels and Modules */}
            <div className="bg-white rounded-xl shadow-md p-6">
              <h2 className="text-xl font-bold text-gray-900 mb-6">Learning Levels</h2>
              <div className="space-y-6">
                {levels.length > 0 ? (
                  levels.map((level) => (
                    <LevelCard key={level.level} level={level} router={router} />
                  ))
                ) : (
                  <p className="text-gray-500 text-center py-8">No levels available</p>
                )}
              </div>
            </div>

            {/* Recent Quiz Scores */}
            {stats?.recent_quiz_scores && stats.recent_quiz_scores.length > 0 && (
              <div className="bg-white rounded-xl shadow-md p-6">
                <h2 className="text-xl font-bold text-gray-900 mb-4">Recent Quiz Scores</h2>
                <div className="space-y-3">
                  {stats.recent_quiz_scores.map((quiz: any, idx: number) => (
                    <div
                      key={idx}
                      className="flex items-center justify-between p-3 bg-gray-50 rounded-lg"
                    >
                      <div>
                        <p className="font-medium text-gray-900">
                          {quiz.quiz_type === 'onboarding'
                            ? 'Onboarding Quiz'
                            : `Level ${quiz.level} - Module ${quiz.module}`}
                        </p>
                        <p className="text-sm text-gray-600">
                          {new Date(quiz.date).toLocaleDateString()}
                        </p>
                      </div>
                      <div className="flex items-center gap-2">
                        <span
                          className={`text-lg font-bold ${
                            quiz.passed ? 'text-green-600' : 'text-orange-600'
                          }`}
                        >
                          {Math.round(quiz.score)}%
                        </span>
                        {quiz.passed ? (
                          <CheckCircle className="h-5 w-5 text-green-600" />
                        ) : (
                          <TrendingDown className="h-5 w-5 text-orange-600" />
                        )}
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>

          {/* Sidebar */}
          <div className="space-y-6">
            {/* Strengths */}
            <div className="bg-white rounded-xl shadow-md p-6">
              <h3 className="text-lg font-bold text-gray-900 mb-4 flex items-center gap-2">
                <Award className="h-5 w-5 text-green-600" />
                Your Strengths
              </h3>
              {stats.strengths.length > 0 ? (
                <div className="space-y-2">
                  {stats.strengths.map((strength: string, idx: number) => (
                    <div key={idx} className="flex items-center gap-2">
                      <div className="w-2 h-2 bg-green-500 rounded-full" />
                      <span className="text-sm text-gray-700">{strength}</span>
                    </div>
                  ))}
                </div>
              ) : (
                <p className="text-sm text-gray-600">Keep learning to build your strengths!</p>
              )}
            </div>

            {/* Focus Areas */}
            <div className="bg-white rounded-xl shadow-md p-6">
              <h3 className="text-lg font-bold text-gray-900 mb-4 flex items-center gap-2">
                <Target className="h-5 w-5 text-orange-600" />
                Focus Areas
              </h3>
              {stats.weaknesses.length > 0 ? (
                <div className="space-y-2">
                  {stats.weaknesses.map((weakness: string, idx: number) => (
                    <div key={idx} className="flex items-center gap-2">
                      <div className="w-2 h-2 bg-orange-500 rounded-full" />
                      <span className="text-sm text-gray-700">{weakness}</span>
                    </div>
                  ))}
                </div>
              ) : (
                <p className="text-sm text-gray-600">Great job! No weak areas identified.</p>
              )}
            </div>

            {/* Topic Mastery */}
            <div className="bg-white rounded-xl shadow-md p-6">
              <h3 className="text-lg font-bold text-gray-900 mb-4">Topic Mastery</h3>
              <div className="space-y-3">
                {Object.entries(stats.topic_mastery)
                  .slice(0, 5)
                  .map(([topic, score]: [string, any]) => (
                    <div key={topic}>
                      <div className="flex justify-between text-sm mb-1">
                        <span className="text-gray-700 truncate">{topic}</span>
                        <span className="font-semibold text-primary-600">
                          {Math.round(score)}%
                        </span>
                      </div>
                      <div className="h-2 bg-gray-200 rounded-full overflow-hidden">
                        <div
                          className="h-full bg-primary-500 transition-all"
                          style={{ width: `${score}%` }}
                        />
                      </div>
                    </div>
                  ))}
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Chatbot Widget */}
      <ChatbotWidget 
        level={stats?.current_level}
        module={stats?.current_module}
      />
    </div>
  );
}

function StatCard({ icon, title, value, color }: any) {
  const colorClasses = {
    blue: 'bg-blue-100 text-blue-600',
    green: 'bg-green-100 text-green-600',
    purple: 'bg-purple-100 text-purple-600',
    orange: 'bg-orange-100 text-orange-600',
  };

  return (
    <div className="bg-white rounded-xl shadow-md p-6">
      <div className={`inline-flex p-3 rounded-lg ${colorClasses[color as keyof typeof colorClasses]} mb-3`}>
        {icon}
      </div>
      <p className="text-sm text-gray-600 mb-1">{title}</p>
      <p className="text-2xl font-bold text-gray-900">{value}</p>
    </div>
  );
}

function LevelCard({ level, router }: any) {
  const [expanded, setExpanded] = useState(level.unlocked);

  const getLevelColor = (levelNum: number) => {
    const colors = ['blue', 'purple', 'pink'];
    return colors[levelNum - 1] || 'blue';
  };

  const color = getLevelColor(level.level);
  const colorClasses = {
    blue: 'from-blue-500 to-blue-600',
    purple: 'from-purple-500 to-purple-600',
    pink: 'from-pink-500 to-pink-600',
  };

  return (
    <div className="border border-gray-200 rounded-lg overflow-hidden">
      <button
        onClick={() => setExpanded(!expanded)}
        className={`w-full p-4 text-left ${
          level.unlocked ? 'bg-gradient-to-r ' + colorClasses[color as keyof typeof colorClasses] : 'bg-gray-300'
        } text-white flex items-center justify-between`}
      >
        <div className="flex items-center gap-3">
          {level.unlocked ? (
            <CheckCircle className="h-6 w-6" />
          ) : (
            <Lock className="h-6 w-6" />
          )}
          <div>
            <h3 className="font-bold text-lg">{level.title}</h3>
            <p className="text-sm text-white/80">{formatPercentage(level.progress_percentage)} complete</p>
          </div>
        </div>
        <span className="text-2xl">{expanded ? '−' : '+'}</span>
      </button>

      {expanded && (
        <div className="p-4 bg-gray-50 space-y-3">
          {level.modules.map((module: any) => (
            <ModuleCard key={module.module} module={module} level={level.level} router={router} />
          ))}
        </div>
      )}
    </div>
  );
}

function ModuleCard({ module, level, router }: any) {
  return (
    <div
      className={`p-4 rounded-lg border-2 ${
        module.unlocked
          ? 'bg-white border-gray-200 hover:border-primary-300 cursor-pointer'
          : 'bg-gray-100 border-gray-300 opacity-60'
      } transition`}
      onClick={() => {
        if (module.unlocked) {
          router.push(`/learn/${level}/${module.module}`);
        }
      }}
    >
      <div className="flex items-start justify-between mb-2">
        <div className="flex-1">
          <div className="flex items-center gap-2 mb-1">
            <h4 className="font-semibold text-gray-900">{module.title}</h4>
            {module.completed && <CheckCircle className="h-5 w-5 text-green-600" />}
            {!module.unlocked && <Lock className="h-5 w-5 text-gray-400" />}
          </div>
          <p className="text-sm text-gray-600">{module.description}</p>
        </div>
      </div>

      <div className="flex items-center justify-between text-sm">
        <span className="text-gray-600">{module.total_lessons} lessons</span>
        <span className="font-semibold text-primary-600">
          {formatPercentage(module.progress_percentage)}
        </span>
      </div>

      {module.unlocked && (
        <div className="mt-2 h-2 bg-gray-200 rounded-full overflow-hidden">
          <div
            className="h-full bg-primary-500 transition-all"
            style={{ width: `${module.progress_percentage}%` }}
          />
        </div>
      )}
    </div>
  );
}
