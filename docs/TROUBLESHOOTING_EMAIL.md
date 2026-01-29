# Email Verification Troubleshooting Checklist

## 🚀 Before You Start

- [ ] Python 3.8+ installed
- [ ] MongoDB running and accessible
- [ ] Backend dependencies installed: `pip install -r requirements.txt`
- [ ] Frontend running on port 3000 (or your configured port)

## ✅ Configuration Checklist

### Step 1: Environment Variables
- [ ] Created `backend/.env` file (copy from `.env.example`)
- [ ] Set `MONGO_URL` to your MongoDB connection
- [ ] Set `DB_NAME` to your database name
- [ ] Set `SECRET_KEY` to a secure random string
- [ ] Set `SMTP_HOST` (e.g., smtp.gmail.com)
- [ ] Set `SMTP_PORT` (usually 587)
- [ ] Set `SMTP_USER` (your email address)
- [ ] Set `SMTP_PASS` (App Password for Gmail, or provider password)
- [ ] Set `EMAIL_FROM` (professional sender email)

### Step 2: SMTP Credentials (Gmail Example)
- [ ] Enabled 2-Step Verification on Google account
- [ ] Visited myaccount.google.com/apppasswords
- [ ] Selected "Mail" and "Windows Computer"
- [ ] Generated App Password (16 characters)
- [ ] Copied without spaces into `SMTP_PASS`
- [ ] NOT using regular Gmail password

### Step 3: Backend Setup
- [ ] Installed all requirements: `pip install -r requirements.txt`
- [ ] `.env` file is in `backend/` directory
- [ ] MongoDB connection works: `echo $MONGO_URL`
- [ ] No syntax errors in `backend/src/server.py`

## 🧪 Testing the Email System

### Test 1: Start Backend Server
```bash
cd backend
python -m uvicorn src.server:app --reload
```

**Expected output:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete
```

- [ ] Backend started successfully
- [ ] No authentication errors
- [ ] No connection errors

### Test 2: Register a Test User
```bash
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "TestPass123!",
    "name": "Test User",
    "role": "user"
  }'
```

**Expected response:**
```json
{
  "token": "eyJhbGc...",
  "user": {
    "email": "test@example.com",
    "email_verified": false,
    ...
  },
  "verification_required": true
}
```

- [ ] Got 200 response (not 400 or 500)
- [ ] `verification_required` is `true`
- [ ] `email_verified` is `false`
- [ ] Got JWT token in response

### Test 3: Check Backend Logs
**If SMTP is configured:**
```
✓ Verification email sent to test@example.com
```

**If SMTP is NOT configured:**
```
[SMTP Not Configured] Verification code for test@example.com: 123456
```

- [ ] See either "Verification email sent" OR "SMTP Not Configured" message
- [ ] If error: note the exact error message for troubleshooting

### Test 4: Check Email Inbox
- [ ] Check test@example.com inbox
- [ ] Check spam/junk folder
- [ ] Look for "NepSafe" email with verification code
- [ ] Code is 6 digits (e.g., 123456)

**Email should contain:**
- [ ] "Welcome to NepSafe!" header
- [ ] 6-digit verification code in large text
- [ ] "24 hours" expiry notice
- [ ] Professional design with emerald green colors

### Test 5: Verify Email
Use the code from the email to verify:

```bash
curl -X POST http://localhost:8000/api/auth/verify-email \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "code": "123456"
  }'
```

**Expected response:**
```json
{
  "message": "Email verified successfully"
}
```

- [ ] Got 200 response
- [ ] Message says "verified successfully"

### Test 6: Check Database
```bash
# Connect to MongoDB and verify user
db.users.findOne({ email: "test@example.com" })

# Should show: "email_verified": true
```

- [ ] `email_verified` changed to `true`
- [ ] `verification_code` field removed/empty

## ❌ Common Problems & Solutions

### Problem: "Failed to send verification email" in logs

**Possible Causes:**
- [ ] SMTP credentials are wrong
  - Solution: Double-check SMTP_USER and SMTP_PASS
  - For Gmail: Use App Password, not regular password

- [ ] SMTP_HOST or SMTP_PORT is wrong
  - Solution: Verify with your email provider
  - Gmail: smtp.gmail.com:587 (TLS)
  - Outlook: smtp.office365.com:587

- [ ] Firewall/Network blocking SMTP
  - Solution: Try port 465 instead of 587 (SSL instead of TLS)
  - Or check with your ISP if SMTP is blocked

- [ ] Email account has restrictions
  - Solution: For Gmail, enable "Less secure app access"
  - Or use an App Password instead

### Problem: "Invalid verification code" when trying to verify

- [ ] Entered wrong code
  - Solution: Copy exactly from email, including leading zeros

- [ ] Code already used or expired
  - Solution: Request resend verification

- [ ] Email field doesn't match
  - Solution: Ensure email matches exactly (lowercase)

### Problem: Email not received in inbox

- [ ] Check spam/junk folder
  - Solution: If found, mark as "Not Spam"

- [ ] Email never sent (no code in logs)
  - Solution: Check SMTP configuration is correct

- [ ] Email went to wrong address
  - Solution: Check SMTP_USER in .env is correct

### Problem: Backend won't start

- [ ] Error: "ModuleNotFoundError: No module named 'smtplib'"
  - Solution: Run `pip install -r requirements.txt`

- [ ] Error: "MONGO_URL not set"
  - Solution: Add MONGO_URL to backend/.env

- [ ] Error: "SECRET_KEY not set"
  - Solution: Add SECRET_KEY to backend/.env

## 📋 Final Verification

Before considering it complete:

- [ ] User registration works
- [ ] Verification email sent successfully
- [ ] Email received in inbox (not spam)
- [ ] Code verification works
- [ ] Database shows `email_verified: true`
- [ ] Can login with verified email
- [ ] Can resend verification code
- [ ] Error handling works (wrong code rejects)

## 🆘 Still Having Issues?

Check these files in order:

1. **docs/EMAIL_VERIFICATION_SETUP.md** - Comprehensive setup guide
2. **docs/SMTP_PROVIDERS.md** - Provider-specific instructions
3. **backend/src/server.py** - Look at lines 303-368 for email function
4. **backend/.env** - Verify all SMTP variables are set

## 🔍 Debug Mode

To see detailed logs:

```bash
# In backend/.env, add:
LOG_LEVEL=DEBUG

# Then run:
python -m uvicorn src.server:app --reload --log-level debug
```

This will show detailed information about:
- Database operations
- Email sending attempts
- SMTP connection details
- Authentication attempts

---

**Remember:** Check backend console output - that's where the verification codes appear in development mode!
