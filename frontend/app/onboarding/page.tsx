'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { TrendingUp, CheckCircle, AlertCircle, Loader } from 'lucide-react';
import { quizAPI, profileAPI } from '@/lib/api';

export default function OnboardingPage() {
  const router = useRouter();
  const [questions, setQuestions] = useState<any[]>([]);
  const [currentQuestion, setCurrentQuestion] = useState(0);
  const [answers, setAnswers] = useState<{ [key: number]: string }>({});
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);
  const [result, setResult] = useState<any>(null);

  useEffect(() => {
    loadQuiz();
  }, []);

  const loadQuiz = async () => {
    try {
      const token = localStorage.getItem('token');
      if (!token) {
        alert('No authentication token found. Please log in.');
        router.push('/login');
        return;
      }

      // Check if already completed onboarding
      const profileResponse = await profileAPI.getProfile();
      if (profileResponse.onboarding_completed) {
        // If topic already selected, go to dashboard, otherwise go to topic selection
        if (profileResponse.preferred_topic) {
          router.push('/dashboard');
        } else {
          router.push('/topic-selection');
        }
        return;
      }

      const response = await quizAPI.getOnboardingQuiz();
      setQuestions(response.slice(0, 20));
    } catch (error: any) {
      console.error('Failed to load quiz:', error);
      
      // Check if authentication error
      if (error.response?.status === 401) {
        alert('Please log in to access the onboarding quiz');
        router.push('/login');
      } else {
        alert('Failed to load quiz. Please try again or contact support.');
      }
    } finally {
      setLoading(false);
    }
  };

  const handleAnswerSelect = (answer: string) => {
    setAnswers({ ...answers, [questions[currentQuestion].id]: answer });
  };

  const handleNext = () => {
    if (currentQuestion < questions.length - 1) {
      setCurrentQuestion(currentQuestion + 1);
    }
  };

  const handlePrevious = () => {
    if (currentQuestion > 0) {
      setCurrentQuestion(currentQuestion - 1);
    }
  };

  const handleSubmit = async () => {
    setSubmitting(true);

    try {
      const formattedAnswers = questions.map((q) => ({
        question_id: q.id,
        selected_answer: answers[q.id] || '',
      }));

      const response = await quizAPI.submitOnboardingQuiz(formattedAnswers);
      setResult(response);
    } catch (error) {
      console.error('Failed to submit quiz:', error);
      alert('Failed to submit quiz. Please try again.');
    } finally {
      setSubmitting(false);
    }
  };

  const isAnswered = (questionId: number) => {
    return answers[questionId] !== undefined;
  };

  const allAnswered = questions.every((q) => isAnswered(q.id));

  if (loading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-purple-50 flex items-center justify-center">
        <Loader className="h-8 w-8 text-primary-600 animate-spin" />
      </div>
    );
  }

  if (result) {
    return <ResultScreen result={result} router={router} />;
  }

  // Check if questions are loaded
  if (!questions || questions.length === 0) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-purple-50 flex items-center justify-center">
        <div className="text-center">
          <AlertCircle className="h-12 w-12 text-red-600 mx-auto mb-4" />
          <h2 className="text-xl font-semibold text-gray-900 mb-2">No Questions Available</h2>
          <p className="text-gray-600 mb-4">Unable to load the onboarding quiz.</p>
          <button
            onClick={() => router.push('/dashboard')}
            className="px-6 py-2 bg-primary-600 text-white rounded-lg hover:bg-primary-700"
          >
            Go to Dashboard
          </button>
        </div>
      </div>
    );
  }

  const question = questions[currentQuestion];
  const progress = ((currentQuestion + 1) / questions.length) * 100;

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-purple-50">
      {/* Header */}
      <div className="bg-white shadow-sm">
        <div className="max-w-4xl mx-auto px-4 py-4">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-2">
              <TrendingUp className="h-6 w-6 text-primary-600" />
              <span className="text-xl font-bold text-gray-900">Diagnostic Quiz</span>
            </div>
            <div className="text-sm text-gray-600">
              Question {currentQuestion + 1} of {questions.length}
            </div>
          </div>
          {/* Progress Bar */}
          <div className="mt-4 h-2 bg-gray-200 rounded-full overflow-hidden">
            <div
              className="h-full bg-primary-600 transition-all duration-300"
              style={{ width: `${progress}%` }}
            />
          </div>
        </div>
      </div>

      {/* Quiz Content */}
      <div className="max-w-4xl mx-auto px-4 py-8">
        <div className="bg-white rounded-2xl shadow-xl p-8">
          {/* Topic Badge */}
          <div className="mb-4">
            <span className="inline-block px-3 py-1 bg-primary-100 text-primary-700 rounded-full text-sm font-medium">
              {question.topic}
            </span>
            <span className="ml-2 inline-block px-3 py-1 bg-gray-100 text-gray-700 rounded-full text-sm">
              {question.difficulty}
            </span>
          </div>

          {/* Question */}
          <h2 className="text-2xl font-bold text-gray-900 mb-6">{question.question_text}</h2>

          {/* Options */}
          <div className="space-y-3">
            {question.options.map((option: string, idx: number) => {
              const isSelected = answers[question.id] === option;
              return (
                <button
                  key={idx}
                  onClick={() => handleAnswerSelect(option)}
                  className={`w-full p-4 text-left rounded-lg border-2 transition ${
                    isSelected
                      ? 'border-primary-600 bg-primary-50'
                      : 'border-gray-200 hover:border-primary-300 bg-white'
                  }`}
                >
                  <div className="flex items-center justify-between">
                    <span className="text-gray-900">{option}</span>
                    {isSelected && <CheckCircle className="h-5 w-5 text-primary-600" />}
                  </div>
                </button>
              );
            })}
          </div>

          {/* Navigation */}
          <div className="mt-8 flex justify-between items-center">
            <button
              onClick={handlePrevious}
              disabled={currentQuestion === 0}
              className="px-6 py-2 text-gray-700 hover:text-gray-900 disabled:opacity-50 disabled:cursor-not-allowed font-medium"
            >
              ← Previous
            </button>

            <div className="flex gap-1">
              {questions.map((q, idx) => (
                <div
                  key={idx}
                  className={`w-2 h-2 rounded-full ${
                    isAnswered(q.id) ? 'bg-primary-600' : 'bg-gray-300'
                  }`}
                />
              ))}
            </div>

            {currentQuestion < questions.length - 1 ? (
              <button
                onClick={handleNext}
                className="px-6 py-2 bg-primary-600 text-white rounded-lg hover:bg-primary-700 transition font-medium"
              >
                Next →
              </button>
            ) : (
              <button
                onClick={handleSubmit}
                disabled={!allAnswered || submitting}
                className="px-6 py-3 bg-green-600 text-white rounded-lg hover:bg-green-700 transition font-semibold disabled:opacity-50 disabled:cursor-not-allowed"
              >
                {submitting ? 'Submitting...' : 'Submit Quiz'}
              </button>
            )}
          </div>
        </div>

        {/* Info Box */}
        <div className="mt-6 bg-blue-50 border border-blue-200 rounded-lg p-4">
          <div className="flex items-start gap-2">
            <AlertCircle className="h-5 w-5 text-blue-600 flex-shrink-0 mt-0.5" />
            <div className="text-sm text-blue-800">
              <p className="font-semibold mb-1">This is a diagnostic quiz</p>
              <p>
                Your answers help us understand your current knowledge and personalize your learning
                journey. All learners start at Level 1, but we'll customize the pace and content
                based on your strengths.
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

