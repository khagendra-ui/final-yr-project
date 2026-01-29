# Email Verification - Code Examples & Integration Guide

## Backend Examples

### 1. Email Sending Function
Located in: `backend/src/server.py` (lines 303-368)

```python
def send_verification_email(to_email: str, code: str):
    """
    Send a professional HTML verification email with the code.
    If SMTP not configured, print the code to logs.
    """
    smtp_host = os.environ.get('SMTP_HOST')
    smtp_port = int(os.environ.get('SMTP_PORT', '587'))
    smtp_user = os.environ.get('SMTP_USER')
    smtp_pass = os.environ.get('SMTP_PASS')
    email_from = os.environ.get('EMAIL_FROM', 
                                smtp_user or f"no-reply@{os.environ.get('HOSTNAME','localhost')}")
    
    # ... generates HTML and sends via SMTP ...
```

**How to customize:**
```python
# Change subject line
subject = "🎉 Your Custom Email Subject"

# Modify HTML template
html_body = f"""
<html>
    <body>
        <h1>Custom Header</h1>
        <p>Your code: {code}</p>
        <!-- Add your custom HTML here -->
    </body>
</html>
"""
```

### 2. Registration Endpoint
```python
@api_router.post("/auth/register", response_model=AuthResponse)
async def register(user_input: UserRegister, background: BackgroundTasks):
    # Check if user exists
    existing_user = await db.users.find_one({"email": user_input.email})
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Hash password
    hashed_password = bcrypt.hashpw(user_input.password.encode('utf-8'), 
                                    bcrypt.gensalt())
    
    # Generate verification code
    verification_code = generate_verification_code()
    
    # Create user
    user = User(email=user_input.email, name=user_input.name, 
                role=user_input.role, email_verified=False)
    
    # ... save to database ...
    
    # Send email in background (doesn't block response)
    background.add_task(send_verification_email, user_input.email, verification_code)
    
    return AuthResponse(token=token, user=user, verification_required=True)
```

### 3. Verification Endpoint
```python
@api_router.post("/auth/verify-email")
async def verify_email(verify_data: VerifyEmail):
    # Find user
    user_doc = await db.users.find_one({"email": verify_data.email})
    if not user_doc:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Check code
    if user_doc.get('verification_code') != verify_data.code:
        raise HTTPException(status_code=400, detail="Invalid verification code")
    
    # Mark as verified
    await db.users.update_one(
        {"email": verify_data.email},
        {"$set": {"email_verified": True}, "$unset": {"verification_code": ""}}
    )
    
    return {"message": "Email verified successfully"}
```

### 4. Resend Code Endpoint
```python
@api_router.post("/auth/resend-verification")
async def resend_verification(email: dict, background: BackgroundTasks):
    user_doc = await db.users.find_one({"email": email.get('email')})
    if not user_doc:
        raise HTTPException(status_code=404, detail="User not found")
    
    if user_doc.get('email_verified'):
        raise HTTPException(status_code=400, detail="Email already verified")
    
    # Generate new code
    verification_code = generate_verification_code()
    
    # Update in database
    await db.users.update_one(
        {"email": email.get('email')},
        {"$set": {"verification_code": verification_code}}
    )
    
    # Send email
    background.add_task(send_verification_email, email.get('email'), verification_code)
    
    return {"message": "Verification code sent"}
```

## Frontend Examples

### 1. Registration with Backend Call
```javascript
// In AuthModal component
const handleRegister = async (email, password, name, role) => {
    try {
        const response = await axiosInstance.post('/api/auth/register', {
            email,
            password,
            name,
            role
        });
        
        // response.verification_required will be true
        setShowVerification(true);
        setUserEmail(email);
        toast.success('Registration successful! Check your email.');
        
    } catch (error) {
        if (error.response?.status === 400) {
            toast.error('Email already registered');
        } else {
            toast.error('Registration failed');
        }
    }
};
```

### 2. Email Verification
```javascript
// Handle verification code submission
const handleVerifyEmail = async (code) => {
    try {
        const response = await axiosInstance.post('/api/auth/verify-email', {
            email: userEmail,
            code
        });
        
        toast.success('Email verified successfully!');
        setShowVerification(false);
        // Redirect to dashboard
        navigate('/dashboard');
        
    } catch (error) {
        if (error.response?.status === 400) {
            toast.error('Invalid verification code');
        } else {
            toast.error('Verification failed');
        }
    }
};
```

### 3. Resend Code
```javascript
// User clicks "Resend Code"
const handleResendCode = async () => {
    try {
        const response = await axiosInstance.post('/api/auth/resend-verification', {
            email: userEmail
        });
        
        toast.success('New verification code sent to your email');
        setResendDisabled(true);
        
        // Re-enable after 30 seconds
        setTimeout(() => setResendDisabled(false), 30000);
        
    } catch (error) {
        toast.error('Failed to resend code');
    }
};
```

