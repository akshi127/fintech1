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
  ExternalLink,
} from 'lucide-react';
import { contentAPI } from '@/lib/api';

export default function LessonPage() {
  const router = useRouter();
  const params = useParams();
  const level = parseInt(params.level as string);
  const module = parseInt(params.module as string);
  const lesson = parseInt(params.lesson as string);

  const [lessonData, setLessonData] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadLesson();
  }, [level, module, lesson]);

  const loadLesson = async () => {
    try {
      const response = await contentAPI.getLesson(level, module, lesson);
      console.log('Lesson data:', response);
      console.log('Content pages length:', response.content_pages?.length || 0);
      console.log('First page preview:', response.content_pages?.[0]?.content?.substring(0, 200) || 'No content');
      setLessonData(response);
    } catch (error) {
      console.error('Failed to load lesson:', error);
    } finally {
      setLoading(false);
    }
  };

  const markLessonComplete = async () => {
    try {
      await contentAPI.markLessonComplete(level, module, lesson);
      // Optionally refresh or redirect
      router.push(`/learn/${level}/${module}`);
    } catch (error) {
      console.error('Failed to mark lesson complete:', error);
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <Loader className="h-8 w-8 text-primary-600 animate-spin" />
      </div>
    );
  }

  if (!lessonData) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <Lock className="h-16 w-16 text-gray-400 mx-auto mb-4" />
          <h2 className="text-xl font-semibold text-gray-900 mb-2">Lesson Not Available</h2>
          <p className="text-gray-600">This lesson is not accessible yet.</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow-sm sticky top-0 z-40">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center h-16 gap-4">
            <button
              onClick={() => router.push(`/learn/${level}/${module}`)}
              className="flex items-center gap-2 text-gray-700 hover:text-primary-600 transition"
            >
              <ArrowLeft className="h-5 w-5" />
              Back to Module
            </button>
          </div>
        </div>
      </header>

      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Lesson Header */}
        <div className="bg-gradient-to-r from-primary-500 to-purple-500 rounded-xl shadow-lg p-8 text-white mb-8">
          <div className="flex items-center gap-2 mb-2">
            <span className="px-3 py-1 bg-white/20 rounded-full text-sm font-semibold">
              Level {level} - Module {module} - Lesson {lesson}
            </span>
          </div>
          <h1 className="text-3xl font-bold mb-2">{lessonData.title}</h1>
          <p className="text-white/90">{lessonData.topic} • {lessonData.difficulty}</p>
        </div>

        {/* Lesson Content */}
        <div className="bg-white rounded-xl shadow-md p-8 mb-8">
          <div className="prose prose-lg max-w-none">
            {lessonData.content_pages && lessonData.content_pages.length > 0 ? (
              lessonData.content_pages.map((page: any, index: number) => (
                <div key={index} className="mb-8">
                  <h2 className="text-2xl font-bold text-gray-900 mb-4">{page.title}</h2>
                  <div dangerouslySetInnerHTML={{ __html: page.content }} />
                  {page.key_points && page.key_points.length > 0 && (
                    <div className="mt-6">
                      <h3 className="text-lg font-semibold text-gray-900 mb-3">Key Points:</h3>
                      <ul className="list-disc list-inside space-y-1">
                        {page.key_points.map((point: string, idx: number) => (
                          <li key={idx} className="text-gray-700">{point}</li>
                        ))}
                      </ul>
                    </div>
                  )}
                </div>
              ))
            ) : (
              <div className="text-center py-12">
                <BookOpen className="h-16 w-16 text-gray-400 mx-auto mb-4" />
                <h3 className="text-xl font-semibold text-gray-900 mb-2">Content Not Available</h3>
                <p className="text-gray-600">The lesson content is currently being prepared. Please try again later.</p>
              </div>
            )}
          </div>
        </div>

        {/* Articles */}
        {lessonData.articles && lessonData.articles.length > 0 && (
          <div className="bg-white rounded-xl shadow-md p-8 mb-8">
            <h2 className="text-xl font-bold text-gray-900 mb-4 flex items-center gap-2">
              <ExternalLink className="h-6 w-6" />
              Research Articles
            </h2>
            <div className="space-y-4">
              {lessonData.articles.map((article: any, idx: number) => (
                <div key={idx} className="border border-gray-200 rounded-lg p-4">
                  <h3 className="font-semibold text-gray-900 mb-2">{article.title}</h3>
                  <p className="text-sm text-gray-600 mb-2">Source: {article.source} ({article.published_date})</p>
                  <p className="text-gray-700 text-sm mb-3">{article.summary}</p>
                  <a
                    href={article.url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="inline-flex items-center gap-2 px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition"
                  >
                    <ExternalLink className="h-4 w-4" />
                    Read Article
                  </a>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Books */}
        {lessonData.books && lessonData.books.length > 0 && (
          <div className="bg-white rounded-xl shadow-md p-8 mb-8">
            <h2 className="text-xl font-bold text-gray-900 mb-4 flex items-center gap-2">
              <BookOpen className="h-6 w-6" />
              Recommended Books
            </h2>
            <div className="grid gap-4 md:grid-cols-2">
              {lessonData.books.map((book: any, idx: number) => (
                <div key={idx} className="border border-gray-200 rounded-lg p-4">
                  <h3 className="font-semibold text-gray-900 mb-2">{book.title}</h3>
                  <p className="text-sm text-gray-600 mb-2">by {book.author}</p>
                  <p className="text-gray-700 text-sm mb-3">{book.description}</p>
                  <a
                    href={book.download_url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="inline-flex items-center gap-2 px-4 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 transition"
                  >
                    <BookOpen className="h-4 w-4" />
                    Access Book
                  </a>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Videos */}
        {lessonData.videos && lessonData.videos.length > 0 && (
          <div className="bg-white rounded-xl shadow-md p-8 mb-8">
            <h2 className="text-xl font-bold text-gray-900 mb-4 flex items-center gap-2">
              <PlayCircle className="h-6 w-6" />
              Video Resources
            </h2>
            <div className="grid gap-4">
              {lessonData.videos.map((video: any, idx: number) => (
                <div key={idx} className="border border-gray-200 rounded-lg p-4">
                  <h3 className="font-semibold text-gray-900 mb-2">{video.title}</h3>
                  <p className="text-gray-600 text-sm mb-3">{video.description}</p>
                  <iframe
                    src={video.url}
                    className="w-full h-64 rounded-lg"
                    allowFullScreen
                    title={video.title}
                  />
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Actions */}
        <div className="flex justify-between items-center">
          <button
            onClick={() => router.push(`/learn/${level}/${module}`)}
            className="flex items-center gap-2 px-6 py-3 text-gray-700 hover:text-primary-600 transition"
          >
            <ArrowLeft className="h-5 w-5" />
            Back to Module
          </button>
          <button
            onClick={markLessonComplete}
            className="flex items-center gap-2 px-6 py-3 bg-green-600 text-white rounded-lg hover:bg-green-700 transition"
          >
            <CheckCircle className="h-5 w-5" />
            Mark as Complete
          </button>
        </div>
      </div>
    </div>
  );
}