function ResultScreen({ result, router }: any) {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-purple-50 flex items-center justify-center p-4">
      <div className="max-w-2xl w-full">
        <div className="bg-white rounded-2xl shadow-xl p-8 text-center">
          <div className="mb-6">
            <div className="inline-flex items-center justify-center w-16 h-16 bg-green-100 rounded-full mb-4">
              <CheckCircle className="h-8 w-8 text-green-600" />
            </div>
            <h2 className="text-3xl font-bold text-gray-900 mb-2">Quiz Complete!</h2>
            <p className="text-gray-600">Your learning profile has been created</p>
          </div>

          {/* Score */}
          <div className="mb-8">
            <div className="text-5xl font-bold text-primary-600 mb-2">
              {Math.round(result.score)}%
            </div>
            <p className="text-gray-600">
              {result.total_questions} questions answered
            </p>
          </div>

          {/* Strengths & Weaknesses */}
          <div className="grid md:grid-cols-2 gap-4 mb-8">
            <div className="bg-green-50 border border-green-200 rounded-lg p-4">
              <h3 className="font-semibold text-green-900 mb-2">Strengths</h3>
              {result.strengths.length > 0 ? (
                <ul className="text-sm text-green-800 space-y-1">
                  {result.strengths.map((s: string, idx: number) => (
                    <li key={idx}>• {s}</li>
                  ))}
                </ul>
              ) : (
                <p className="text-sm text-green-700">We'll help you build strengths!</p>
              )}
            </div>

            <div className="bg-orange-50 border border-orange-200 rounded-lg p-4">
              <h3 className="font-semibold text-orange-900 mb-2">Focus Areas</h3>
              {result.weaknesses.length > 0 ? (
                <ul className="text-sm text-orange-800 space-y-1">
                  {result.weaknesses.map((w: string, idx: number) => (
                    <li key={idx}>• {w}</li>
                  ))}
                </ul>
              ) : (
                <p className="text-sm text-orange-700">Great foundation across all topics!</p>
              )}
            </div>
          </div>

          {/* AI Feedback */}
          <div className="bg-blue-50 border border-blue-200 rounded-lg p-4 mb-8 text-left">
            <h3 className="font-semibold text-blue-900 mb-2">AI Insights</h3>
            <p className="text-sm text-blue-800">{result.feedback}</p>
          </div>

          <button
            onClick={() => router.push('/topic-selection')}
            className="px-8 py-3 bg-primary-600 text-white rounded-lg hover:bg-primary-700 transition font-semibold shadow-md hover:shadow-lg"
          >
            Choose Your Topic →
          </button>
        </div>
      </div>
    </div>
  );
}
