# Email Verification Flow Diagram

## Registration & Email Verification Flow

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         USER REGISTRATION PROCESS                           │
└─────────────────────────────────────────────────────────────────────────────┘

Step 1: Frontend Registration Form
┌──────────────────────────────────────────────────────────────────────┐
│ User fills in:                                                       │
│ • Email: user@example.com                                           │
│ • Password: ••••••••                                                │
│ • Name: John Doe                                                    │
│ • Role: user or hotel_owner                                         │
└──────────────────────┬───────────────────────────────────────────────┘
                       │ Submits Form
                       ▼
Step 2: Backend Registration Endpoint
┌──────────────────────────────────────────────────────────────────────┐
│ POST /api/auth/register                                              │
│                                                                      │
│ Backend Actions:                                                     │
│ 1. Check if email already exists                                    │
│ 2. Hash password with bcrypt                                        │
│ 3. Generate 6-digit verification code                               │
│ 4. Create user in MongoDB                                           │
│ 5. Send verification email (async)                                  │
│ 6. Return JWT token + user data                                     │
└──────────────────────┬───────────────────────────────────────────────┘
                       │ Response: { token, user, verification_required: true }
                       ▼
Step 3: SMTP Email Sending (Background Task)
┌──────────────────────────────────────────────────────────────────────┐
│ NepSafe Backend connects to SMTP Server:                             │
│                                                                      │
│ ┌──────────────────────────────────────────────────────────────┐   │
│ │ SMTP Configuration:                                          │   │
│ │ • Host: smtp.gmail.com                                       │   │
│ │ • Port: 587 (TLS)                                            │   │
│ │ • User: your-email@gmail.com                                 │   │
│ │ • Password: App Password (from .env)                         │   │
│ └──────────────────────────────────────────────────────────────┘   │
│                                                                      │
│ Email Template Sent:                                                 │
│ • Subject: "🔐 Verify Your NepSafe Email"                          │
│ • To: user@example.com                                              │
│ • Format: HTML + Plain Text                                         │
│ • Content:                                                          │
│   - Welcome message                                                 │
│   - 6-digit code (e.g., 123456)                                    │
│   - 24-hour expiry notice                                           │
│   - Support contact info                                            │
└──────────────────────┬───────────────────────────────────────────────┘
                       │ Email sent successfully
                       ▼
Step 4: User Receives Email
┌──────────────────────────────────────────────────────────────────────┐
│ Email in user's inbox with:                                          │
│ • Professional NepSafe branding                                      │
│ • Large, easy-to-read verification code                              │
│ • Clear instructions                                                 │
└──────────────────────┬───────────────────────────────────────────────┘
                       │ User sees code: 123456
                       ▼
Step 5: Frontend Shows Verification Modal
┌──────────────────────────────────────────────────────────────────────┐
│ AuthModal displays:                                                  │
│ • "Verification Required"                                           │
│ • Input field for 6-digit code                                      │
│ • "Resend Code" button                                              │
│ • "Resend Verification" link                                        │
└──────────────────────┬───────────────────────────────────────────────┘
                       │ User enters code
                       ▼
Step 6: Code Verification
┌──────────────────────────────────────────────────────────────────────┐
│ POST /api/auth/verify-email                                          │
│ Body: { email: "user@example.com", code: "123456" }                 │
│                                                                      │
│ Backend validates:                                                   │
│ 1. User exists with that email                                      │
│ 2. Code matches stored verification_code                            │
│ 3. Code hasn't expired (24 hours)                                   │
│                                                                      │
│ If valid:                                                            │
│ • Update user: email_verified = true                                │
│ • Remove verification_code from database                            │
│ • Return success message                                            │
│                                                                      │
│ If invalid:                                                          │
│ • Return error: "Invalid verification code"                         │
└──────────────────────┬───────────────────────────────────────────────┘
                       │ Success
                       ▼
Step 7: User Verified & Logged In
┌──────────────────────────────────────────────────────────────────────┐
│ Frontend receives success                                            │
│ • Close verification modal                                          │
│ • Redirect to dashboard/home                                        │
│ • User fully registered and verified                                │
│                                                                      │
│ Database state:                                                     │
│ {                                                                   │
│   email: "user@example.com",                                        │
│   email_verified: true,  ✓ CHANGED                                 │
│   role: "user",                                                     │
│   created_at: "2024-01-24T12:00:00Z"                               │
│ }                                                                   │
└──────────────────────────────────────────────────────────────────────┘
```

## Resend Code Flow

```
┌──────────────────────────────────────────────────────────────────────┐
│                    RESEND VERIFICATION CODE                          │
└──────────────────────────────────────────────────────────────────────┘

User clicks "Resend Code"
            │
            ▼
