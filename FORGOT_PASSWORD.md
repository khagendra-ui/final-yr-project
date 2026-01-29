# Forgot Password Feature Documentation

## Overview
The **Forgot Password** feature allows users to securely reset their NepSafe account password through email verification. This includes a two-step process: requesting a reset code and setting a new password.

---

## Backend Endpoints

### 1. POST `/api/auth/forgot-password`
**Purpose:** Send password reset code to user's email

**Request Body:**
```json
{
  "email": "user@example.com"
}
```

**Response (Success - 200):**
```json
{
  "message": "Password reset code sent to your email"
}
```

**Response (Error - 404):**
```json
{
  "detail": "User not found"
}
```

**Process:**
1. Validates that user exists with given email
2. Generates a 6-digit random reset code
3. Stores reset code and 24-hour expiry in database
4. Sends professional HTML email with reset code
5. Returns success message

**Email Details:**
- **Subject:** 🔐 Reset Your NepSafe Password
- **Template:** Professional HTML with gradient header (red/pink), reset code in large box, security warning
- **Expiry:** 24 hours
- **Fallback:** Plain text version if HTML not supported

---

### 2. POST `/api/auth/reset-password`
**Purpose:** Reset password using reset code and new password

**Request Body:**
```json
{
  "email": "user@example.com",
  "code": "123456",
  "new_password": "NewSecurePassword123"
}
```

**Response (Success - 200):**
```json
{
  "message": "Password reset successfully. You can now login with your new password."
}
```

**Response (Error - 400):**
```json
{
  "detail": "Invalid reset code"
}
```

**Response (Error - 400):**
```json
{
  "detail": "Reset code expired"
}
```

**Process:**
1. Validates email, code, and new password are provided
2. Finds user in database
3. Compares provided code with stored code (with string conversion)
4. Checks if code has expired (24-hour window)
5. If valid:
   - Hashes new password using bcrypt
   - Updates password in database
   - Removes reset code and expiry from database
6. Returns success message

**Password Requirements:**
- Minimum 6 characters
- Validation done on frontend before submission

---

## Frontend Implementation

### Location: `frontend/src/components/AuthModal.jsx`

### State Management
```javascript
// Forgot password flow state
const [showForgotPassword, setShowForgotPassword] = useState(false);
const [forgotPasswordStep, setForgotPasswordStep] = useState('email'); // 'email' or 'reset'
const [forgotPasswordEmail, setForgotPasswordEmail] = useState('');
const [forgotPasswordCode, setForgotPasswordCode] = useState('');
const [newPassword, setNewPassword] = useState('');
const [confirmPassword, setConfirmPassword] = useState('');
const [forgotLoading, setForgotLoading] = useState(false);
```

### User Flow

#### Step 1: Request Reset Code
1. User clicks "Forgot Password?" link in login form
2. Modal shows email input field
3. User enters their email address
4. Clicks "Send Reset Code" button
5. API calls `/auth/forgot-password` endpoint
6. Backend sends reset code to email
7. Frontend shows toast: "📧 Password reset code sent to your email"
8. Modal transitions to Step 2

#### Step 2: Reset Password
1. Modal shows three inputs:
   - Reset Code (6-digit code from email)
   - New Password (minimum 6 characters)
   - Confirm Password (must match new password)
2. User enters all three fields
3. Clicks "Reset Password" button
4. Frontend validates:
   - Passwords match
   - Password is at least 6 characters
5. API calls `/auth/reset-password` endpoint
6. Backend validates code, checks expiry, updates password
7. Frontend shows toast: "✅ Password reset successful! You can now login."
8. Modal closes
9. Login email field pre-filled with reset email (optional convenience)

### Key Functions

#### `handleForgotPasswordEmail()`
- Triggered when user submits email on Step 1
- Calls `/auth/forgot-password` endpoint
- Transitions to Step 2 if successful
- Shows error toast if failed

#### `handleResetPassword()`
- Triggered when user submits reset form on Step 2
- Validates passwords match and meet length requirement
- Calls `/auth/reset-password` endpoint
- Closes modal and resets state if successful
- Shows error toast if failed

### UI Elements

**Back Button**
- Allows user to return to login form
- Resets all forgot password state
- Located at top of forgot password flow

**Step 1: Email Entry**
- Email input with Mail icon
- "Send Reset Code" button (disabled if email empty)
- Loading state shows "Sending..."

**Step 2: Password Reset**
- Reset Code input (from email)
- New Password input with Lock icon
- Confirm Password input with Lock icon
- "Reset Password" button (disabled if any field empty or loading)
- Loading state shows "Resetting..."

**Link in Login Form**
- Text: "Forgot Password?"
- Blue, clickable, underlined on hover
- Located below password field

---

## Database Schema Updates

