'use client';

import { useState } from 'react';
import {
  BookOpen,
  Video,
  FileText,
  BookMarked,
  ChevronLeft,
  ChevronRight,
  ExternalLink,
  Download,
  Play,
} from 'lucide-react';

interface ContentPage {
  page_number: number;
  title: string;
  content: string;
  key_points?: string[];
}

interface VideoResource {
  title: string;
  url: string;
  duration?: string;
  description?: string;
}

interface ArticleResource {
  title: string;
  url: string;
  source: string;
  published_date?: string;
  summary?: string;
}

interface BookResource {
  title: string;
  author: string;
  description?: string;
  download_url?: string;
  preview_url?: string;
  isbn?: string;
}

interface EnhancedLessonViewerProps {
  contentPages?: ContentPage[];
  videos?: VideoResource[];
  articles?: ArticleResource[];
  books?: BookResource[];
}

export default function EnhancedLessonViewer({
  contentPages,
  videos,
  articles,
  books,
}: EnhancedLessonViewerProps) {
  const [activeTab, setActiveTab] = useState<'content' | 'videos' | 'articles' | 'books'>('content');
  const [currentPage, setCurrentPage] = useState(0);

  // Only show tabs for available content
  const allTabs = [
    { id: 'content', label: 'Content', icon: BookOpen, show: contentPages && contentPages.length > 0 },
    { id: 'videos', label: 'Videos', icon: Video, show: videos && videos.length > 0 },
    { id: 'articles', label: 'Articles', icon: FileText, show: articles && articles.length > 0 },
    { id: 'books', label: 'Books', icon: BookMarked, show: books && books.length > 0 },
  ];
  
  const tabs = allTabs.filter(tab => tab.show);

  const getYouTubeEmbedUrl = (url: string) => {
    const videoId = url.split('v=')[1]?.split('&')[0] || url.split('/').pop();
    return `https://www.youtube.com/embed/${videoId}`;
  };

  return (
    <div className="space-y-6">
      {/* Tab Navigation */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-200">
        <div className="flex border-b border-gray-200 overflow-x-auto">
          {tabs.map((tab) => {
            const Icon = tab.icon;
            return (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id as any)}
                className={`flex items-center gap-2 px-6 py-4 font-medium transition whitespace-nowrap ${
                  activeTab === tab.id
                    ? 'text-primary-600 border-b-2 border-primary-600'
                    : 'text-gray-600 hover:text-gray-900'
                }`}
              >
                <Icon className="h-5 w-5" />
                {tab.label}
              </button>
            );
          })}
        </div>

        {/* Content Tab */}
        {activeTab === 'content' && contentPages && contentPages.length > 0 && (
          <div className="p-6">
            <div className="mb-6">
              <div className="flex items-center justify-between mb-4">
                <h3 className="text-2xl font-bold text-gray-900">
                  {contentPages[currentPage].title}
                </h3>
                <span className="text-sm text-gray-500">
                  Page {currentPage + 1} of {contentPages.length}
                </span>
              </div>

              <div className="prose prose-lg max-w-none">
                <div className="whitespace-pre-wrap text-gray-700 leading-relaxed">
                  {contentPages[currentPage].content}
                </div>
              </div>

              {contentPages[currentPage].key_points && (
                <div className="mt-6 p-4 bg-blue-50 border border-blue-200 rounded-lg">
                  <h4 className="font-semibold text-blue-900 mb-3 flex items-center gap-2">
                    <BookOpen className="h-5 w-5" />
                    Key Points
                  </h4>
                  <ul className="space-y-2">
                    {contentPages[currentPage].key_points.map((point, idx) => (
                      <li key={idx} className="flex items-start gap-2 text-blue-800">
                        <span className="text-blue-600 mt-1">•</span>
                        <span>{point}</span>
                      </li>
                    ))}
                  </ul>
                </div>
              )}
            </div>

            {/* Page Navigation */}
            <div className="flex items-center justify-between pt-4 border-t border-gray-200">
              <button
                onClick={() => setCurrentPage(Math.max(0, currentPage - 1))}
                disabled={currentPage === 0}
                className="flex items-center gap-2 px-4 py-2 text-gray-700 hover:text-primary-600 disabled:opacity-50 disabled:cursor-not-allowed transition"
              >
                <ChevronLeft className="h-5 w-5" />
                Previous Page
              </button>
              <div className="flex gap-2">
                {contentPages.map((_, idx) => (
                  <button
                    key={idx}
                    onClick={() => setCurrentPage(idx)}
                    className={`w-2 h-2 rounded-full transition ${
                      idx === currentPage ? 'bg-primary-600 w-6' : 'bg-gray-300'
                    }`}
                  />
                ))}
              </div>
              <button
                onClick={() => setCurrentPage(Math.min(contentPages.length - 1, currentPage + 1))}
                disabled={currentPage === contentPages.length - 1}
                className="flex items-center gap-2 px-4 py-2 text-gray-700 hover:text-primary-600 disabled:opacity-50 disabled:cursor-not-allowed transition"
              >
                Next Page
                <ChevronRight className="h-5 w-5" />
              </button>
            </div>
          </div>
        )}

        {/* Videos Tab */}
        {activeTab === 'videos' && videos && videos.length > 0 && (
          <div className="p-6">
            <div className="grid gap-6">
              {videos.map((video, idx) => (
                <div key={idx} className="border border-gray-200 rounded-lg overflow-hidden">
                  <div className="aspect-video bg-gray-900">
                    <iframe
                      src={getYouTubeEmbedUrl(video.url)}
                      title={video.title}
                      className="w-full h-full"
                      allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
                      allowFullScreen
                    />
                  </div>
                  <div className="p-4">
                    <div className="flex items-start justify-between gap-4">
                      <div className="flex-1">
                        <h4 className="font-semibold text-gray-900 mb-1">{video.title}</h4>
                        {video.description && (
                          <p className="text-sm text-gray-600">{video.description}</p>
                        )}
                      </div>
                      {video.duration && (
                        <span className="text-sm text-gray-500 whitespace-nowrap">
                          {video.duration}
                        </span>
                      )}
                    </div>
                    <a
                      href={video.url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="mt-3 inline-flex items-center gap-2 text-sm text-primary-600 hover:text-primary-700"
                    >
                      <Play className="h-4 w-4" />
                      Watch on YouTube
                      <ExternalLink className="h-3 w-3" />
                    </a>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Articles Tab */}
        {activeTab === 'articles' && articles && articles.length > 0 && (
          <div className="p-6">
            <div className="grid gap-4">
              {articles.map((article, idx) => (
                <div key={idx} className="p-4 border border-gray-200 rounded-lg hover:border-primary-300 transition">
                  <div className="flex items-start justify-between gap-4">
                    <div className="flex-1">
                      <h4 className="font-semibold text-gray-900 mb-1">{article.title}</h4>
                      <p className="text-sm text-gray-600 mb-2">
                        <span className="font-medium">{article.source}</span>
                        {article.published_date && ` • ${article.published_date}`}
                      </p>
                      {article.summary && (
                        <p className="text-sm text-gray-700 mb-3">{article.summary}</p>
                      )}
                      <a
                        href={article.url}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="inline-flex items-center gap-2 text-sm text-primary-600 hover:text-primary-700 font-medium"
                      >
                        Read Article
                        <ExternalLink className="h-4 w-4" />
                      </a>
                    </div>
                    <FileText className="h-8 w-8 text-gray-400 flex-shrink-0" />
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Books Tab */}
        {activeTab === 'books' && books && books.length > 0 && (
          <div className="p-6">
            <div className="grid gap-4">
              {books.map((book, idx) => (
                <div key={idx} className="p-4 border border-gray-200 rounded-lg hover:border-primary-300 transition">
                  <div className="flex items-start gap-4">
                    <div className="flex-shrink-0">
                      <div className="w-16 h-20 bg-gradient-to-br from-primary-500 to-purple-600 rounded flex items-center justify-center">
                        <BookMarked className="h-8 w-8 text-white" />
                      </div>
                    </div>
                    <div className="flex-1">
                      <h4 className="font-semibold text-gray-900 mb-1">{book.title}</h4>
                      <p className="text-sm text-gray-600 mb-2">by {book.author}</p>
                      {book.description && (
                        <p className="text-sm text-gray-700 mb-3">{book.description}</p>
                      )}
                      {book.isbn && (
                        <p className="text-xs text-gray-500 mb-3">ISBN: {book.isbn}</p>
                      )}
                      <div className="flex flex-wrap gap-3">
                        {book.download_url && (
                          <a
                            href={book.download_url}
                            target="_blank"
                            rel="noopener noreferrer"
                            className="inline-flex items-center gap-2 text-sm text-primary-600 hover:text-primary-700 font-medium"
                          >
                            <Download className="h-4 w-4" />
                            Download
                          </a>
                        )}
                        {book.preview_url && (
                          <a
                            href={book.preview_url}
                            target="_blank"
                            rel="noopener noreferrer"
                            className="inline-flex items-center gap-2 text-sm text-gray-600 hover:text-gray-900 font-medium"
                          >
                            <ExternalLink className="h-4 w-4" />
                            Preview
                          </a>
                        )}
                      </div>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Empty State */}
        {((activeTab === 'content' && (!contentPages || contentPages.length === 0)) ||
          (activeTab === 'videos' && (!videos || videos.length === 0)) ||
          (activeTab === 'articles' && (!articles || articles.length === 0)) ||
          (activeTab === 'books' && (!books || books.length === 0))) && (
          <div className="p-12 text-center text-gray-500">
            <p>No {activeTab} available for this lesson yet.</p>
          </div>
        )}
      </div>
    </div>
  );
}
