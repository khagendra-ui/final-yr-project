# 🧪 Quick Test Guide - Email Verification

## Test It Right Now (5 Minutes)

### Step 1: Get Your Database Code
```bash
# Open MongoDB
mongosh

# Run this:
db.users.findOne({ email: "your-email@example.com" })

# Look for the "verification_code" field
# Copy it (should be 6 digits like: 123456)
```

### Step 2: Clear Browser Data
```bash
# In browser console:
localStorage.clear()
sessionStorage.clear()
location.reload()
```

### Step 3: Register
1. Open your app (http://localhost:3000)
2. Click "Sign Up"
3. Fill in:
   - Name: Test User
   - Email: test@example.com
   - Password: TestPass123!
   - Role: user
4. Click "Sign Up" button

### Step 4: You'll See This
```
🔒 Account created — please verify your email
```

A modal appears saying:
```
Email verification required
We sent a 6-digit code to test@example.com. 
Enter it below to continue.
```

### Step 5: Enter Your Code
1. Paste the 6-digit code from database
2. Click "Verify Email"

### Step 6: Success! 🎉
You should see:
```
✅ Email verified! You are now logged in.
```

Then:
- Modal closes ✅
- You're logged in ✅
- Redirected to dashboard ✅

---

## Expected Behavior

### After Registration
✅ Verification modal appears  
✅ Shows email address  
✅ Input field for code  
✅ Verify button enabled  
✅ Resend button available  

### After Entering Code
✅ "Verifying..." loading state  
✅ Success message appears  
✅ Modal closes automatically  
✅ Logged into dashboard  
✅ Can access protected pages  

### Database Updated
```bash
# Before verification:
{ email: "test@example.com", email_verified: false, verification_code: "123456" }

# After verification:
{ email: "test@example.com", email_verified: true, verification_code: "" }
```

---

## Common Test Scenarios

### Scenario 1: Valid Code
```
Enter: 123456 (correct code from DB)
Result: ✅ Logged in successfully
```

### Scenario 2: Invalid Code
```
Enter: 000000 (wrong code)
Result: ❌ Error: "Invalid verification code"
```

### Scenario 3: Empty Code
```
Enter: (nothing)
Result: ❌ Button disabled, can't submit
```

### Scenario 4: Resend Code
```
Click: "Resend" button
Result: ✅ New code generated in console
```

---

## Backend Logs to Check

When you register:
```
[SMTP Not Configured] Verification code for test@example.com: 123456
```

When you verify:
```
✓ Verification email sent to test@example.com
(if SMTP configured)
```

---

## Frontend Checks

### Browser Console (Press F12)
1. No errors in console
2. No network errors
3. Token saved in localStorage

### Network Tab (F12)
1. POST /api/auth/register → 200
2. POST /api/auth/verify-email → 200

### Application Tab (F12 > Application)
1. localStorage contains "token"
2. localStorage contains "user"

---

## If Something Goes Wrong

### Problem: "User not found"
- Check email in database
- Ensure you're using same email

### Problem: "Invalid verification code"
- Get code from database again
- Verify it's exactly 6 digits
- No spaces or dashes

### Problem: Modal doesn't close
- Check browser console for errors
- Restart both backend and frontend
- Clear localStorage

### Problem: Not redirected to dashboard
- Check if onSuccess is called
- Check localStorage has token
- Verify user object is valid

---

## Quick Commands

```bash
# Get verification code
mongosh
db.users.findOne({email:"test@example.com"}).verification_code

# See all users
db.users.find()

# Clear all users (fresh start)
db.users.deleteMany({})

# Check if user is verified
db.users.findOne({email:"test@example.com"}).email_verified
```

---

## Test Checklist

- [ ] Registration works
- [ ] Verification modal appears
- [ ] Code input accepts 6 digits
- [ ] Verify button works with correct code
- [ ] Error shown with wrong code
- [ ] Success message appears
- [ ] Modal closes after verification
- [ ] Redirected to dashboard
- [ ] Can access protected pages
- [ ] localStorage has token
- [ ] Database shows email_verified: true

---

## With Real Email (If Configured)

Instead of Step 1:
```
1. Register
2. Check your email inbox
3. Copy code from email
4. Return to modal and paste
5. Done! Logged in ✅
```

---

**Status**: Ready to test!  
**Time**: 5 minutes  
**Result**: Professional email verification working! 🎉
