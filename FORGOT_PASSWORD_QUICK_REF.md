# Forgot Password - Quick Reference

## What's New ✨

### Backend Endpoints
- **POST `/api/auth/forgot-password`** - Send reset code to email
- **POST `/api/auth/reset-password`** - Reset password with code

### Frontend Changes
- Added "Forgot Password?" link in login form
- Added forgot password modal with 2-step flow
- Email entry → Code + new password entry → Success

### Email Sending
- Professional HTML email template
- Red/pink gradient header
- Security warning about unauthorized requests
- 24-hour expiry on reset codes

---

## How to Use

### For Users
1. Click "Forgot Password?" on login page
2. Enter your email address
3. Check email for reset code
4. Enter code + new password twice
5. Done! Login with new password

### For Developers

#### Test Forgot Password API
```javascript
// Step 1: Request reset code
const email = { email: 'test@example.com' };
const response1 = await axios.post('/api/auth/forgot-password', email);

// Check email for code (or check logs if SMTP not configured)
// Use code from email or from logs

// Step 2: Reset password
const resetData = {
  email: 'test@example.com',
  code: '123456',
  new_password: 'NewPassword123'
};
const response2 = await axios.post('/api/auth/reset-password', resetData);
```

#### Test from Frontend
1. Open app on http://localhost:3000
2. Click Login
3. Click "Forgot Password?"
4. Enter your test email
5. Check browser console or docker logs for code
6. Enter code + new password
7. See success message

---

## Configuration

### SMTP Setup (Already Configured)
```yaml
# docker-compose.yml - backend service
environment:
  SMTP_HOST: smtp.gmail.com
  SMTP_PORT: 587
  SMTP_USER: khagendrat971@gmail.com
  SMTP_PASS: fldg cldv qdvo aujm
  EMAIL_FROM: khagendrat971@gmail.com
```

### If Testing Without SMTP
Reset codes will appear in logs:
```
[SMTP Not Configured] Password reset code for test@example.com: 123456
```

---

## Files Modified/Created

### Backend
- `backend/src/server.py`
  - Added `send_password_reset_email()` function (lines 383-449)
  - Added `/auth/forgot-password` endpoint (lines 593-611)
  - Added `/auth/reset-password` endpoint (lines 616-655)

### Frontend
- `frontend/src/components/AuthModal.jsx`
  - Added forgot password state variables
  - Added `handleForgotPasswordEmail()` function
  - Added `handleResetPassword()` function
  - Added forgot password modal UI
  - Added "Forgot Password?" link in login form

### Documentation
- `FORGOT_PASSWORD.md` - Comprehensive feature documentation
- `FORGOT_PASSWORD_QUICK_REF.md` - This file

---

## Key Features

✅ **Secure:** 6-digit codes, 24-hour expiry, bcrypt password hashing
✅ **Professional Email:** HTML template with gradient header & security warning
✅ **User-Friendly:** 2-step process, clear error messages, back button
✅ **Logging:** Detailed console/file logging for debugging
✅ **Error Handling:** Validates code, checks expiry, prevents reuse
✅ **Accessible:** Works with all user roles (user, hotel_owner, admin)

---

## Testing Scenarios

### Scenario 1: Successful Reset
1. Request reset → ✅ Email sent
2. Enter code → ✅ Code valid
3. Enter passwords → ✅ Passwords match
4. Submit → ✅ Password updated, can login

### Scenario 2: Invalid Code
1. Request reset → ✅ Email sent
2. Enter wrong code → ❌ "Invalid reset code"

### Scenario 3: Expired Code
1. Request reset → ✅ Email sent
2. Wait 24+ hours
3. Enter code → ❌ "Reset code expired"

### Scenario 4: Mismatched Passwords
1. Request reset → ✅ Email sent
2. Enter code → ✅ Code valid
3. Enter different passwords → ❌ "Passwords do not match"

### Scenario 5: Email Not Registered
1. Request reset with fake email → ❌ "Failed to send reset code"

---

## Debugging

### Check Email Sending
```bash
# View Docker logs for email sending
docker-compose logs backend | grep "email sent"
docker-compose logs backend | grep "Password reset"
```

### Check Reset Code Storage
```bash
# Connect to MongoDB
mongo -u root -p example

# Find user and check reset fields
db.users.findOne({ email: 'test@example.com' })

# Should show:
# password_reset_code: "123456"
# password_reset_expiry: ISODate("2024-01-15T...")
```

### Frontend Debugging
```javascript
// In browser console, check what's being sent
axios.post('/api/auth/forgot-password', { email: 'test@example.com' })
  .then(r => console.log('Success:', r.data))
  .catch(e => console.error('Error:', e.response.data))
```

---

## Performance

- **Email Sending:** Background task (doesn't block response)
- **Code Generation:** Instant (< 1ms)
- **Password Hashing:** Bcrypt (~ 100-500ms)
- **Database Updates:** Async/await (< 100ms)

---

## Security Notes

- ✅ Reset codes are short-lived (24 hours)
- ✅ Passwords are never logged or sent in plain text
- ✅ Reset code is cleared after successful reset
- ✅ Email verification confirms user owns account
- ⚠️ Future: Add rate limiting to prevent abuse
- ⚠️ Future: Add IP-based verification for suspicious resets

---

## Troubleshooting

### "Failed to send reset code"
**Cause:** Email not registered
**Fix:** Make sure you're using the correct email address

### "Invalid reset code"
**Cause:** Wrong code entered
**Fix:** Copy code directly from email, check for typos

### "Reset code expired"
**Cause:** More than 24 hours have passed
**Fix:** Request a new reset code

### No email received
**Cause:** SMTP not configured or email in spam
**Fix:** Check docker logs for code, check spam folder, verify SMTP settings

### "Passwords do not match"
**Cause:** Typed differently or space included
**Fix:** Clear both fields and re-enter carefully

---

## Support

For issues, check:
1. Docker logs: `docker-compose logs backend`
2. MongoDB data: Verify user document structure
3. Frontend console: Check for API response errors
4. Network tab: Verify requests reach backend
5. Documentation: See FORGOT_PASSWORD.md for detailed info
