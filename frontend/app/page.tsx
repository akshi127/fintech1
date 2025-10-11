'use client';

import { useRouter } from 'next/navigation';
import { 
  TrendingUp, 
  Brain, 
  Target, 
  Award, 
  Lock, 
  Zap,
  BookOpen,
  BarChart3
} from 'lucide-react';

export default function WelcomePage() {
  const router = useRouter();

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-purple-50">
      {/* Navigation */}
      <nav className="bg-white/80 backdrop-blur-sm shadow-sm sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center h-16">
            <div className="flex items-center space-x-2">
              <TrendingUp className="h-8 w-8 text-primary-600" />
              <span className="text-2xl font-bold bg-gradient-to-r from-primary-600 to-purple-600 bg-clip-text text-transparent">
                FinTech Academy
              </span>
            </div>
            <div className="flex space-x-4">
              <button
                onClick={() => router.push('/login')}
                className="px-4 py-2 text-gray-700 hover:text-primary-600 font-medium transition"
              >
                Login
              </button>
              <button
                onClick={() => router.push('/signup')}
                className="px-6 py-2 bg-primary-600 text-white rounded-lg hover:bg-primary-700 transition shadow-md hover:shadow-lg"
              >
                Get Started
              </button>
            </div>
          </div>
        </div>
      </nav>

      {/* Hero Section */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20">
        <div className="text-center animate-fade-in">
          <h1 className="text-5xl md:text-6xl font-bold text-gray-900 mb-6">
            Master FinTech with
            <span className="block bg-gradient-to-r from-primary-600 to-purple-600 bg-clip-text text-transparent">
              AI-Powered Adaptive Learning
            </span>
          </h1>
          <p className="text-xl text-gray-600 mb-8 max-w-3xl mx-auto">
            Personalized learning journey through payments, blockchain, AI, and the future of finance.
            Start from the foundations and progress at your own pace.
          </p>
          <button
            onClick={() => router.push('/signup')}
            className="px-8 py-4 bg-primary-600 text-white text-lg rounded-lg hover:bg-primary-700 transition shadow-lg hover:shadow-xl transform hover:scale-105"
          >
            Start Learning Free
          </button>
        </div>

        {/* Feature Cards */}
        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6 mt-20">
          <FeatureCard
            icon={<Brain className="h-8 w-8" />}
            title="AI-Adaptive"
            description="Personalized learning path based on your strengths and weaknesses"
          />
          <FeatureCard
            icon={<Target className="h-8 w-8" />}
            title="Topic-Specific"
            description="Dynamic thresholds for each FinTech domain ensure true mastery"
          />
          <FeatureCard
            icon={<BarChart3 className="h-8 w-8" />}
            title="Real-Time Progress"
            description="Track your journey with detailed analytics and insights"
          />
          <FeatureCard
            icon={<Award className="h-8 w-8" />}
            title="Structured Path"
            description="3 levels, 12 modules, 60+ lessons from beginner to advanced"
          />
        </div>
      </section>

      {/* How It Works */}
      <section className="bg-white py-20">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <h2 className="text-4xl font-bold text-center mb-12">How It Works</h2>
          <div className="grid md:grid-cols-3 gap-8">
            <StepCard
              number="1"
              title="Diagnostic Quiz"
              description="Take a 20-question onboarding quiz to assess your current knowledge across all FinTech topics"
              icon={<BookOpen className="h-6 w-6" />}
            />
            <StepCard
              number="2"
              title="Personalized Journey"
              description="Get a customized learning path with mandatory, optional, and fast-track lessons based on your profile"
              icon={<Zap className="h-6 w-6" />}
            />
            <StepCard
              number="3"
              title="Adaptive Progression"
              description="Master each module with topic-specific thresholds. Progress unlocks new levels and content"
              icon={<Lock className="h-6 w-6" />}
            />
          </div>
        </div>
      </section>

      {/* Curriculum Overview */}
      <section className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20">
        <h2 className="text-4xl font-bold text-center mb-12">Learning Path</h2>
        <div className="space-y-6">
          <LevelCard
            level="1"
            title="Beginner: Foundations of FinTech"
            modules={[
              'Introduction to FinTech',
              'Digital Payments and Wallets',
              'Banking in the Digital Era',
              'Financial Literacy Essentials',
            ]}
            color="blue"
          />
          <LevelCard
            level="2"
            title="Intermediate: Applied FinTech Concepts"
            modules={[
              'Digital Lending and Credit',
              'Blockchain and Cryptocurrencies',
              'RegTech and Compliance',
              'Cybersecurity in FinTech',
            ]}
            color="purple"
          />
          <LevelCard
            level="3"
            title="Advanced: Innovation & Intelligence"
            modules={[
              'AI and Machine Learning in FinTech',
              'Big Data and Analytics',
              'InsurTech and WealthTech',
              'Future of FinTech and Global Trends',
            ]}
            color="pink"
          />
        </div>
      </section>

      {/* CTA Section */}
      <section className="bg-gradient-to-r from-primary-600 to-purple-600 py-20">
        <div className="max-w-4xl mx-auto text-center px-4">
          <h2 className="text-4xl font-bold text-white mb-6">
            Ready to Transform Your FinTech Knowledge?
          </h2>
          <p className="text-xl text-white/90 mb-8">
            Join thousands of learners mastering the future of finance
          </p>
          <button
            onClick={() => router.push('/signup')}
            className="px-8 py-4 bg-white text-primary-600 text-lg rounded-lg hover:bg-gray-100 transition shadow-lg hover:shadow-xl transform hover:scale-105 font-semibold"
          >
            Start Your Journey Today
          </button>
        </div>
      </section>

      {/* Footer */}
      <footer className="bg-gray-900 text-white py-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 text-center">
          <div className="flex items-center justify-center space-x-2 mb-4">
            <TrendingUp className="h-6 w-6" />
            <span className="text-xl font-bold">FinTech Academy</span>
          </div>
          <p className="text-gray-400">
            © 2024 FinTech Academy. All rights reserved.
          </p>
        </div>
      </footer>
    </div>
  );
}

