# NepSafe Authentication Endpoints Reference

## Overview
Complete API endpoint reference for NepSafe authentication system including registration, login, email verification, and password reset.

---

## Authentication Endpoints

### 1. User Registration
**Endpoint:** `POST /api/auth/register`

**Request:**
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "SecurePass123",
  "role": "user"
}
```

**Response (201):**
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": "user_id_123",
    "name": "John Doe",
    "email": "john@example.com",
    "email_verified": false,
    "role": "user"
  },
  "verification_required": true
}
```

**Description:** Creates new user account. Email verification may be required.

---

### 2. User Login
**Endpoint:** `POST /api/auth/login`

**Request:**
```json
{
  "email": "john@example.com",
  "password": "SecurePass123"
}
```

**Response (200):**
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": "user_id_123",
    "name": "John Doe",
    "email": "john@example.com",
    "email_verified": true,
    "role": "user"
  },
  "verification_required": false
}
```

**Error (401):**
```json
{
  "detail": "Invalid email or password"
}
```

**Description:** Authenticates user and returns JWT token. Fails if email not verified or credentials incorrect.

---

### 3. Verify Email Address
**Endpoint:** `POST /api/auth/verify-email`

**Request:**
```json
{
  "email": "john@example.com",
  "code": "123456"
}
```

**Response (200):**
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": "user_id_123",
    "name": "John Doe",
    "email": "john@example.com",
    "email_verified": true,
    "role": "user"
  }
}
```

**Error (400):**
```json
{
  "detail": "Invalid verification code"
}
```

**Description:** Verifies 6-digit code sent to email during registration. Code expires in 24 hours.

---

### 4. Resend Verification Email
**Endpoint:** `POST /api/auth/resend-verification`

**Request:**
```json
{
  "email": "john@example.com"
}
```

**Response (200):**
```json
{
  "message": "Verification code sent"
}
```

**Error (404):**
```json
{
  "detail": "User not found"
}
```

**Description:** Sends new verification code to email if user hasn't verified yet.

---

### 5. Request Password Reset ⭐ NEW
**Endpoint:** `POST /api/auth/forgot-password`

**Request:**
```json
{
  "email": "john@example.com"
}
```

**Response (200):**
```json
{
  "message": "Password reset code sent to your email"
}
```

**Error (404):**
```json
{
  "detail": "User not found"
}
```

**Description:** 
- Sends 6-digit password reset code to registered email
- Code expires in 24 hours
- Stores code in database for validation
- Emails include security warning about unauthorized requests

---

### 6. Reset Password with Code ⭐ NEW
**Endpoint:** `POST /api/auth/reset-password`

**Request:**
```json
{
  "email": "john@example.com",
  "code": "123456",
  "new_password": "NewPassword456"
}
```

**Response (200):**
```json
{
  "message": "Password reset successfully. You can now login with your new password."
}
```

**Error (400) - Invalid Code:**
```json
{
  "detail": "Invalid reset code"
}
```

**Error (400) - Expired Code:**
```json
{
  "detail": "Reset code expired"
}
```

**Error (404) - User Not Found:**
```json
{
  "detail": "User not found"
}
```

**Description:**
- Validates 6-digit reset code
- Checks code hasn't expired (24-hour window)
- Updates password using bcrypt hashing
- Clears reset code from database after successful reset
- New password must be at least 6 characters

---

## Authentication Flow Diagrams

### Registration → Verification
```
User Input
    ↓
POST /register
    ↓
Account Created (unverified)
    ↓
Email Sent (verification code)
    ↓
User Enters Code
    ↓
POST /verify-email
    ↓
Account Verified → JWT Token
```

### Forgot Password Flow ⭐
```
User Clicks "Forgot Password"
    ↓
POST /forgot-password (email)
    ↓
Code Generated & Stored
    ↓
Email Sent (reset code)
    ↓
User Checks Email
    ↓
User Enters Code + New Password
    ↓
POST /reset-password (code, password)
    ↓
Password Updated → Can Login
```

---

## Response Status Codes

| Code | Endpoint | Meaning |
|------|----------|---------|
| 200 | All POST endpoints | Success (data returned) |
| 201 | /register | Resource created |
| 400 | /verify-email | Invalid/expired code |
| 400 | /reset-password | Invalid/expired code or validation error |
| 401 | /login | Invalid credentials |
| 404 | /forgot-password | Email not registered |
| 404 | /resend-verification | User not found |
| 500 | Any endpoint | Server error (check logs) |

---

## Headers Required

### For All Endpoints
```
Content-Type: application/json
```

### For Protected Endpoints (Future)
```
Authorization: Bearer {jwt_token}
```

---

## Code Details

### Verification Codes
- **Format:** 6-digit numeric string (000000 - 999999)
- **Purpose:** Email verification during registration
- **Expiry:** 24 hours
- **Resend:** Available via `/resend-verification` endpoint
- **Generation:** `random.randint(100000, 999999)`

### Password Reset Codes
- **Format:** 6-digit numeric string (000000 - 999999)
- **Purpose:** Secure password reset
- **Expiry:** 24 hours
- **Generation:** `random.randint(100000, 999999)`
- **Single Use:** Cleared after successful reset
- **Security:** Never displayed in logs (only in email)