Frontend calls: POST /api/auth/resend-verification
Body: { email: "user@example.com" }
            │
            ▼
Backend actions:
• Find user by email
• Check if email_verified = false
• Generate NEW verification code
• Send email with new code
• Return success message
            │
            ▼
New code sent to email
            │
            ▼
User can now verify with new code
```

## Error Handling Flow

```
┌──────────────────────────────────────────────────────────────────────┐
│                       ERROR SCENARIOS                                │
└──────────────────────────────────────────────────────────────────────┘

❌ Email Already Registered
   POST /api/auth/register with existing email
   → Error 400: "Email already registered"

❌ Invalid Verification Code
   POST /api/auth/verify-email with wrong code
   → Error 400: "Invalid verification code"

❌ Code Expired
   POST /api/auth/verify-email after 24 hours
   → Error 400: "Verification code expired"

❌ Email Not Found
   POST /api/auth/verify-email with non-existent email
   → Error 404: "User not found"

❌ Already Verified
   POST /api/auth/resend-verification for verified user
   → Error 400: "Email already verified"

❌ SMTP Configuration Error
   Backend tries to send email but SMTP not configured
   → Logs code to console for development
   → Message: "[SMTP Not Configured] Code: 123456"

❌ SMTP Connection Failed
   Backend can't connect to SMTP server
   → Logs error to console
   → User still created but email not sent
   → Can use resend-verification later
```

## Database Schema

```json
{
  "_id": "ObjectId",
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "email": "user@example.com",
  "password": "$2b$12$hashedpassword...",
  "name": "John Doe",
  "role": "user",
  "email_verified": false,
  "verification_code": "123456",
  "profile_picture": null,
  "created_at": "2024-01-24T12:00:00.000Z"
}

After verification:
{
  ...same as above...
  "email_verified": true,
  "verification_code": "",  // or field removed
}
```

## SMTP Configuration Flow

```
┌─────────────────────────────────────────────────────────────────────┐
│ Development Mode (with SMTP)                                        │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│ .env file:                                                          │
│ SMTP_HOST=smtp.gmail.com                                            │
│ SMTP_PORT=587                                                       │
│ SMTP_USER=your-email@gmail.com                                      │
│ SMTP_PASS=xxxx xxxx xxxx xxxx                                       │
│ EMAIL_FROM=noreply@nepsafe.com                                      │
│           │                                                         │
│           ▼                                                         │
│ Backend reads .env                                                  │
│           │                                                         │
│           ▼                                                         │
│ User registers → Code generated                                     │
│           │                                                         │
│           ▼                                                         │
│ Connect to Gmail SMTP (smtp.gmail.com:587)                          │
│           │                                                         │
│           ▼                                                         │
│ Authenticate with credentials                                       │
│           │                                                         │
│           ▼                                                         │
│ Send HTML email with code                                           │
│           │                                                         │
│           ▼                                                         │
│ Email delivered to inbox                                            │
└─────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────┐
│ Development Mode (without SMTP)                                     │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│ .env file:                                                          │
│ SMTP_HOST=                    (empty)                               │
│ SMTP_USER=                    (empty)                               │
│ SMTP_PASS=                    (empty)                               │
│           │                                                         │
│           ▼                                                         │
│ Backend detects SMTP not configured                                 │
│           │                                                         │
│           ▼                                                         │
│ User registers → Code generated                                     │
│           │                                                         │
│           ▼                                                         │
│ Print code to console:                                              │
│ "[SMTP Not Configured] Verification code for user@example.com: 123456"
│           │                                                         │
│           ▼                                                         │
│ Developer copies code and tests verify endpoint                     │
└─────────────────────────────────────────────────────────────────────┘
```

## Security Flow

```
┌──────────────────────────────────────────────────────────────────────┐
│                     SECURITY MEASURES                                │
└──────────────────────────────────────────────────────────────────────┘

Password Security:
  User enters password → bcrypt hashing (salt + rounds)
                     → Stored as hash in database
                     → Never stored in plain text

Code Security:
  Random 6-digit code → 1,000,000 possibilities
                     → 24-hour expiration
                     → Can only be used once
                     → Removed after verification

Email Security:
  SMTP with TLS encryption → Secure connection to mail server
  App Passwords (Gmail)   → Better than regular password
  HTTPS Only              → Frontend uses secure protocol

Token Security:
  JWT token signed with SECRET_KEY
  Contains user ID and role
  Expires in 7 days
  Required for authenticated endpoints
```

---

**See Also:**
- docs/EMAIL_VERIFICATION_SETUP.md - Detailed setup instructions
- docs/SMTP_PROVIDERS.md - Provider configurations
- docs/TROUBLESHOOTING_EMAIL.md - Common issues and solutions
