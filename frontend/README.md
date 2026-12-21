# FinTech Learning Platform — Frontend

Next.js 14 (App Router), TypeScript, and Tailwind CSS frontend for the FinTech Adaptive Learning Platform.

## Setup

```bash
npm install
cp .env.local.example .env.local
```

Configure `.env.local`:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Scripts

```bash
npm run dev     # Start dev server (http://localhost:3000)
npm run build   # Production build
npm start       # Start production server
npm run lint    # Run ESLint
```

## Project Structure

```text
frontend/
├── app/
│   ├── page.tsx                                  # Landing page
│   ├── login/page.tsx                            # Login
│   ├── signup/page.tsx                           # Signup
│   ├── onboarding/
│   │   ├── intro/page.tsx                        # Onboarding intro
│   │   └── page.tsx                              # Diagnostic quiz
│   ├── topic-selection/page.tsx                  # Preferred topic selection
│   ├── dashboard/page.tsx                        # Levels, progress, and stats
│   ├── learn/[level]/[module]/
│   │   ├── page.tsx                              # Module overview & lesson list
│   │   └── [lesson]/page.tsx                     # Lesson view
│   ├── lesson/[level]/[module]/[lesson]/page.tsx # Enhanced lesson view
│   └── quiz/[level]/[module]/page.tsx            # Module quiz & results
├── components/
│   ├── ChatbotWidget.tsx                         # AI tutor chat widget
│   └── EnhancedLessonViewer.tsx                  # Rich lesson viewer
└── lib/
    ├── api.ts                                    # Backend API client
    └── utils.ts                                  # Shared helpers
```

## Deployment

- **Install Command:** `npm install`
- **Build Command:** `npm run build`
- **Output Directory:** `.next`
- **Environment Variable:** `NEXT_PUBLIC_API_URL=<backend-api-url>`
