# Email Verification Setup Guide - SMTP Configuration

## Overview
NepSafe now has a complete email verification system using SMTP. When users register, they receive a professional verification email with a 6-digit code.

## How It Works

1. **User Registration** → Generates verification code → Sends email via SMTP
2. **User receives email** → Contains verification code
3. **User enters code** → Email marked as verified in database
4. **Can resend code** → If first email is missed

## Setup Instructions

### Step 1: Choose an Email Provider

#### Option A: Gmail (Recommended for Testing)
1. Go to [myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords)
2. Create an **App Password** for "Mail" and "Windows Computer"
3. Copy the 16-character password

#### Option B: Microsoft Outlook/Office 365
- SMTP Host: `smtp.office365.com`
- Port: `587`
- Username: Your full email address
- Password: Your account password

#### Option C: SendGrid (Production Recommended)
- SMTP Host: `smtp.sendgrid.net`
- Port: `587`
- Username: `apikey`
- Password: Your SendGrid API key

#### Option D: Mailgun
- SMTP Host: `smtp.mailgun.org`
- Port: `587`
- Username: `postmaster@your-domain.mailgun.org`
- Password: Your Mailgun password

### Step 2: Configure Environment Variables

Edit `backend/.env` file with your SMTP credentials:

```env
# SMTP Email Configuration
SMTP_HOST=smtp.gmail.com          # Your email provider's SMTP host
SMTP_PORT=587                     # Usually 587 (TLS) or 465 (SSL)
SMTP_USER=your-email@gmail.com    # Your email address
SMTP_PASS=xxxx xxxx xxxx xxxx    # Your app password (not regular password for Gmail)
EMAIL_FROM=noreply@nepsafe.com    # From address shown in emails
```

### Step 3: Verify Configuration

1. Start the backend server:
```bash
cd backend
pip install -r requirements.txt
python -m uvicorn src.server:app --reload
```

2. Test email sending by registering a new user via the API:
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

3. Check:
   - Backend logs for confirmation message: "✓ Verification email sent to test@example.com"
   - Or if SMTP not configured: "[SMTP Not Configured] Verification code for test@example.com: 123456"
   - User's inbox for the verification email

### Step 4: Frontend Integration

The frontend already has email verification support. After registration:

1. User gets `verification_required: true` in response
2. AuthModal shows verification code input
3. User enters 6-digit code
4. Code is sent to `/api/auth/verify-email` endpoint

## Email Features

✓ **Professional HTML Template** - Brand-colored, responsive design  
✓ **Fallback Plain Text** - Works even if HTML can't render  
✓ **24-hour Code Expiry** - Security feature (can be adjusted)  
✓ **Development Mode** - Prints codes to console if SMTP not configured  
✓ **Error Logging** - Tracks email send failures  
✓ **Resend Endpoint** - `/api/auth/resend-verification` endpoint available  

## API Endpoints

### Register User
```
POST /api/auth/register
Body: {
  "email": "user@example.com",
  "password": "SecurePass123!",
  "name": "John Doe",
  "role": "user" | "hotel_owner"
}
Response: {
  "token": "jwt_token...",
  "user": {...},
  "verification_required": true
}
```

### Verify Email
```
POST /api/auth/verify-email
Body: {
  "email": "user@example.com",
  "code": "123456"
}
Response: {
  "message": "Email verified successfully"
}
```

### Resend Verification Code
```
POST /api/auth/resend-verification
Body: {
  "email": "user@example.com"
}
Response: {
  "message": "Verification code sent"
}
```

## Troubleshooting

### Email Not Sending
- ✓ Check SMTP credentials in `.env` are correct
- ✓ Ensure you're using App Password (not regular password) for Gmail
- ✓ Verify SMTP_HOST and SMTP_PORT match your provider
- ✓ Check backend logs for specific error message

### Code Not Reaching User
- ✓ Check spam/junk folder
- ✓ Verify EMAIL_FROM address looks professional
- ✓ For Gmail, enable "Less secure app access" (if not using App Password)
- ✓ Check SMTP provider's sending limits

### Connection Timeout
- ✓ SMTP_PORT might be wrong (try 587 for TLS or 465 for SSL)
- ✓ Firewall may be blocking SMTP (contact ISP)
- ✓ SMTP_HOST might be incorrect

## Production Recommendations

1. **Use a Dedicated Email Service** - SendGrid, Mailgun, or AWS SES
2. **Set Strong SECRET_KEY** in `.env`
3. **Enable Rate Limiting** - Already configured in backend
4. **Monitor Email Delivery** - Check provider's dashboard for bounces
5. **Add Email Templates** - Create more email types (password reset, notifications)
6. **Implement Retry Logic** - For failed sends (already in background tasks)

## Security Notes

⚠️ **Never commit `.env` file to Git** - Use `.env.example` for templates  
⚠️ **Don't hardcode credentials** - Always use environment variables  
⚠️ **Use App Passwords** - For Gmail and Microsoft accounts  
⚠️ **Keep SMTP_PASS secret** - Treat like passwords  
⚠️ **Enable 2FA** - On email account for extra security  

## Next Steps

1. Configure SMTP credentials in `backend/.env`
2. Test with a registration request
3. Verify email arrives in inbox
4. Test the verify-email endpoint with the code from email
5. Confirm user.email_verified becomes true in database

For issues, check backend logs: `python -m uvicorn src.server:app --reload`
