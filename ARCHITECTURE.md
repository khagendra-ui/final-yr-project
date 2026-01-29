# NepSafe Authentication Architecture 🏗️

## System Overview

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           NepSafe Application                            │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                           │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │                    Frontend (React)                              │   │
│  │              frontend/src/components/AuthModal.jsx              │   │
│  ├──────────────────────────────────────────────────────────────────┤   │
│  │                                                                  │   │
│  │  ┌─────────────────────────────────────────────────────────┐   │   │
│  │  │ User Interactions:                                      │   │   │
│  │  │                                                         │   │   │
│  │  │ 1. Login Tab                                           │   │   │
│  │  │    - Email & Password                                  │   │   │
│  │  │    - "Forgot Password?" Link ⭐ NEW                   │   │   │
│  │  │                                                         │   │   │
│  │  │ 2. Sign Up Tab                                         │   │   │
│  │  │    - Name, Email, Password, Role                       │   │   │
│  │  │                                                         │   │   │
│  │  │ 3. Email Verification Modal (if required)             │   │   │
│  │  │    - Enter 6-digit code                                │   │   │
│  │  │    - Resend button                                      │   │   │
│  │  │                                                         │   │   │
│  │  │ 4. Forgot Password Modal ⭐ NEW                        │   │   │
│  │  │    Step 1: Enter email → Send reset code              │   │   │
│  │  │    Step 2: Enter code + new password → Reset          │   │   │
│  │  └─────────────────────────────────────────────────────────┘   │   │
│  │                                                                  │   │
│  │  State Management:                                             │   │
│  │  ├─ login/registerData: Form inputs                           │   │
│  │  ├─ verificationRequired: Show email verification modal       │   │
│  │  ├─ showForgotPassword: Show forgot password modal            │   │
│  │  └─ forgotPasswordStep: 'email' or 'reset'                    │   │
│  │                                                                  │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│                              ↓ HTTP ↑                                    │
│                    (JSON requests/responses)                             │
│                              ↓   ↑                                       │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │                  Backend API (FastAPI)                           │   │
│  │              backend/src/server.py (port 8001)                  │   │
│  ├──────────────────────────────────────────────────────────────────┤   │
│  │                                                                  │   │
│  │  Authentication Endpoints:                                      │   │
│  │  ├─ POST /auth/register          - Create new account          │   │
│  │  ├─ POST /auth/login             - Authenticate user           │   │
│  │  ├─ POST /auth/verify-email      - Verify email code           │   │
│  │  ├─ POST /auth/resend-verification - Resend verification code  │   │
│  │  ├─ POST /auth/forgot-password   - Send reset code ⭐ NEW      │   │
│  │  └─ POST /auth/reset-password    - Reset password ⭐ NEW       │   │
│  │                                                                  │   │
│  │  Email Functions:                                                │   │
│  │  ├─ send_verification_email()    - Green template               │   │
│  │  └─ send_password_reset_email()  - Red template ⭐ NEW         │   │
│  │                                                                  │   │
│  │  Helper Functions:                                               │   │
│  │  ├─ generate_verification_code() - 6-digit random              │   │
│  │  ├─ create_access_token()        - JWT token generation        │   │
│  │  └─ password hashing             - bcrypt                       │   │
│  │                                                                  │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│                              ↓ Async ↑                                   │
│                        (Motor/PyMongo)                                   │
│                              ↓   ↑                                       │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │                   MongoDB Database                               │   │
│  │         (Running in Docker container, port 27017)               │   │
│  ├──────────────────────────────────────────────────────────────────┤   │
│  │                                                                  │   │
│  │  Collections:                                                    │   │
│  │  ├─ users {                                                      │   │
│  │  │   _id: ObjectId,                                             │   │
│  │  │   email: string,                                             │   │
│  │  │   password: bcrypt_hash,                                     │   │
│  │  │   email_verified: boolean,                                   │   │
│  │  │   verification_code: string,          // Verification       │   │
│  │  │   verification_expiry: datetime,      // Verification       │   │
│  │  │   password_reset_code: string,        // Reset ⭐ NEW       │   │
│  │  │   password_reset_expiry: datetime,    // Reset ⭐ NEW       │   │
│  │  │   role: 'user'|'hotel_owner'|'admin'                        │   │
│  │  │ }                                                             │   │
│  │  └─ [other collections for hotels, bookings, permits, etc]     │   │
│  │                                                                  │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│                              ↓ SMTP ↑                                    │
│                        (Email sending)                                   │
│                              ↓   ↑                                       │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │                Gmail SMTP Server                                 │   │
│  │         (Configured in docker-compose.yml env vars)             │   │
│  ├──────────────────────────────────────────────────────────────────┤   │
│  │                                                                  │   │
│  │  SMTP Configuration:                                             │   │
│  │  ├─ Host: smtp.gmail.com                                        │   │
│  │  ├─ Port: 587 (TLS)                                             │   │
│  │  ├─ User: khagendrat971@gmail.com                               │   │
│  │  ├─ Password: App-specific password                             │   │
│  │  └─ From: khagendrat971@gmail.com                               │   │
│  │                                                                  │   │
│  │  Email Types:                                                    │   │
│  │  ├─ Verification Email (Green template)                         │   │
│  │  └─ Password Reset Email (Red template) ⭐ NEW                 │   │
│  │                                                                  │   │
│  └──────────────────────────────────────────────────────────────────┘   │
│                                                                           │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Forgot Password Flow Detailed 🔐

