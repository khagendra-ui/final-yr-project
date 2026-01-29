# Email Verification System - Complete Documentation

## 📚 Documentation Overview

The NepSafe email verification system is fully documented with multiple guides:

| Document | Purpose |
|----------|---------|
| **EMAIL_VERIFICATION_SETUP.md** | Step-by-step setup instructions |
| **SMTP_PROVIDERS.md** | Configuration for popular email providers |
| **TROUBLESHOOTING_EMAIL.md** | Common issues and solutions |
| **EMAIL_VERIFICATION_FLOW.md** | Visual flow diagrams |
| **CODE_EXAMPLES.md** | API examples and code snippets |
| **SMTP_IMPLEMENTATION_SUMMARY.md** | What was implemented |

## 🚀 Quick Start (5 Minutes)

### 1. Get Gmail App Password (1 min)
```
1. Visit: https://myaccount.google.com/apppasswords
2. Select "Mail" and "Windows Computer"
3. Copy the 16-character password
```

### 2. Configure Backend (1 min)
Edit `backend/.env`:
```env
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASS=xxxx xxxx xxxx xxxx
EMAIL_FROM=noreply@nepsafe.com
```

### 3. Start Backend (1 min)
```bash
cd backend
python -m uvicorn src.server:app --reload
```

### 4. Test Registration (1 min)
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

### 5. Check Email
- Look in test@example.com inbox
- Copy the 6-digit code
- Submit via `/api/auth/verify-email` endpoint

✅ **Done!** Email verification is working!

## 📧 What Happens

1. **User Registers** → Backend generates 6-digit code
2. **Email Sent** → Professional HTML email with code
3. **User Receives** → Code appears in inbox
4. **User Verifies** → Submits code to backend
5. **Account Activated** → Email marked as verified in database

## 🔧 System Components

### Backend
- **Framework**: FastAPI (Python)
- **Database**: MongoDB
- **Email**: SMTP (supports any provider)
- **Security**: bcrypt (passwords), JWT (tokens)

### Email Template
- Professional HTML design
- NepSafe brand colors (emerald green)
- Mobile-responsive layout
- Plain-text fallback
- 24-hour expiry notice

### API Endpoints
```
POST /api/auth/register            → Register + send email
POST /api/auth/verify-email        → Verify code
POST /api/auth/resend-verification → Resend code
```

## 📋 Files Changed/Created

### Modified
- `backend/src/server.py` - Enhanced email function (lines 303-368)

### Created
- `backend/.env` - Configuration (copy `.env.example`)
- `backend/.env.example` - Template
- `docs/EMAIL_VERIFICATION_SETUP.md` - Setup guide
- `docs/SMTP_PROVIDERS.md` - Provider reference
- `docs/TROUBLESHOOTING_EMAIL.md` - Troubleshooting
- `docs/EMAIL_VERIFICATION_FLOW.md` - Flow diagrams
- `docs/CODE_EXAMPLES.md` - Code examples
- `SMTP_IMPLEMENTATION_SUMMARY.md` - Implementation details

## 🔐 Security Features

✓ 6-digit codes (1 million combinations)  
✓ 24-hour code expiry  
✓ Single-use codes  
✓ Password hashing (bcrypt)  
✓ JWT authentication  
✓ TLS/SSL SMTP encryption  
✓ Rate limiting (120 req/60sec)  
✓ Security headers (CSP, X-Frame-Options, etc.)  

## 🌍 Supported Email Providers

### Testing
- **Gmail** - Free, reliable, recommended for dev
- **Mailtrap** - Testing only (fake emails)

### Production
- **SendGrid** - Professional service, free tier available
- **Mailgun** - Developer-friendly
- **AWS SES** - Scalable, cost-effective
- **Brevo** - EU-friendly, good support
- **Postmark** - Premium option

See `docs/SMTP_PROVIDERS.md` for configuration details.

## 📱 Frontend Integration

Frontend already supports:
- Email input during registration
- Verification code modal
- Code submission handling
- Resend verification link
- Error messages and toasts

Located in: `frontend/src/components/AuthModal.jsx`

## 🧪 Testing Verification

### Development Mode (No SMTP)
If SMTP not configured, codes print to console:
```
[SMTP Not Configured] Verification code for test@example.com: 123456
```

### With Gmail
1. Email arrives in inbox within seconds
2. Code valid for 24 hours
3. Can resend code if needed

### With Mailtrap (Testing)
- Sandbox service
- Emails never reach real users
- Good for testing email content

## 📊 Database Schema

