'use client';

import { useState, useEffect } from 'react';
import { useRouter, useParams } from 'next/navigation';
import {
  ArrowLeft,
  ArrowRight,
  CheckCircle,
  BookOpen,
  Loader,
  Award,
} from 'lucide-react';
import { contentAPI } from '@/lib/api';
import EnhancedLessonViewer from '@/components/EnhancedLessonViewer';
import ChatbotWidget from '@/components/ChatbotWidget';

export default function LessonPage() {
  const router = useRouter();
  const params = useParams();
  const level = parseInt(params.level as string);
  const module = parseInt(params.module as string);
  const lesson = parseInt(params.lesson as string);

  const [lessonData, setLessonData] = useState<any>(null);
  const [loading, setLoading] = useState(true);
  const [completing, setCompleting] = useState(false);
  const [completed, setCompleted] = useState(false);

  useEffect(() => {
    loadLesson();
  }, [level, module, lesson]);

  const loadLesson = async () => {
    try {
      const response = await contentAPI.getLesson(level, module, lesson);
      setLessonData(response.data);
    } catch (error: any) {
      console.error('Failed to load lesson:', error);

      // Handle specific error cases
      if (error.response?.status === 403) {
        const errorMessage = error.response.data.detail;
        if (errorMessage.includes('Complete Lesson')) {
          // Progressive unlocking error - redirect to previous lesson
          alert(`Please complete Lesson ${lesson - 1} first to unlock Lesson ${lesson}`);
          router.push(`/lesson/${level}/${module}/${lesson - 1}`);
          return;
        } else {
          // General unlock error
          alert(errorMessage || 'Lesson not unlocked yet. Complete the onboarding quiz and select your preferred topic first.');
          router.push('/dashboard');
          return;
        }
      }

      // Other errors
      alert('Failed to load lesson. Please try again.');
      router.push(`/learn/${level}/${module}`);
    } finally {
      setLoading(false);
    }
  };

  const handleComplete = async () => {
    setCompleting(true);
    try {
      const response = await contentAPI.markLessonComplete(level, module, lesson);
      setCompleted(true);

      // Check if next lesson was unlocked
      if (response.data.next_lesson_unlocked) {
        alert(`Lesson ${lesson} completed! Lesson ${response.data.next_lesson_unlocked} is now unlocked.`);
      } else {
        alert(`Lesson ${lesson} completed successfully!`);
      }
    } catch (error) {
      console.error('Failed to mark lesson complete:', error);
      alert('Failed to mark lesson as complete. Please try again.');
    } finally {
      setCompleting(false);
    }
  };

  const handleNext = () => {
    // Navigate to next lesson or back to module
    router.push(`/learn/${level}/${module}`);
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
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <button
              onClick={() => router.push(`/learn/${level}/${module}`)}
              className="flex items-center gap-2 text-gray-700 hover:text-primary-600 transition"
            >
              <ArrowLeft className="h-5 w-5" />
              Back to Module
            </button>
            <div className="flex items-center gap-2 text-sm text-gray-600">
              <span className="px-3 py-1 bg-primary-100 text-primary-700 rounded-full font-medium">
                Level {level} · Module {module} · Lesson {lesson}
              </span>
            </div>
          </div>
        </div>
      </header>

      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Lesson Header */}
        <div className="bg-white rounded-xl shadow-md p-8 mb-6">
          <div className="flex items-start gap-4 mb-6">
            <div className="p-3 bg-primary-100 rounded-lg">
              <BookOpen className="h-8 w-8 text-primary-600" />
            </div>
            <div className="flex-1">
              <h1 className="text-3xl font-bold text-gray-900 mb-2">{lessonData?.title}</h1>
              <div className="flex items-center gap-3">
                <span className="px-3 py-1 bg-blue-100 text-blue-700 rounded-full text-sm font-medium">
                  {lessonData?.topic}
                </span>
                <span className="px-3 py-1 bg-gray-100 text-gray-700 rounded-full text-sm">
                  {lessonData?.difficulty}
                </span>
              </div>
            </div>
          </div>

          {/* Basic Content (for lessons without enhanced content) */}
          {!lessonData?.content_pages && (
            <div className="prose prose-lg max-w-none">
              <div className="text-gray-700 leading-relaxed whitespace-pre-line">
                {lessonData?.content_body}
              </div>
            </div>
          )}
        </div>

        {/* Enhanced Lesson Viewer */}
        {(lessonData?.content_pages || lessonData?.videos || lessonData?.articles || lessonData?.books) && (
          <EnhancedLessonViewer
            contentPages={lessonData?.content_pages}
            videos={lessonData?.videos}
            articles={lessonData?.articles}
            books={lessonData?.books}
          />
        )}

        {/* Key Takeaways - Only show for basic lessons */}
        {!lessonData?.content_pages && (
          <div className="bg-blue-50 border border-blue-200 rounded-xl p-6 mb-6">
            <h3 className="text-lg font-bold text-blue-900 mb-3 flex items-center gap-2">
              <Award className="h-5 w-5" />
              Key Takeaways
            </h3>
            <ul className="text-blue-800 space-y-2 list-disc list-inside">
              <li>Understanding the core concepts of {lessonData?.topic}</li>
              <li>Real-world applications in FinTech industry</li>
              <li>Foundation for advanced topics in this domain</li>
            </ul>
          </div>
        )}

        {/* Action Buttons */}
        <div className="flex items-center justify-between">
          <button
            onClick={() => router.push(`/learn/${level}/${module}`)}
            className="flex items-center gap-2 px-6 py-3 text-gray-700 hover:text-gray-900 font-medium transition"
          >
            <ArrowLeft className="h-5 w-5" />
            Back to Lessons
          </button>

          {completed ? (
            <button
              onClick={handleNext}
              className="flex items-center gap-2 px-6 py-3 bg-green-600 text-white rounded-lg hover:bg-green-700 transition font-semibold shadow-md"
            >
              <CheckCircle className="h-5 w-5" />
              Completed - Continue
              <ArrowRight className="h-5 w-5" />
            </button>
          ) : (
            <button
              onClick={handleComplete}
              disabled={completing}
              className="flex items-center gap-2 px-6 py-3 bg-primary-600 text-white rounded-lg hover:bg-primary-700 transition font-semibold shadow-md disabled:opacity-50"
            >
              {completing ? (
                <>
                  <Loader className="h-5 w-5 animate-spin" />
                  Marking Complete...
                </>
              ) : (
                <>
                  Mark as Complete
                  <ArrowRight className="h-5 w-5" />
                </>
              )}
            </button>
          )}
        </div>
      </div>

      {/* Chatbot Widget */}
      <ChatbotWidget 
        level={level}
        module={module}
        lesson={lesson}
        topic={lessonData?.topic}
      />
    </div>
  );
}
