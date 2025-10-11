# 🤖 Chatbot Quick Start

## ⚡ 5-Minute Setup

### 1. Get OpenAI API Key
1. Visit https://platform.openai.com/api-keys
2. Sign up or login
3. Click "Create new secret key"
4. Copy the key (starts with `sk-`)

### 2. Configure Backend
Edit `backend/.env`:
```env
OPENAI_API_KEY=sk-your-actual-key-here
```

### 3. Restart Backend
```bash
cd backend
venv\Scripts\activate
python main.py
```

### 4. Test It!
1. Open http://localhost:3000
2. Login to your account
3. Click the AI button (bottom-right)
4. Ask: "What is blockchain?"

## ✅ Verification Checklist

- [ ] OpenAI API key added to `.env`
- [ ] Backend restarted
- [ ] Frontend running
- [ ] Chatbot button visible
- [ ] Messages sending/receiving
- [ ] Suggestions loading

## 🎯 Key Features

### Context Awareness
The chatbot knows:
- Your current level and module
- Your strengths and weaknesses
- Your topic mastery scores
- The lesson you're studying

### Smart Responses
- Explains FinTech concepts clearly
- Provides examples and analogies
- Adapts to your learning level
- Suggests relevant questions

### Conversation History
- Saves all messages
- Maintains context across sessions
- Can be cleared anytime

## 💡 Try These Questions

**Concept Explanations:**
- "What is blockchain?"
- "How do digital payments work?"
- "Explain RegTech in simple terms"

**Learning Help:**
- "I'm stuck on this lesson"
- "Can you explain this topic differently?"
- "What should I focus on?"

**Progress Tracking:**
- "How am I doing?"
- "What are my strengths?"
- "What should I study next?"

## 🔧 Troubleshooting

### Chatbot Not Responding?
1. Check `.env` has `OPENAI_API_KEY`
2. Verify API key is valid
3. Check backend console for errors
4. Try fallback mode (works without OpenAI)

### Slow Responses?
- Normal: 2-5 seconds
- Check internet connection
- Verify OpenAI API status

### Context Not Working?
- Ensure you're logged in
- Complete onboarding quiz first
- Check you're on dashboard or lesson page

## 💰 Cost Estimate

**Per Message:**
- Average: $0.001-0.002
- ~500-1000 tokens

**Monthly (1000 users, 10 msgs/day):**
- ~$225/month
- Very affordable!

## 🚀 Next Steps

1. **Read Full Guide:** `CHATBOT_INTEGRATION_GUIDE.md`
2. **Customize Prompts:** Edit `chatbot_service.py`
3. **Style Widget:** Modify `ChatbotWidget.tsx`
4. **Monitor Usage:** Track tokens and costs
5. **Add Features:** Implement advanced capabilities

## 📞 Need Help?

- Check `CHATBOT_INTEGRATION_GUIDE.md` for detailed docs
- Review backend logs: `backend/` console
- Check browser console: F12 → Console
- Test API: http://localhost:8000/docs

## 🎉 You're Ready!

The chatbot is now fully integrated and ready to help your learners master FinTech concepts. Enjoy! 🚀