```
User Interface                Backend                    Database            Email
═════════════════════════════════════════════════════════════════════════════════════

User clicks
"Forgot Password?"
        │
        ├─→ Show Email Step
        │        │
        │   User enters
        │   email & clicks
        │   "Send Reset Code"
        │        │
        └────→ POST /forgot-password
               {email: "user@example.com"}
                    │
                    ├─→ Find user in DB
                    │    ├─ User exists? ✓
                    │    └─ Get user doc
                    │
                    ├─→ Generate reset code
                    │    └─ 6-digit number
                    │
                    ├────────────────────────→ Update user:
                    │                          password_reset_code: "123456"
                    │                          password_reset_expiry: now+24h
                    │
                    ├─→ Queue email task
                    │    (background)
                    │         │
                    │         └──────────────→ Connect to Gmail SMTP
                    │                         Build HTML email
                    │                         Send email
                    │                         Log success
                    │                              │
                    │                              └────→ User receives
                    │                                     "Reset code: 123456"
                    │
                    ├─ Return success message
        │
        ← Response: "Code sent"
        │
        ├─→ Show "Check your email"
        │
        ├─→ Show Password Reset Step
        │
   User checks
   email, gets code
   "123456"
        │
   User enters:
   - Code: 123456
   - Password: NewPass123
   - Confirm: NewPass123
        │
   Clicks "Reset Password"
        │
        └────→ POST /reset-password
               {
                 email: "user@example.com",
                 code: "123456",
                 new_password: "NewPass123"
               }
                    │
                    ├─→ Find user in DB
                    │    └─ User found? ✓
                    │
                    ├─→ Validate code
                    │    ├─ Stored code = "123456"? ✓
                    │    └─ Provided code = "123456"? ✓
                    │
                    ├─→ Check expiry
                    │    └─ Expiry > now? ✓
                    │
                    ├─→ Hash password
                    │    └─ bcrypt.hashpw("NewPass123")
                    │
                    ├────────────────────────→ Update user:
                    │                          password: "hashed_value"
                    │                          Remove password_reset_code
                    │                          Remove password_reset_expiry
                    │
                    ├─ Return success message
        │
        ← Response: "Password reset successfully"
        │
        ├─→ Show success toast ✅
        │
        ├─→ Close modal
        │
   User sees
   login form
        │
   User enters:
   - Email: user@example.com
   - Password: NewPass123
        │
   POST /login
        │
   ✅ Login successful!
```

---

## Database State During Reset 📊