### User Document Fields (MongoDB)
```javascript
{
  email: "user@example.com",
  password: "hashed_password_bcrypt",
  email_verified: true,
  verification_code: "removed after verification",
  verification_expiry: "removed after verification",
  password_reset_code: "123456",        // NEW
  password_reset_expiry: "2024-01-15T10:30:00Z"  // NEW (24 hours)
  // ... other fields
}
```

**New Fields:**
- `password_reset_code`: 6-digit code (string)
- `password_reset_expiry`: ISO datetime string (24 hours from generation)
- **Both fields are removed after successful password reset**

---

## Email Template

### HTML Email Structure
- **Header:** Gradient background (red/pink), title "Password Reset Request"
- **Body:**
  - Welcome message
  - Reset code in large bold text with border
  - 24-hour expiry notice
  - Security warning about unauthorized requests
  - List of actions to take if account compromised
  - Support email contact
- **Footer:** Copyright and tagline

### Plain Text Version
```
Your NepSafe password reset code is: [CODE]

This code will expire in 24 hours.

⚠️ If you did not request this, your account may be at risk. 
Please secure your account immediately.
```

---

## Security Considerations

### 1. Code Generation
- Uses `random.randint(100000, 999999)` for 6-digit codes
- Provides 1 million possible combinations
- Short-lived (24 hours)

### 2. Code Storage
- Stored in plain text in database (acceptable for short-lived codes)
- Alternative: Hash codes if higher security needed

### 3. Password Hashing
- Uses bcrypt with automatic salt generation
- Industry-standard for password hashing
- No plain-text passwords stored

### 4. Expiry Mechanism
- 24-hour window for code validation
- Uses timezone-aware datetime comparison
- Automatically invalidates expired codes

### 5. Rate Limiting (Recommended Future)
- Consider adding rate limiting to `/auth/forgot-password` endpoint
- Prevents email flooding attacks
- Suggested: 5 requests per email per hour

### 6. Email Verification
- Only sends reset code to registered email addresses
- Validates email exists before code generation
- Confirms email hasn't changed since registration

---

## Error Handling

### Frontend Error Messages
| Scenario | Message | Cause |
|----------|---------|-------|
| User not found | "Failed to send reset code" | Email doesn't exist in system |
| Passwords don't match | "Passwords do not match" | Client-side validation |
| Password too short | "Password must be at least 6 characters" | Client-side validation |
| Invalid code | "Invalid reset code" | Code doesn't match stored code |
| Expired code | "Reset code expired" | 24 hours have passed |
| Network error | "Failed to send reset code" | Connection issue |

### Backend Logging
```
✓ Password reset email sent to user@example.com
✗ Failed to send password reset email to user@example.com: [error]
```

---

## Testing Endpoints

### Test 1: Request Reset Code
```bash
curl -X POST http://localhost:8001/api/auth/forgot-password \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com"}'
```

**Expected Response:**
```json
{
  "message": "Password reset code sent to your email"
}
```

### Test 2: Reset Password
```bash
curl -X POST http://localhost:8001/api/auth/reset-password \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "code": "123456",
    "new_password": "NewPassword123"
  }'
```

**Expected Response:**
```json
{
  "message": "Password reset successfully. You can now login with your new password."
}
```

---

## Development Notes

### No SMTP Configured
If SMTP is not configured in Docker environment:
- Reset code logs to console: `[SMTP Not Configured] Password reset code for user@example.com: 123456`
- Developers can copy code from logs during development
- Code is still stored in database and can be tested

### Email Customization
To customize email templates, modify `send_password_reset_email()` function in [backend/src/server.py](backend/src/server.py#L383):
- Update `html_body` string with new HTML
- Update `text_body` string with new plain text
- Subject line can be changed
- Colors, fonts, and layout are fully customizable

### Integration with Existing Features
- **Compatible with Email Verification:** Both systems work independently
- **JWT Tokens:** No changes to token generation required
- **User Roles:** Works for all user types (user, hotel_owner, admin)
- **Database:** No migration needed if using unset() for field removal

---

## Deployment Checklist

- [ ] SMTP environment variables set in docker-compose.yml
  - SMTP_HOST: smtp.gmail.com
  - SMTP_PORT: 587
  - SMTP_USER: your-email@gmail.com
  - SMTP_PASS: your-app-password
  - EMAIL_FROM: your-email@gmail.com
- [ ] Database has user collection
- [ ] Backend server running and reachable
- [ ] Frontend modal properly imports and renders
- [ ] Test password reset flow end-to-end
- [ ] Monitor logs for email sending success/failure
- [ ] User documentation updated with password reset instructions

---

## Future Enhancements

1. **Rate Limiting:** Prevent multiple reset requests
2. **IP-based Verification:** Log and verify from different IPs
3. **Two-Factor Authentication:** Optional additional security layer
4. **Password History:** Prevent reusing old passwords
5. **Security Questions:** Alternative to email for recovery
6. **SMS Reset Codes:** For users without email access
7. **Custom Email Templates:** Admin configurable templates
8. **Audit Logging:** Track all password reset attempts