## cURL Examples

### Register User
```bash
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "SecurePass123!",
    "name": "John Doe",
    "role": "user"
  }'

# Response:
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "email": "john@example.com",
    "name": "John Doe",
    "role": "user",
    "email_verified": false,
    "created_at": "2024-01-24T12:00:00.000Z"
  },
  "verification_required": true
}
```

### Verify Email
```bash
curl -X POST http://localhost:8000/api/auth/verify-email \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "code": "123456"
  }'

# Response:
{
  "message": "Email verified successfully"
}
```

### Resend Code
```bash
curl -X POST http://localhost:8000/api/auth/resend-verification \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com"
  }'

# Response:
{
  "message": "Verification code sent"
}
```

## Testing with Postman

### 1. Set up Environment Variables
Create a Postman environment with:
```
base_url: http://localhost:8000
email: test@example.com
password: TestPass123!
verification_code: (to be filled manually)
```

### 2. Register Request
```
POST {{base_url}}/api/auth/register
Body (JSON):
{
  "email": "{{email}}",
  "password": "{{password}}",
  "name": "Test User",
  "role": "user"
}

Tests (tab):
pm.environment.set("token", pm.response.json().token);
```

### 3. Verify Email Request
```
POST {{base_url}}/api/auth/verify-email
Body (JSON):
{
  "email": "{{email}}",
  "code": "123456"  // Replace with code from email/console
}
```

## Environment Variables Reference

```bash
# In backend/.env

# Core Configuration
MONGO_URL=mongodb://localhost:27017
DB_NAME=nepsafe
SECRET_KEY=your-super-secret-key-minimum-32-chars-recommended

# SMTP Configuration
SMTP_HOST=smtp.gmail.com              # Email provider SMTP server
SMTP_PORT=587                         # Usually 587 for TLS or 465 for SSL
SMTP_USER=your-email@gmail.com       # Sender email address
SMTP_PASS=xxxx xxxx xxxx xxxx        # App Password (not regular password)
EMAIL_FROM=noreply@nepsafe.com       # From address in emails

# Optional
HOSTNAME=localhost
```

## Validation Rules

### Email
- Must be valid email format (enforced by `EmailStr` from Pydantic)
- Example: `user@example.com` ✓
- Invalid: `notanemail` ✗

### Password
- Recommended: At least 8 characters
- Should include: uppercase, lowercase, numbers, special chars
- Example: `SecurePass123!` ✓

### Verification Code
- Always 6 digits
- Generated randomly between 100000-999999
- Expires after 24 hours
- Can only be used once

### Role
- Must be: `"user"` or `"hotel_owner"`
- Case-sensitive
- Default: `"user"` if not specified

## Error Responses

```json
{
  "detail": "Email already registered"
}
// Status: 400

{
  "detail": "Invalid verification code"
}
// Status: 400

{
  "detail": "User not found"
}
// Status: 404

{
  "detail": "Email already verified"
}
// Status: 400
```

## Debugging Tips

### 1. Check Backend Logs
```bash
# Run with verbose logging
python -m uvicorn src.server:app --reload --log-level debug
```

### 2. Monitor Database
```bash
# Connect to MongoDB
mongosh

# Check users collection
db.users.find({ email: "test@example.com" })

# Look for verification_code field
```

### 3. Test SMTP Connection
```python
# Quick test script
import smtplib
from email.message import EmailMessage

smtp_host = "smtp.gmail.com"
smtp_port = 587
smtp_user = "your-email@gmail.com"
smtp_pass = "your-app-password"

try:
    with smtplib.SMTP(smtp_host, smtp_port, timeout=10) as server:
        server.starttls()
        server.login(smtp_user, smtp_pass)
        print("✓ SMTP connection successful")
except Exception as e:
    print(f"✗ SMTP connection failed: {e}")
```

## Performance Considerations

- **Background Tasks**: Email sending happens asynchronously (doesn't block response)
- **Database Indexes**: Consider indexing `email` field for faster lookups
- **Rate Limiting**: Already implemented (120 requests per 60 seconds)
- **Email Delivery**: Typically takes 5-30 seconds with SMTP

## Security Checklist

- ✓ Passwords hashed with bcrypt
- ✓ JWT tokens expire in 7 days
- ✓ Verification codes are single-use
- ✓ SMTP uses TLS encryption
- ✓ SMTP credentials in environment variables (not hardcoded)
- ✓ Rate limiting prevents brute force
- ✓ HTTPS required in production

---

**Files to Reference:**
- `backend/src/server.py` - All endpoint implementations
- `backend/.env.example` - Configuration template
- `docs/EMAIL_VERIFICATION_SETUP.md` - Setup guide