### JWT Tokens
- **Algorithm:** HS256
- **Expiry:** 7 days (from issue time)
- **Payload:**
  ```json
  {
    "sub": "user_id",
    "role": "user|hotel_owner|admin",
    "exp": 1234567890
  }
  ```

---

## Email Templates

### Verification Email
- **Subject:** 🔐 Verify Your NepSafe Email
- **Header Color:** Green gradient (#059669 - #10b981)
- **Code Display:** Large 36px bold text with letter spacing
- **Includes:** Welcome message, code expiry notice

### Password Reset Email
- **Subject:** 🔐 Reset Your NepSafe Password
- **Header Color:** Red gradient (#dc2626 - #ef4444)
- **Code Display:** Large 36px bold text with letter spacing
- **Includes:** Reset instructions, security warning, support contact

---

## Error Handling

### Common Errors

**Missing Required Fields**
```json
{
  "detail": "Email and password required"
}
```

**Invalid Email Format**
```json
{
  "detail": "Invalid email address"
}
```

**Password Too Short**
```json
{
  "detail": "Password must be at least 6 characters"
}
```

**Passwords Don't Match** (Frontend validation)
```
"Passwords do not match"
```

**Verification Already Complete**
```json
{
  "detail": "Email already verified"
}
```

---

## Development vs. Production

### Without SMTP Configured
- Verification/Reset codes print to console
- Format: `[SMTP Not Configured] Code for email@example.com: 123456`
- Useful for development and testing
- Backend logs show attempt: `✓ Verification email sent to email@example.com`

### With SMTP Configured
- Codes sent via email (Gmail in this case)
- User receives codes in email inbox
- Backend logs show success: `✓ Verification email sent to email@example.com`
- Codes still stored in database for validation

---

## Database Schema

### User Collection

```javascript
{
  "_id": ObjectId("..."),
  "name": "John Doe",
  "email": "john@example.com",
  "password": "$2b$12$...",  // bcrypt hash
  "role": "user",  // user | hotel_owner | admin
  "email_verified": true,
  
  // Verification fields (for new registrations)
  "verification_code": "123456",
  "verification_expiry": ISODate("2024-01-15T10:30:00Z"),
  
  // Password reset fields (when user requests reset)
  "password_reset_code": "654321",
  "password_reset_expiry": ISODate("2024-01-15T10:30:00Z"),
  
  // Metadata
  "created_at": ISODate("2024-01-14T10:30:00Z"),
  "updated_at": ISODate("2024-01-14T10:35:00Z"),
  
  // Role-specific fields
  "hotel_id": ObjectId("..."),  // if hotel_owner
  "admin_level": 1,  // if admin
  
  // Profile
  "avatar": "url_to_avatar",
  "phone": "+1234567890",
  "address": "123 Main St, City, Country"
}
```

**Reset Workflow:**
1. User requests reset → `password_reset_code` and `password_reset_expiry` added
2. User submits code → Code validated against stored value
3. Code confirmed valid → `password_reset_code` and `password_reset_expiry` removed

---

## Testing Checklist

- [ ] Register new user
- [ ] Verify email address
- [ ] Login with verified account
- [ ] Request password reset
- [ ] Reset password with code
- [ ] Login with new password
- [ ] Resend verification code
- [ ] Test invalid codes (expired, wrong)
- [ ] Test missing fields
- [ ] Test invalid email format
- [ ] Test password requirements

---

## Rate Limiting Recommendations

| Endpoint | Limit | Window |
|----------|-------|--------|
| /register | 10 | 1 hour |
| /login | 5 | 15 minutes |
| /verify-email | 10 | 1 hour |
| /resend-verification | 3 | 5 minutes |
| /forgot-password | 3 | 1 hour |
| /reset-password | 3 | 1 hour |

---

## Security Best Practices

✅ **Implemented:**
- Passwords hashed with bcrypt
- Short-lived codes (24 hours)
- Email verification for new accounts
- JWT tokens with expiry
- HTTPS recommended for production
- Sensitive data not logged

⚠️ **Consider Adding:**
- Rate limiting on endpoints
- IP-based verification
- Login attempt logging
- Suspicious activity alerts
- Two-factor authentication
- Session management

---

## Integration Examples

### JavaScript/Frontend
```javascript
// Request reset
const response = await fetch('/api/auth/forgot-password', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ email: 'user@example.com' })
});

// Reset password
const resetResponse = await fetch('/api/auth/reset-password', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    email: 'user@example.com',
    code: '123456',
    new_password: 'NewPassword123'
  })
});
```

### Python/Backend
```python
import httpx

# Request reset
response = httpx.post(
    'http://localhost:8001/api/auth/forgot-password',
    json={'email': 'user@example.com'}
)

# Reset password
reset_response = httpx.post(
    'http://localhost:8001/api/auth/reset-password',
    json={
        'email': 'user@example.com',
        'code': '123456',
        'new_password': 'NewPassword123'
    }
)
```

---

## Changelog

### v1.1.0 - Password Reset Feature ⭐
- Added `POST /api/auth/forgot-password` endpoint
- Added `POST /api/auth/reset-password` endpoint
- Added `send_password_reset_email()` function
- Added forgot password modal in frontend
- Added "Forgot Password?" link in login form
- Added comprehensive documentation

### v1.0.0 - Initial Release
- User registration and login
- Email verification system
- JWT token authentication
- Role-based access (user, hotel_owner, admin)
