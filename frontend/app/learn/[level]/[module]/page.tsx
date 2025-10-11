'use client';

import { useState, useEffect } from 'react';
import { useRouter, useParams } from 'next/navigation';
import {
  ArrowLeft,
  BookOpen,
  CheckCircle,
  Lock,
  PlayCircle,
  Award,
  Loader,
} from 'lucide-react';
import { contentAPI } from '@/lib/api';

export default function ModulePage() {
  const router = useRouter();
  const params = useParams();
  const level = parseInt(params.level as string);
  const module = parseInt(params.module as string);

  const [moduleData, setModuleData] = useState<any>(null);
  const [lessons, setLessons] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadModule();
  }, [level, module]);

  const loadModule = async () => {
    try {
      const levelsRes = await contentAPI.getLevels();
      const levelData = levelsRes.data.find((l: any) => l.level === level);
      const modData = levelData?.modules.find((m: any) => m.module === module);

      setModuleData(modData);

      // Generate lesson list (assuming 5 lessons per module based on content_data)
      const lessonList = Array.from({ length: modData.total_lessons }, (_, i) => ({
        lesson: i + 1,
        completed: false, // Will be updated from progress
      }));

      setLessons(lessonList);
    } catch (error) {
      console.error('Failed to load module:', error);
    } finally {
      setLoading(false);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <Loader className="h-8 w-8 text-primary-600 animate-spin" />
      </div>
    );
  }

  const allLessonsCompleted = moduleData?.progress_percentage === 100;

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow-sm sticky top-0 z-40">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center h-16 gap-4">
            <button
              onClick={() => router.push('/dashboard')}
              className="flex items-center gap-2 text-gray-700 hover:text-primary-600 transition"
            >
              <ArrowLeft className="h-5 w-5" />
              Back to Dashboard
            </button>
          </div>
        </div>
      </header>

      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Module Header */}
        <div className="bg-gradient-to-r from-primary-500 to-purple-500 rounded-xl shadow-lg p-8 text-white mb-8">
          <div className="flex items-center gap-2 mb-2">
            <span className="px-3 py-1 bg-white/20 rounded-full text-sm font-semibold">
              Level {level} - Module {module}
            </span>
          </div>
          <h1 className="text-3xl font-bold mb-2">{moduleData?.title}</h1>
          <p className="text-white/90 mb-4">{moduleData?.description}</p>

          {/* Progress */}
          <div className="bg-white/20 rounded-lg p-4">
            <div className="flex justify-between text-sm mb-2">
              <span>Module Progress</span>
              <span className="font-semibold">{Math.round(moduleData?.progress_percentage || 0)}%</span>
            </div>
            <div className="h-3 bg-white/30 rounded-full overflow-hidden">
              <div
                className="h-full bg-white transition-all duration-500"
                style={{ width: `${moduleData?.progress_percentage || 0}%` }}
              />
            </div>
          </div>
        </div>

        {/* Lessons List */}
        <div className="bg-white rounded-xl shadow-md p-6 mb-6">
          <h2 className="text-2xl font-bold text-gray-900 mb-6 flex items-center gap-2">
            <BookOpen className="h-6 w-6 text-primary-600" />
            Lessons
          </h2>

          <div className="space-y-3">
            {lessons.map((lesson) => (
              <LessonCard
                key={lesson.lesson}
                level={level}
                module={module}
                lesson={lesson.lesson}
                completed={lesson.completed}
                router={router}
              />
            ))}
          </div>
        </div>

        {/* Module Quiz */}
        <div
          className={`bg-white rounded-xl shadow-md p-6 border-2 ${
            allLessonsCompleted
              ? 'border-green-300 hover:border-green-400 cursor-pointer'
              : 'border-gray-300 opacity-60'
          } transition`}
          onClick={() => {
            if (allLessonsCompleted) {
              router.push(`/quiz/${level}/${module}`);
            }
          }}
        >
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-4">
              <div
                className={`p-4 rounded-lg ${
                  allLessonsCompleted ? 'bg-green-100' : 'bg-gray-100'
                }`}
              >
                {allLessonsCompleted ? (
                  <Award className="h-8 w-8 text-green-600" />
                ) : (
                  <Lock className="h-8 w-8 text-gray-400" />
                )}
              </div>
              <div>
                <h3 className="text-xl font-bold text-gray-900">Module Quiz</h3>
                <p className="text-sm text-gray-600">
                  {allLessonsCompleted
                    ? 'Test your knowledge and unlock the next module'
                    : 'Complete all lessons to unlock the quiz'}
                </p>
              </div>
            </div>
            {allLessonsCompleted && (
              <PlayCircle className="h-8 w-8 text-green-600" />
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

function LessonCard({ level, module, lesson, completed, router }: any) {
  return (
    <div
      onClick={() => router.push(`/lesson/${level}/${module}/${lesson}`)}
      className="flex items-center justify-between p-4 border-2 border-gray-200 rounded-lg hover:border-primary-300 hover:bg-primary-50 cursor-pointer transition group"
    >
      <div className="flex items-center gap-4">
        <div className="flex items-center justify-center w-10 h-10 rounded-full bg-primary-100 text-primary-600 font-semibold group-hover:bg-primary-200 transition">
          {lesson}
        </div>
        <div>
          <h4 className="font-semibold text-gray-900">Lesson {lesson}</h4>
          <p className="text-sm text-gray-600">Click to start learning</p>
        </div>
      </div>
      {completed ? (
        <CheckCircle className="h-6 w-6 text-green-600" />
      ) : (
        <PlayCircle className="h-6 w-6 text-gray-400 group-hover:text-primary-600 transition" />
      )}
    </div>
  );
}