### State 1: User Request Reset Code
```javascript
// User document BEFORE reset request
{
  _id: ObjectId("..."),
  email: "user@example.com",
  password: "$2b$12$...",
  email_verified: true
}

// User document AFTER forgot-password endpoint
{
  _id: ObjectId("..."),
  email: "user@example.com",
  password: "$2b$12$...",           // UNCHANGED
  email_verified: true,
  password_reset_code: "123456",    // ⭐ ADDED
  password_reset_expiry: ISODate("2024-01-15T10:30:00Z")  // ⭐ ADDED
}
```

### State 2: User Submits Reset Code
```javascript
// User document BEFORE reset-password endpoint
{
  _id: ObjectId("..."),
  email: "user@example.com",
  password: "$2b$12$...",           // Old password
  password_reset_code: "123456",
  password_reset_expiry: ISODate("2024-01-15T10:30:00Z")
}

// User document AFTER reset-password endpoint
{
  _id: ObjectId("..."),
  email: "user@example.com",
  password: "$2b$12$...",           // ⭐ NEW password hash
  email_verified: true
  // password_reset_code: REMOVED  // ⭐ CLEARED
  // password_reset_expiry: REMOVED // ⭐ CLEARED
}
```

---

## Request/Response Cycles 🔄

### Request: POST /auth/forgot-password
```
CLIENT REQUEST:
POST /api/auth/forgot-password HTTP/1.1
Content-Type: application/json
{
  "email": "user@example.com"
}

SERVER RESPONSE (200):
{
  "message": "Password reset code sent to your email"
}

SERVER RESPONSE (404):
{
  "detail": "User not found"
}
```

### Request: POST /auth/reset-password
```
CLIENT REQUEST:
POST /api/auth/reset-password HTTP/1.1
Content-Type: application/json
{
  "email": "user@example.com",
  "code": "123456",
  "new_password": "NewPassword123"
}

SERVER RESPONSE (200):
{
  "message": "Password reset successfully. You can now login with your new password."
}

SERVER RESPONSE (400) - Invalid Code:
{
  "detail": "Invalid reset code"
}

SERVER RESPONSE (400) - Expired Code:
{
  "detail": "Reset code expired"
}

SERVER RESPONSE (404) - User Not Found:
{
  "detail": "User not found"
}
```

---

## Component Hierarchy 🌳

```
App
├─ Navbar
│  └─ AuthModal  ⭐ UPDATED
│     ├─ Dialog (UI component)
│     ├─ Tabs
│     │  ├─ TabsContent: Login
│     │  │  ├─ Email Input
│     │  │  ├─ Password Input
│     │  │  ├─ "Forgot Password?" Link ⭐ NEW
│     │  │  └─ Login Button
│     │  │
│     │  └─ TabsContent: Register
│     │     ├─ Name Input
│     │     ├─ Email Input
│     │     ├─ Password Input
│     │     ├─ Role Selector
│     │     └─ Sign Up Button
│     │
│     ├─ Verification Modal
│     │  ├─ Code Input
│     │  ├─ Verify Button
│     │  └─ Resend Button
│     │
│     └─ Forgot Password Modal ⭐ NEW
│        ├─ Step 1: Email Entry
│        │  ├─ Email Input
│        │  ├─ Send Reset Code Button
│        │  └─ Back Button
│        │
│        └─ Step 2: Password Reset
│           ├─ Code Input
│           ├─ New Password Input
│           ├─ Confirm Password Input
│           ├─ Reset Password Button
│           └─ Back Button
```

---

## Data Flow with JWT Tokens 🔑