function FeatureCard({ icon, title, description }: any) {
  return (
    <div className="bg-white p-6 rounded-xl shadow-md hover:shadow-lg transition transform hover:-translate-y-1">
      <div className="text-primary-600 mb-4">{icon}</div>
      <h3 className="text-xl font-semibold mb-2">{title}</h3>
      <p className="text-gray-600">{description}</p>
    </div>
  );
}

function StepCard({ number, title, description, icon }: any) {
  return (
    <div className="relative">
      <div className="bg-primary-100 rounded-full w-12 h-12 flex items-center justify-center mb-4">
        <span className="text-primary-600 font-bold text-xl">{number}</span>
      </div>
      <h3 className="text-xl font-semibold mb-2 flex items-center gap-2">
        {icon}
        {title}
      </h3>
      <p className="text-gray-600">{description}</p>
    </div>
  );
}

function LevelCard({ level, title, modules, color }: any) {
  const colorClasses = {
    blue: 'from-blue-500 to-blue-600',
    purple: 'from-purple-500 to-purple-600',
    pink: 'from-pink-500 to-pink-600',
  };

  return (
    <div className="bg-white rounded-xl shadow-md overflow-hidden hover:shadow-lg transition">
      <div className={`bg-gradient-to-r ${colorClasses[color as keyof typeof colorClasses]} p-6 text-white`}>
        <div className="flex items-center gap-3">
          <div className="bg-white/20 rounded-full px-4 py-1 text-sm font-semibold">
            Level {level}
          </div>
          <h3 className="text-2xl font-bold">{title}</h3>
        </div>
      </div>
      <div className="p-6">
        <div className="grid md:grid-cols-2 gap-3">
          {modules.map((module: string, idx: number) => (
            <div key={idx} className="flex items-center gap-2 text-gray-700">
              <div className="w-2 h-2 bg-primary-500 rounded-full"></div>
              <span>{module}</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