User document after registration:
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "email": "user@example.com",
  "password": "$2b$12$hashedpassword...",
  "name": "User Name",
  "role": "user",
  "email_verified": false,
  "verification_code": "123456",
  "created_at": "2024-01-24T12:00:00.000Z"
}
```

After verification:
```json
{
  ...same...
  "email_verified": true,
  "verification_code": ""  // removed
}
```

## 🎯 Next Steps

### Immediate
1. ✅ Configure SMTP in `backend/.env`
2. ✅ Test email sending with registration
3. ✅ Verify code works

### Short Term
- Add password reset emails
- Add welcome email
- Customize email templates
- Test with production provider

### Long Term
- Add email preferences
- Implement email templates in database
- Add more email types (notifications, alerts)
- Set up email analytics

## 🆘 Common Issues

**Problem**: Email not received
- **Solution**: Check spam folder, verify SMTP settings

**Problem**: Code doesn't work
- **Solution**: Ensure exact match, check expiry (24 hours)

**Problem**: Backend won't start
- **Solution**: Check Python dependencies, verify `.env` exists

**Problem**: SMTP connection error
- **Solution**: Verify host/port, check credentials

See `docs/TROUBLESHOOTING_EMAIL.md` for detailed troubleshooting.

## 📖 Documentation Files

### Start Here
1. [EMAIL_VERIFICATION_SETUP.md](./docs/EMAIL_VERIFICATION_SETUP.md) - Complete setup guide

### Reference
2. [SMTP_PROVIDERS.md](./docs/SMTP_PROVIDERS.md) - Provider configurations
3. [EMAIL_VERIFICATION_FLOW.md](./docs/EMAIL_VERIFICATION_FLOW.md) - Visual flows
4. [CODE_EXAMPLES.md](./docs/CODE_EXAMPLES.md) - Code snippets

### Support
5. [TROUBLESHOOTING_EMAIL.md](./docs/TROUBLESHOOTING_EMAIL.md) - Issues & solutions
6. [SMTP_IMPLEMENTATION_SUMMARY.md](./SMTP_IMPLEMENTATION_SUMMARY.md) - Implementation details

## 🔍 Verification Checklist

Before going to production:

- [ ] SMTP credentials configured in `.env`
- [ ] Test email sent successfully
- [ ] Email received in inbox (not spam)
- [ ] Verification code works
- [ ] Database updated correctly
- [ ] Rate limiting works
- [ ] Error handling tested
- [ ] Security headers present
- [ ] HTTPS enabled (production)
- [ ] Passwords hashed securely
- [ ] Tokens expire correctly

## 💡 Best Practices

✅ **Do:**
- Use environment variables for SMTP credentials
- Use App Passwords for Gmail (not regular password)
- Test with real email address
- Monitor email delivery logs
- Keep SECRET_KEY secure and random
- Implement retry logic for failed sends

❌ **Don't:**
- Hardcode SMTP credentials in code
- Use regular Gmail password (use App Password)
- Store .env file in git
- Use weak SECRET_KEY
- Send test emails to production users
- Skip HTTPS in production

## 🚀 Deployment

### Environment Variables Needed
```bash
MONGO_URL                  # MongoDB connection string
DB_NAME                    # Database name
SECRET_KEY                 # Random string for JWT signing
SMTP_HOST                  # Email provider SMTP host
SMTP_PORT                  # Usually 587 or 465
SMTP_USER                  # Email address/username
SMTP_PASS                  # Password or API key
EMAIL_FROM                 # Sender email address
```

### Production Checklist
- [ ] Use strong `SECRET_KEY` (64+ characters)
- [ ] Enable HTTPS/TLS
- [ ] Use managed SMTP service (SendGrid, AWS SES)
- [ ] Set up monitoring for failed sends
- [ ] Configure error alerts
- [ ] Test disaster recovery
- [ ] Document email SLA
- [ ] Set up backup email provider

## 📞 Support

For issues:
1. Check `docs/TROUBLESHOOTING_EMAIL.md`
2. Review backend logs: `python -m uvicorn src.server:app --reload --log-level debug`
3. Verify SMTP settings with provider
4. Test SMTP connection separately
5. Check MongoDB connection

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Motor (Async MongoDB)](https://motor.readthedocs.io/)
- [Python SMTP](https://docs.python.org/3/library/smtplib.html)
- [Email Format Best Practices](https://www.campaignmonitor.com/guides/)

---

**Version**: 1.0  
**Last Updated**: January 24, 2024  
**Status**: ✅ Production Ready

For detailed setup instructions, see [EMAIL_VERIFICATION_SETUP.md](./docs/EMAIL_VERIFICATION_SETUP.md)