```
┌─────────────────────────────────────────────┐
│  User Registration/Login                    │
├─────────────────────────────────────────────┤
│                                             │
│ 1. POST /register or /login                │
│    ↓                                        │
│ 2. Validate credentials (password check)   │
│    ↓                                        │
│ 3. Create JWT token:                       │
│    {                                        │
│      sub: "user_id_123",                   │
│      role: "user",                          │
│      exp: 1234567890                        │
│    }                                        │
│    ↓                                        │
│ 4. Return token to client                  │
│    ↓                                        │
│ 5. Client stores in localStorage           │
│    localStorage.setItem('token', token)    │
│    ↓                                        │
│ 6. Client sends token with requests:       │
│    GET /api/protected                      │
│    Authorization: Bearer {token}           │
│                                             │
└─────────────────────────────────────────────┘

Token Lifecycle:
┌─────────────┬──────────────┬──────────────┬─────────────┐
│  Generated  │ Stored       │ Used         │ Expires     │
├─────────────┼──────────────┼──────────────┼─────────────┤
│ At login/   │ Browser      │ Each API     │ After 7     │
│ register    │ localStorage │ request      │ days        │
│ Time: T0    │ Persistent   │ (Header)     │ Time: T0+7d │
└─────────────┴──────────────┴──────────────┴─────────────┘

Reset Code Lifecycle:
┌─────────────┬──────────────┬──────────────┬─────────────┐
│  Generated  │ Stored       │ Used         │ Expires     │
├─────────────┼──────────────┼──────────────┼─────────────┤
│ At forgot-  │ MongoDB      │ In reset-    │ After 24    │
│ password    │ (6 digits)   │ password     │ hours       │
│ Time: T0    │ Temporary    │ (Body JSON)  │ Time: T0+24h│
│             │              │              │ Then DELETE │
└─────────────┴──────────────┴──────────────┴─────────────┘
```

---

## Security Layers 🔒

```
                         User Interface
                              ↓
                    Browser-side Validation
                    ├─ Passwords match?
                    ├─ Password min length?
                    ├─ Email valid format?
                    └─ All fields filled?
                              ↓
                         HTTPS/TLS
                      (In production)
                              ↓
                          Backend API
                    ├─ Validate all inputs
                    ├─ Find user exists?
                    ├─ Check code matches?
                    ├─ Check not expired?
                    └─ Verify email domain?
                              ↓
                        Password Hashing
                    ├─ Bcrypt with salt
                    ├─ Cost factor: 12
                    └─ 100-500ms per hash
                              ↓
                       MongoDB Storage
                    ├─ Connection auth
                    ├─ Database isolation
                    └─ Field encryption
```

---

## State Machine Diagram 📊

```
Authentication State Machine:

    ┌──────────────────┐
    │   Not Logged In  │◄──────────────────────┐
    └────────┬─────────┘                       │
             │                                 │
             │ Submit Login/Register           │
             ↓                                 │
    ┌──────────────────┐                       │
    │  Account Found?  │                       │
    └────────┬─────────┘                       │
             │                                 │
      No ────┼──→ Error (Account not found)    │
             │                                 │
      Yes    ↓                                 │
    ┌──────────────────┐                       │
    │  Check Password  │                       │
    └────────┬─────────┘                       │
             │                                 │
      Wrong ─┼──→ Error (Invalid password)    │
             │                                 │
      Correct↓                                 │
    ┌──────────────────────┐                   │
    │ Email Verified Check │                   │
    └────────┬─────────────┘                   │
             │                                 │
      No ────┼──→ Show Verification Modal     │
             │        │                        │
             │        ├─→ Enter Code          │
             │        ├─→ Resend Code         │
             │        ├─→ Code Valid?         │
             │        │   Yes ↓              │
             │        │   Mark Verified      │
             │        └──────┬─────────────→  │
             │               ↓                │
      Yes    ↓               ↓                │
    ┌────────────────────────┐                │
    │    Generate JWT Token   │                │
    │  (7-day expiry)         │                │
    └────────┬─────────────────┘               │
             │                                 │
             ↓                                 │
    ┌──────────────────┐                       │
    │   Logged In ✓    │───────────────────────┘
    │  (Token stored)  │      (Logout)
    └──────────────────┘


Forgot Password State Machine:

    ┌──────────────────┐
    │  User on Login   │
    └────────┬─────────┘
             │
    Click    │
    "Forgot  ↓
    Password"
             │
    ┌────────────────────┐
    │  Forgot Password   │
    │  Modal Opened      │
    └────────┬───────────┘
             │
             ├─→ Step 1: Email Entry
             │        ├─ Enter email
             │        ├─ POST /forgot-password
             │        │   ├─ Email exists? → Error
             │        │   ├─ Generate code
             │        │   ├─ Store in DB
             │        │   └─ Send email
             │        └─ Transition to Step 2
             │
             └─→ Step 2: Password Reset
                      ├─ Enter code
                      ├─ Enter password (2x)
                      ├─ POST /reset-password
                      │   ├─ Validate code
                      │   ├─ Check expiry
                      │   ├─ Hash password
                      │   ├─ Update in DB
                      │   └─ Clear reset fields
                      ├─ Show success
                      └─ Close modal → Back to Login
```

