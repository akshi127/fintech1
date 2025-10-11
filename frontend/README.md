# FinTech Learning Platform - Frontend

Modern Next.js 14 application with TypeScript, Tailwind CSS, and responsive design.

## 🏗️ Architecture

```
frontend/
├── app/
│   ├── page.tsx                    # Welcome/landing page
│   ├── login/page.tsx              # Login page
│   ├── signup/page.tsx             # Signup page
│   ├── onboarding/page.tsx         # Diagnostic quiz
│   ├── dashboard/page.tsx          # Main dashboard
│   ├── learn/[level]/[module]/page.tsx    # Module view
│   ├── lesson/[level]/[module]/[lesson]/page.tsx  # Lesson view
│   ├── quiz/[level]/[module]/page.tsx     # Module quiz
│   ├── layout.tsx                  # Root layout
│   └── globals.css                 # Global styles
├── lib/
│   ├── api.ts                      # API client
│   └── utils.ts                    # Utility functions
├── package.json
├── tailwind.config.js
├── tsconfig.json
└── next.config.js
```

## 🎨 Pages Overview

### Welcome Page (`/`)
- Hero section with platform overview
- Feature cards highlighting adaptive learning
- Curriculum overview (3 levels)
- CTA buttons for signup/login

### Authentication
- **Login** (`/login`): Email/password with JWT
- **Signup** (`/signup`): Registration with auto-redirect to onboarding

### Onboarding (`/onboarding`)
- 20-question diagnostic quiz
- Progress indicator
- Topic badges
- Results screen with strengths/weaknesses

### Dashboard (`/dashboard`)
- Stats cards (level, lessons, quizzes, progress)
- AI insights widget
- Overall progress bar
- Level/module navigation with lock states
- Recent quiz scores
- Strengths/weaknesses sidebar
- Topic mastery charts

### Module View (`/learn/[level]/[module]`)
- Module header with progress
- Lesson list with completion status
- Module quiz (unlocked after all lessons)

### Lesson View (`/lesson/[level]/[module]/[lesson]`)
- Lesson content display
- Topic and difficulty badges
- Key takeaways
- Mark as complete button

### Module Quiz (`/quiz/[level]/[module]`)
- Question-by-question interface
- Progress tracking
- Results screen with:
  - Pass/fail status
  - Topic performance breakdown
  - Strengths/weaknesses
  - AI feedback
  - Next actions

## 🚀 Running the App

### Development
```bash
npm run dev
# Open http://localhost:3000
```

### Build
```bash
npm run build
npm start
```

### Lint
```bash
npm run lint
```

## 🎨 Styling

### Tailwind CSS
- Utility-first CSS framework
- Custom color palette (primary blues/purples)
- Responsive breakpoints
- Custom animations

### Custom Animations
```css
animate-fade-in: Fade in effect
animate-slide-up: Slide up from bottom
animate-unlock: Scale and fade unlock effect
```

### Color Scheme
```javascript
primary: {
  50: '#f0f9ff',
  500: '#0ea5e9',
  600: '#0284c7',
  700: '#0369a1',
}
```

## 🔌 API Integration

### API Client (`lib/api.ts`)

```typescript
// Authentication
authAPI.signup(data)
authAPI.login(email, password)
authAPI.getCurrentUser()

// Profile
profileAPI.getProfile()

// Quiz
quizAPI.getOnboardingQuiz()
quizAPI.submitOnboardingQuiz(answers)
quizAPI.getModuleQuiz(level, module)
quizAPI.submitModuleQuiz(level, module, answers)

// Content
contentAPI.getLevels()
contentAPI.getLesson(level, module, lesson)
contentAPI.markLessonComplete(level, module, lesson)

// Dashboard
dashboardAPI.getStats()
```

### Authentication Flow
1. Login/Signup → Receive JWT token
2. Store token in localStorage
3. Axios interceptor adds token to all requests
4. Protected routes check for token

## 🎯 Key Components

### StatCard
```typescript
<StatCard
  icon={<Icon />}
  title="Title"
  value="Value"
  color="blue|green|purple|orange"
/>
```

### LevelCard
- Expandable level overview
- Module list with progress
- Lock/unlock states
- Click to navigate

### ModuleCard
- Module title and description
- Progress bar
- Lesson count
- Completion badge

### ProgressBar
- Animated width transition
- Gradient colors
- Percentage display

## 🔒 Protected Routes

All routes except `/`, `/login`, `/signup` require authentication:

```typescript
// Middleware checks for token
const token = localStorage.getItem('token');
if (!token) router.push('/login');
```

## 📱 Responsive Design

### Breakpoints
- `sm`: 640px
- `md`: 768px
- `lg`: 1024px
- `xl`: 1280px

### Mobile Optimizations
- Stacked layouts on mobile
- Touch-friendly buttons
- Responsive navigation
- Optimized font sizes

## 🎨 UI/UX Features

### Visual Feedback
- Loading spinners
- Success/error messages
- Hover effects
- Smooth transitions

### Progress Indicators
- Module progress bars
- Overall progress tracking
- Completion badges
- Lock icons for unavailable content

### Animations
- Fade-in on page load
- Slide-up for cards
- Unlock animation for new content
- Progress bar transitions

## 🧪 Testing

```bash
# Run tests
npm test

# E2E tests (if configured)
npm run test:e2e
```

## 🚀 Deployment

### Vercel (Recommended)
```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
vercel

# Production
vercel --prod
```

### Environment Variables
Set in Vercel dashboard:
```
NEXT_PUBLIC_API_URL=https://your-api.com
```

### Build Settings
- Build Command: `npm run build`
- Output Directory: `.next`
- Install Command: `npm install`

## 🔍 Troubleshooting

**API Connection Error:**
- Check `NEXT_PUBLIC_API_URL` in `.env.local`
- Verify backend is running

**Authentication Issues:**
- Clear localStorage
- Check token expiration
- Verify API endpoint

**Styling Not Applied:**
- Run `npm run build` to regenerate Tailwind
- Check Tailwind config includes all files

## 📊 Performance

### Optimization
- Next.js automatic code splitting
- Image optimization with next/image
- Font optimization
- CSS purging with Tailwind

### Metrics
- Lighthouse score: 90+
- First Contentful Paint: < 1.5s
- Time to Interactive: < 3s

## 🛠️ Development Tips

### Hot Reload
Changes auto-reload in dev mode

### TypeScript
- Strict mode enabled
- Type checking on build
- IntelliSense support

### Debugging
```typescript
// Add console logs
console.log('Debug:', data);

// Use React DevTools
// Install browser extension
```

## 📚 Resources

- [Next.js Documentation](https://nextjs.org/docs)
- [Tailwind CSS](https://tailwindcss.com/docs)
- [TypeScript](https://www.typescriptlang.org/docs)
- [Lucide Icons](https://lucide.dev/)
