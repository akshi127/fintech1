'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { BookOpen, CheckCircle, Loader, Sparkles, ArrowRight } from 'lucide-react';
import { topicAPI, profileAPI } from '@/lib/api';

interface TopicOption {
  topic: string;
  description: string;
  lesson_count: number;
}

export default function TopicSelectionPage() {
  const router = useRouter();
  const [topics, setTopics] = useState<TopicOption[]>([]);
  const [selectedTopic, setSelectedTopic] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);
  const [showSuccess, setShowSuccess] = useState(false);

  const handleSubmit = async () => {
    if (!selectedTopic) return;

    setSubmitting(true);
    try {
      const response = await topicAPI.selectTopic(selectedTopic);

      // Show success state
      setShowSuccess(true);

      // Redirect after brief delay
      setTimeout(() => {
        router.push('/dashboard');
      }, 1500);

    } catch (error) {
      console.error('Failed to select topic:', error);
      alert('Failed to select topic. Please try again.');
      setShowSuccess(false);
    } finally {
      setSubmitting(false);
    }
  };

  useEffect(() => {
    loadTopics();
  }, []);

  const loadTopics = async () => {
    try {
      // Check if already selected a topic
      const profileResponse = await profileAPI.getProfile();
      if (profileResponse.data.preferred_topic) {
        router.push('/dashboard');
        return;
      }

      const response = await topicAPI.getAvailableTopics();
      setTopics(response.data);
    } catch (error) {
      console.error('Failed to load topics:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleTopicSelect = (topic: string) => {
    setSelectedTopic(topic);
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-purple-50 flex items-center justify-center">
        <Loader className="h-8 w-8 text-primary-600 animate-spin" />
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-purple-50">
      {/* Header */}
      <div className="bg-white shadow-sm">
        <div className="max-w-6xl mx-auto px-4 py-6">
          <div className="flex items-center space-x-3">
            <Sparkles className="h-8 w-8 text-primary-600" />
            <div>
              <h1 className="text-2xl font-bold text-gray-900">Choose Your Learning Path</h1>
              <p className="text-gray-600 mt-1">Select a topic you'd like to focus on first</p>
            </div>
          </div>
        </div>
      </div>

      {/* Content */}
      <div className="max-w-6xl mx-auto px-4 py-8">
        <div className="mb-8 bg-blue-50 border border-blue-200 rounded-lg p-4">
          <div className="flex items-start gap-2">
            <BookOpen className="h-5 w-5 text-blue-600 flex-shrink-0 mt-0.5" />
            <div className="text-sm text-blue-800">
              <p className="font-semibold mb-1">Personalized Learning</p>
              <p>
                Based on your onboarding results, we'll customize your learning experience. 
                Choose a topic that interests you most, and we'll unlock relevant lessons at Level 1 
                to get you started!
              </p>
            </div>
          </div>
        </div>

        {/* Topic Grid */}
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6 mb-8">
          {topics.map((topic) => {
            const isSelected = selectedTopic === topic.topic;
            return (
              <button
                key={topic.topic}
                onClick={() => handleTopicSelect(topic.topic)}
                className={`text-left p-6 rounded-xl border-2 transition-all ${
                  isSelected
                    ? 'border-primary-600 bg-primary-50 shadow-lg scale-105'
                    : 'border-gray-200 bg-white hover:border-primary-300 hover:shadow-md'
                }`}
              >
                <div className="flex items-start justify-between mb-3">
                  <h3 className="text-xl font-bold text-gray-900">{topic.topic}</h3>
                  {isSelected && (
                    <CheckCircle className="h-6 w-6 text-primary-600 flex-shrink-0" />
                  )}
                </div>
                
                <p className="text-gray-600 text-sm mb-4 line-clamp-3">
                  {topic.description}
                </p>
                
                <div className="flex items-center text-sm text-primary-600 font-medium">
                  <BookOpen className="h-4 w-4 mr-1" />
                  {topic.lesson_count} lesson{topic.lesson_count !== 1 ? 's' : ''} available
                </div>
              </button>
            );
          })}
        </div>

        {/* Submit Button */}
        <div className="flex justify-center">
          <button
            onClick={handleSubmit}
            disabled={!selectedTopic || submitting}
            className={`px-8 py-4 rounded-lg transition font-semibold shadow-md hover:shadow-lg disabled:opacity-50 disabled:cursor-not-allowed flex items-center gap-2 ${
              showSuccess
                ? 'bg-green-600 text-white hover:bg-green-700'
                : 'bg-primary-600 text-white hover:bg-primary-700'
            }`}
          >
            {showSuccess ? (
              <>
                <CheckCircle className="h-5 w-5" />
                Redirecting to Dashboard...
              </>
            ) : submitting ? (
              <>
                <Loader className="h-5 w-5 animate-spin" />
                Processing...
              </>
            ) : (
              <>
                Start Learning
                <ArrowRight className="h-5 w-5" />
              </>
            )}
          </button>
        </div>

        {/* Info Text */}
        {selectedTopic && (
          <div className="mt-6 text-center">
            <p className="text-gray-600 text-sm">
              You've selected <span className="font-semibold text-primary-600">{selectedTopic}</span>
              . Don't worry, you can explore other topics anytime!
            </p>
          </div>
        )}
      </div>
    </div>
  );
}