---

## Error Handling Flow 🚨

```
Frontend User Action
        ↓
Try-Catch Block
        ├─ Success Path
        │  └─→ Update state
        │     └─→ Show toast
        │        └─→ Redirect/Close
        │
        └─ Error Path
           ├─ Check error.response
           │  ├─ Got error response
           │  │  ├─ Extract error message
           │  │  └─→ Show toast.error()
           │  │
           │  └─ No response (network error)
           │     └─→ Show generic error message
           │
           └─ Finally
              └─ setLoading(false)
                 └─→ Re-enable form
```

---

## Email Template Comparison 📧

```
VERIFICATION EMAIL                PASSWORD RESET EMAIL
┌──────────────────────┐          ┌──────────────────────┐
│  HEADER              │          │  HEADER              │
│ ┌────────────────┐   │          │ ┌────────────────┐   │
│ │  GREEN gradient│   │          │ │  RED gradient  │   │
│ │ "Welcome"      │   │          │ │ "Reset Request"│   │
│ └────────────────┘   │          │ └────────────────┘   │
│                      │          │                      │
│  BODY                │          │  BODY                │
│ • Verification code  │          │ • Password reset code│
│ • 24-hour expiry     │          │ • 24-hour expiry     │
│ • Click to verify    │          │ • Security warning   │
│ • If not you, ignore │          │ • Actions to take    │
│                      │          │ • Support contact    │
│  FOOTER              │          │  FOOTER              │
│ • Copyright          │          │ • Copyright          │
│ • Tagline            │          │ • Tagline            │
└──────────────────────┘          └──────────────────────┘
```

---

## Integration Points 🔗

```
External Services
├─ Gmail SMTP
│  ├─ Username: khagendrat971@gmail.com
│  ├─ Password: App password (fldg cldv qdvo aujm)
│  ├─ Host: smtp.gmail.com
│  ├─ Port: 587 (TLS)
│  └─ Used for: All email sending
│
├─ MongoDB
│  ├─ Host: localhost:27017 (in Docker)
│  ├─ User: root
│  ├─ Password: example
│  ├─ Database: nepsafe
│  └─ Collections: users, hotels, bookings, permits, etc
│
└─ Frontend Library: Axios
   ├─ Used for: All HTTP requests
   ├─ Features: Interceptors, timeout, headers
   └─ Base URL: Configured in App.js
```

---

## Performance Optimization 📈

```
Request Lifecycle:
┌─────────────┬────────┬───────────┬─────────┬────────┐
│  Frontend   │ Network│ Validation│Database │Response│
│  Generate   │ HTTP   │ & Logic   │ Query   │ JSON   │
│  Req (1ms)  │ (50ms) │ (20ms)    │ (50ms)  │(50ms)  │
├─────────────┼────────┼───────────┼─────────┼────────┤
│   POST      │ ─→     │    ✓      │   ✓     │   ✓    │
│ /forgot-    │        │ Find user │ Find in │ Return │
│ password    │        │ Validate  │ DB      │ msg    │
│             │        │ Generate  │ Update  │        │
│             │        │ code      │ fields  │        │
│             │        │ Email ✓   │ (async) │        │
│             │        │ (async)   │         │        │
├─────────────┼────────┼───────────┼─────────┼────────┤
│  Total: ~2-3 seconds (including email background task)
└─────────────┴────────┴───────────┴─────────┴────────┘
```

---

This architecture diagram provides a complete visual understanding of how all the authentication systems work together in NepSafe! 🚀
