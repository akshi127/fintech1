'use client';

import { useRouter } from 'next/navigation';
import { 
  TrendingUp, 
  Target, 
  Brain, 
  Zap, 
  CheckCircle, 
  ArrowRight,
  Clock,
  BarChart3,
  Lightbulb,
  Award
} from 'lucide-react';

export default function OnboardingIntroPage() {
  const router = useRouter();

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-purple-50">
      {/* Header */}
      <header className="bg-white shadow-sm">
        <div className="max-w-6xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center space-x-2">
              <TrendingUp className="h-8 w-8 text-primary-600" />
              <span className="text-2xl font-bold bg-gradient-to-r from-primary-600 to-purple-600 bg-clip-text text-transparent">
                FinTech Academy
              </span>
            </div>
          </div>
        </div>
      </header>

      <div className="max-w-4xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
        {/* Hero Section */}
        <div className="text-center mb-12">
          <div className="inline-flex items-center justify-center w-20 h-20 bg-gradient-to-br from-primary-500 to-purple-500 rounded-full mb-6 shadow-lg">
            <Brain className="h-10 w-10 text-white" />
          </div>
          <h1 className="text-4xl md:text-5xl font-bold text-gray-900 mb-4">
            Welcome to Your Personalized Learning Journey!
          </h1>
          <p className="text-xl text-gray-600 max-w-2xl mx-auto">
            Before we begin, let's understand your current knowledge level to create a customized learning path just for you.
          </p>
        </div>

        {/* What is the Diagnostic Quiz */}
        <div className="bg-white rounded-2xl shadow-xl p-8 mb-8">
          <div className="flex items-center gap-3 mb-6">
            <div className="p-3 bg-blue-100 rounded-lg">
              <Target className="h-6 w-6 text-blue-600" />
            </div>
            <h2 className="text-2xl font-bold text-gray-900">What is the Diagnostic Quiz?</h2>
          </div>
          
          <p className="text-gray-700 text-lg leading-relaxed mb-6">
            The diagnostic quiz is a <strong>20-question assessment</strong> designed to evaluate your current understanding of FinTech concepts. It covers all major topics including digital payments, blockchain, banking, RegTech, AI/ML, and more.
          </p>

          <div className="bg-blue-50 border-l-4 border-blue-500 p-4 rounded-r-lg">
            <p className="text-blue-900 font-medium">
              💡 <strong>Important:</strong> This is NOT a pass/fail test. It's a diagnostic tool to help us understand YOU better!
            </p>
          </div>
        </div>

        {/* Why We Need It */}
        <div className="bg-white rounded-2xl shadow-xl p-8 mb-8">
          <div className="flex items-center gap-3 mb-6">
            <div className="p-3 bg-purple-100 rounded-lg">
              <Lightbulb className="h-6 w-6 text-purple-600" />
            </div>
            <h2 className="text-2xl font-bold text-gray-900">Why Do We Need This Quiz?</h2>
          </div>

          <div className="space-y-6">
            <div className="flex gap-4">
              <div className="flex-shrink-0">
                <div className="w-10 h-10 bg-green-100 rounded-full flex items-center justify-center">
                  <CheckCircle className="h-5 w-5 text-green-600" />
                </div>
              </div>
              <div>
                <h3 className="font-semibold text-gray-900 mb-2">1. Personalized Learning Path</h3>
                <p className="text-gray-700">
                  We identify your <strong>strengths</strong> and <strong>areas for improvement</strong> to customize your learning experience. Topics you're strong in can be fast-tracked, while areas needing attention get extra focus.
                </p>
              </div>
            </div>

            <div className="flex gap-4">
              <div className="flex-shrink-0">
                <div className="w-10 h-10 bg-blue-100 rounded-full flex items-center justify-center">
                  <BarChart3 className="h-5 w-5 text-blue-600" />
                </div>
              </div>
              <div>
                <h3 className="font-semibold text-gray-900 mb-2">2. Adaptive Content Delivery</h3>
                <p className="text-gray-700">
                  Based on your performance, our AI engine determines which lessons are <strong>mandatory</strong>, which are <strong>optional</strong>, and which you can <strong>fast-track</strong>. This saves you time and keeps you engaged.
                </p>
              </div>
            </div>

            <div className="flex gap-4">
              <div className="flex-shrink-0">
                <div className="w-10 h-10 bg-orange-100 rounded-full flex items-center justify-center">
                  <Zap className="h-5 w-5 text-orange-600" />
                </div>
              </div>
              <div>
                <h3 className="font-semibold text-gray-900 mb-2">3. Efficient Learning</h3>
                <p className="text-gray-700">
                  Why spend time on topics you already know? The quiz helps us <strong>skip redundant content</strong> and focus on what matters most for your growth.
                </p>
              </div>
            </div>

            <div className="flex gap-4">
              <div className="flex-shrink-0">
                <div className="w-10 h-10 bg-purple-100 rounded-full flex items-center justify-center">
                  <Award className="h-5 w-5 text-purple-600" />
                </div>
              </div>
              <div>
                <h3 className="font-semibold text-gray-900 mb-2">4. Track Your Progress</h3>
                <p className="text-gray-700">
                  The quiz establishes your <strong>baseline knowledge</strong>, allowing you to see how much you've grown throughout your learning journey.
                </p>
              </div>
            </div>
          </div>
        </div>

        {/* What to Expect */}
        <div className="bg-white rounded-2xl shadow-xl p-8 mb-8">
          <div className="flex items-center gap-3 mb-6">
            <div className="p-3 bg-green-100 rounded-lg">
              <Clock className="h-6 w-6 text-green-600" />
            </div>
            <h2 className="text-2xl font-bold text-gray-900">What to Expect</h2>
          </div>

          <div className="grid md:grid-cols-2 gap-6">
            <div className="bg-gray-50 rounded-lg p-5">
              <div className="flex items-center gap-2 mb-2">
                <div className="w-2 h-2 bg-primary-600 rounded-full"></div>
                <h3 className="font-semibold text-gray-900">Duration</h3>
              </div>
              <p className="text-gray-700">Approximately <strong>15-20 minutes</strong></p>
            </div>

            <div className="bg-gray-50 rounded-lg p-5">
              <div className="flex items-center gap-2 mb-2">
                <div className="w-2 h-2 bg-primary-600 rounded-full"></div>
                <h3 className="font-semibold text-gray-900">Questions</h3>
              </div>
              <p className="text-gray-700"><strong>20 multiple-choice</strong> questions</p>
            </div>

            <div className="bg-gray-50 rounded-lg p-5">
              <div className="flex items-center gap-2 mb-2">
                <div className="w-2 h-2 bg-primary-600 rounded-full"></div>
                <h3 className="font-semibold text-gray-900">Topics Covered</h3>
              </div>
              <p className="text-gray-700">All major <strong>FinTech domains</strong></p>
            </div>

            <div className="bg-gray-50 rounded-lg p-5">
              <div className="flex items-center gap-2 mb-2">
                <div className="w-2 h-2 bg-primary-600 rounded-full"></div>
                <h3 className="font-semibold text-gray-900">Difficulty</h3>
              </div>
              <p className="text-gray-700">Mix of <strong>easy, medium, and hard</strong></p>
            </div>
          </div>

          <div className="mt-6 bg-green-50 border border-green-200 rounded-lg p-4">
            <p className="text-green-900 text-sm">
              <strong>✓ You can navigate back and forth</strong> between questions<br />
              <strong>✓ Take your time</strong> - there's no time limit<br />
              <strong>✓ Answer honestly</strong> - this helps us help you better
            </p>
          </div>
        </div>

        {/* What Happens After */}
        <div className="bg-gradient-to-r from-primary-500 to-purple-500 rounded-2xl shadow-xl p-8 text-white mb-8">
          <h2 className="text-2xl font-bold mb-4">What Happens After the Quiz?</h2>
          <div className="space-y-3">
            <div className="flex items-start gap-3">
              <CheckCircle className="h-6 w-6 flex-shrink-0 mt-0.5" />
              <p className="text-white/95">
                <strong>Instant Results:</strong> See your score, strengths, and areas for improvement immediately
              </p>
            </div>
            <div className="flex items-start gap-3">
              <CheckCircle className="h-6 w-6 flex-shrink-0 mt-0.5" />
              <p className="text-white/95">
                <strong>AI-Powered Insights:</strong> Get personalized feedback and recommendations
              </p>
            </div>
            <div className="flex items-start gap-3">
              <CheckCircle className="h-6 w-6 flex-shrink-0 mt-0.5" />
              <p className="text-white/95">
                <strong>Customized Dashboard:</strong> Access your personalized learning path
              </p>
            </div>
            <div className="flex items-start gap-3">
              <CheckCircle className="h-6 w-6 flex-shrink-0 mt-0.5" />
              <p className="text-white/95">
                <strong>Start Learning:</strong> Begin with Level 1, Module 1 - tailored to your needs
              </p>
            </div>
          </div>
        </div>

        {/* Tips for Success */}
        <div className="bg-white rounded-2xl shadow-xl p-8 mb-8">
          <h2 className="text-2xl font-bold text-gray-900 mb-6">Tips for Success</h2>
          <div className="grid md:grid-cols-2 gap-4">
            <div className="flex items-start gap-3">
              <div className="w-6 h-6 bg-blue-500 text-white rounded-full flex items-center justify-center text-sm font-bold flex-shrink-0">
                1
              </div>
              <p className="text-gray-700"><strong>Be honest</strong> - Don't guess randomly. It's okay not to know!</p>
            </div>
            <div className="flex items-start gap-3">
              <div className="w-6 h-6 bg-blue-500 text-white rounded-full flex items-center justify-center text-sm font-bold flex-shrink-0">
                2
              </div>
              <p className="text-gray-700"><strong>Read carefully</strong> - Take time to understand each question</p>
            </div>
            <div className="flex items-start gap-3">
              <div className="w-6 h-6 bg-blue-500 text-white rounded-full flex items-center justify-center text-sm font-bold flex-shrink-0">
                3
              </div>
              <p className="text-gray-700"><strong>Use your knowledge</strong> - Apply what you already know</p>
            </div>
            <div className="flex items-start gap-3">
              <div className="w-6 h-6 bg-blue-500 text-white rounded-full flex items-center justify-center text-sm font-bold flex-shrink-0">
                4
              </div>
              <p className="text-gray-700"><strong>Stay focused</strong> - Find a quiet place to take the quiz</p>
            </div>
          </div>
        </div>

        {/* CTA Button */}
        <div className="text-center">
          <button
            onClick={() => router.push('/onboarding')}
            className="group inline-flex items-center gap-3 px-8 py-4 bg-gradient-to-r from-primary-600 to-purple-600 text-white rounded-xl hover:from-primary-700 hover:to-purple-700 transition-all duration-300 font-bold text-lg shadow-lg hover:shadow-xl transform hover:scale-105"
          >
            I'm Ready - Start the Quiz
            <ArrowRight className="h-6 w-6 group-hover:translate-x-1 transition-transform" />
          </button>
          <p className="mt-4 text-gray-600 text-sm">
            Takes approximately 15-20 minutes • No time limit • Navigate freely
          </p>
        </div>

        {/* Reassurance */}
        <div className="mt-8 text-center">
          <p className="text-gray-600 italic">
            "Remember: This quiz is designed to help you, not test you. There are no wrong answers - only opportunities to learn!"
          </p>
        </div>
      </div>
    </div>
  );
}
