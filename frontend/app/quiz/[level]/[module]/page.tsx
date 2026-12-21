'use client';

import { useState, useEffect } from 'react';
import { useRouter, useParams } from 'next/navigation';
import {
  ArrowLeft,
  CheckCircle,
  XCircle,
  AlertCircle,
  Loader,
  Award,
  TrendingUp,
  TrendingDown,
} from 'lucide-react';
import { quizAPI } from '@/lib/api';

export default function ModuleQuizPage() {
  const router = useRouter();
  const params = useParams();
  const level = parseInt(params.level as string);
  const module = parseInt(params.module as string);

  const [questions, setQuestions] = useState<any[]>([]);
  const [currentQuestion, setCurrentQuestion] = useState(0);
  const [answers, setAnswers] = useState<{ [key: number]: string }>({});
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);
  const [result, setResult] = useState<any>(null);
  const [quizInfo, setQuizInfo] = useState<any>(null);

  useEffect(() => {
    loadQuiz();
  }, [level, module]);

  const loadQuiz = async () => {
    try {
      const data = await quizAPI.getModuleQuiz(level, module);

      // Handle both old and new response formats
      if (data.questions) {
        setQuestions(data.questions);
        setQuizInfo({
          attemptNumber: data.attempt_number || 1,
          lastScore: data.last_score,
          lastPassed: data.last_passed,
          isRetry: data.is_retry || false
        });
      } else {
        setQuestions(data);
        setQuizInfo({ attemptNumber: 1, isRetry: false });
      }
    } catch (error: any) {
      console.error('Failed to load quiz:', error);
      alert(error?.message || 'Failed to load quiz. Please try again.');
      router.push(`/learn/${level}/${module}`);
    } finally {
      setLoading(false);
    }
  };

  const handleAnswerSelect = (answer: string) => {
    if (question?.id) {
      setAnswers({ ...answers, [question.id]: answer });
    }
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
      const formattedAnswers = questions
        .filter(q => q?.id) // Filter out any undefined questions
        .map((q) => ({
          question_id: q.id,
          selected_answer: answers[q.id] || '',
        }));

      const response = await quizAPI.submitModuleQuiz(level, module, formattedAnswers);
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
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <Loader className="h-8 w-8 text-primary-600 animate-spin" />
      </div>
    );
  }

  if (result) {
    return <ResultScreen result={result} level={level} module={module} router={router} />;
  }

  const question = questions[currentQuestion];
  const progress = questions.length > 0 ? ((currentQuestion + 1) / questions.length) * 100 : 0;

  // Safety check - ensure question exists before rendering
  if (!question) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <Loader className="h-8 w-8 text-primary-600 animate-spin mx-auto mb-4" />
          <p className="text-gray-600">Loading question...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow-sm sticky top-0 z-40">
        <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center gap-2">
              <Award className="h-6 w-6 text-primary-600" />
              <span className="text-xl font-bold text-gray-900">
                Level {level} - Module {module} Quiz
              </span>
            </div>
            <div className="text-sm text-gray-600">
              Question {currentQuestion + 1} of {questions.length}
            </div>
          </div>
          {/* Progress Bar */}
          <div className="h-2 bg-gray-200 rounded-full overflow-hidden mb-2">
            <div
              className="h-full bg-primary-600 transition-all duration-300"
              style={{ width: `${progress}%` }}
            />
          </div>
        </div>
      </header>

      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Retry Banner */}
        {quizInfo?.isRetry && (
          <div className="mb-6 bg-orange-50 border border-orange-200 rounded-xl p-4">
            <div className="flex items-start gap-3">
              <AlertCircle className="h-5 w-5 text-orange-600 mt-0.5" />
              <div>
                <h3 className="font-semibold text-orange-900">Retry Attempt #{quizInfo.attemptNumber}</h3>
                <p className="text-sm text-orange-700 mt-1">
                  Previous score: {quizInfo.lastScore?.toFixed(0)}%
                </p>
              </div>
            </div>
          </div>
        )}

        <div className="bg-white rounded-2xl shadow-xl p-8">
          {/* Topic Badge */}
          <div className="mb-4">
            {question.topic && (
              <span className="inline-block px-3 py-1 bg-primary-100 text-primary-700 rounded-full text-sm font-medium">
                {question.topic}
              </span>
            )}
            {question.difficulty && (
              <span className="ml-2 inline-block px-3 py-1 bg-gray-100 text-gray-700 rounded-full text-sm">
                {question.difficulty}
              </span>
            )}
          </div>

          {/* Question */}
          <h2 className="text-2xl font-bold text-gray-900 mb-6">{question?.question_text || 'Loading...'}</h2>

          {/* Options */}
          <div className="space-y-3">
            {(question?.options || []).map((option: string, idx: number) => {
              const isSelected = answers[question?.id] === option;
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

        {/* Warning */}
        <div className="mt-6 bg-orange-50 border border-orange-200 rounded-lg p-4">
          <div className="flex items-start gap-2">
            <AlertCircle className="h-5 w-5 text-orange-600 flex-shrink-0 mt-0.5" />
            <div className="text-sm text-orange-800">
              <p className="font-semibold mb-1">Important</p>
              <p>
                You must meet the topic-specific threshold to unlock the next module. If you don't
                pass, you'll need to review the lessons and retake the quiz.
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

function ResultScreen({ result, level, module, router }: any) {
  const passed = result.passed;

  return (
    <div className="min-h-screen bg-gray-50 flex items-center justify-center p-4">
      <div className="max-w-2xl w-full">
        <div className="bg-white rounded-2xl shadow-xl p-8">
          {/* Result Icon */}
          <div className="text-center mb-6">
            <div
              className={`inline-flex items-center justify-center w-20 h-20 rounded-full mb-4 ${
                passed ? 'bg-green-100' : 'bg-orange-100'
              }`}
            >
              {passed ? (
                <CheckCircle className="h-10 w-10 text-green-600" />
              ) : (
                <XCircle className="h-10 w-10 text-orange-600" />
              )}
            </div>
            <h2 className="text-3xl font-bold text-gray-900 mb-2">
              {passed ? 'Congratulations!' : 'Keep Learning!'}
            </h2>
            <p className="text-gray-600">
              {passed
                ? 'You passed the module quiz and unlocked new content'
                : 'Review the material and try again'}
            </p>
          </div>

          {/* Score */}
          <div className="text-center mb-8">
            <div
              className={`text-6xl font-bold mb-2 ${
                passed ? 'text-green-600' : 'text-orange-600'
              }`}
            >
              {Math.round(result.score)}%
            </div>
            <p className="text-gray-600">
              Required: {Math.round(result.threshold)}% · {result.total_questions} questions
            </p>
          </div>

          {/* Topic Performance */}
          <div className="mb-8">
            <h3 className="font-bold text-gray-900 mb-4">Topic Performance</h3>
            <div className="space-y-3">
              {Object.entries(result.topic_performance).map(([topic, perf]: [string, any]) => {
                const score = (perf.correct / perf.total) * 100;
                return (
                  <div key={topic}>
                    <div className="flex justify-between text-sm mb-1">
                      <span className="text-gray-700">{topic}</span>
                      <span className="font-semibold">
                        {perf.correct}/{perf.total} ({Math.round(score)}%)
                      </span>
                    </div>
                    <div className="h-2 bg-gray-200 rounded-full overflow-hidden">
                      <div
                        className={`h-full ${
                          score >= result.threshold ? 'bg-green-500' : 'bg-orange-500'
                        }`}
                        style={{ width: `${score}%` }}
                      />
                    </div>
                  </div>
                );
              })}
            </div>
          </div>

          {/* Strengths & Weaknesses */}
          <div className="grid md:grid-cols-2 gap-4 mb-8">
            <div className="bg-green-50 border border-green-200 rounded-lg p-4">
              <h3 className="font-semibold text-green-900 mb-2 flex items-center gap-2">
                <TrendingUp className="h-5 w-5" />
                Strengths
              </h3>
              {result.strengths.length > 0 ? (
                <ul className="text-sm text-green-800 space-y-1">
                  {result.strengths.map((s: string, idx: number) => (
                    <li key={idx}>• {s}</li>
                  ))}
                </ul>
              ) : (
                <p className="text-sm text-green-700">Keep building your strengths!</p>
              )}
            </div>

            <div className="bg-orange-50 border border-orange-200 rounded-lg p-4">
              <h3 className="font-semibold text-orange-900 mb-2 flex items-center gap-2">
                <TrendingDown className="h-5 w-5" />
                Focus Areas
              </h3>
              {result.weaknesses.length > 0 ? (
                <ul className="text-sm text-orange-800 space-y-1">
                  {result.weaknesses.map((w: string, idx: number) => (
                    <li key={idx}>• {w}</li>
                  ))}
                </ul>
              ) : (
                <p className="text-sm text-orange-700">Great performance across all topics!</p>
              )}
            </div>
          </div>

          {/* AI Feedback */}
          <div className="bg-blue-50 border border-blue-200 rounded-lg p-4 mb-8">
            <h3 className="font-semibold text-blue-900 mb-2">AI Feedback</h3>
            <p className="text-sm text-blue-800">{result.feedback}</p>
          </div>

          {/* Actions */}
          <div className="flex gap-4">
            {passed ? (
              <>
                <button
                  onClick={() => router.push('/dashboard')}
                  className="flex-1 px-6 py-3 bg-gray-200 text-gray-700 rounded-lg hover:bg-gray-300 transition font-semibold"
                >
                  Back to Dashboard
                </button>
                <button
                  onClick={() => router.push('/dashboard')}
                  className="flex-1 px-6 py-3 bg-primary-600 text-white rounded-lg hover:bg-primary-700 transition font-semibold"
                >
                  Continue Learning →
                </button>
              </>
            ) : (
              <>
                <button
                  onClick={() => router.push(`/learn/${level}/${module}`)}
                  className="flex-1 px-6 py-3 bg-primary-600 text-white rounded-lg hover:bg-primary-700 transition font-semibold"
                >
                  Review Lessons
                </button>
                <button
                  onClick={() => window.location.reload()}
                  className="flex-1 px-6 py-3 bg-orange-600 text-white rounded-lg hover:bg-orange-700 transition font-semibold"
                >
                  Retake Quiz
                </button>
              </>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
