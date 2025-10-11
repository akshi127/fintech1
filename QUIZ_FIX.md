# Quiz Scoring Fix

## Quick Fix Applied

The quiz scoring has been fixed to:
1. Match answers by question ID (not position)
2. Compare answers case-insensitively
3. Write debug output to file for troubleshooting

## To Test:

1. **Restart backend:**
   ```bash
   # Press Ctrl+C in backend terminal
   py main.py
   ```

2. **Take quiz and submit**

3. **Check debug file:**
   ```
   c:\Users\akshi\fintech1\backend\quiz_debug.txt
   ```

This file will show exactly what's being compared and why scores are what they are.

## If Still Getting Wrong Score:

Share the contents of `quiz_debug.txt` file - it will show:
- What answers were received
- What the correct answers are
- Whether they match
- Why the score is what it is
