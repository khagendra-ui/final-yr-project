# SMTP Provider Reference

## Gmail (Best for Testing)
```
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASS=xxxx xxxx xxxx xxxx (App Password from myaccount.google.com/apppasswords)
```
**Setup:**
1. Enable 2-Step Verification on your Google account
2. Go to myaccount.google.com/apppasswords
3. Select "Mail" and "Windows Computer"
4. Copy the 16-character password

## Microsoft Outlook / Office 365
```
SMTP_HOST=smtp.office365.com
SMTP_PORT=587
SMTP_USER=your-email@outlook.com
SMTP_PASS=your-password
```

## SendGrid (Production Ready)
```
SMTP_HOST=smtp.sendgrid.net
SMTP_PORT=587
SMTP_USER=apikey
SMTP_PASS=SG.xxxxxxxxxxxxxxxxxxxxxxxxxxxx (Your SendGrid API Key)
```
**Setup:**
1. Sign up at sendgrid.com
2. Create an API Key
3. Use "apikey" as username

## Mailgun
```
SMTP_HOST=smtp.mailgun.org
SMTP_PORT=587
SMTP_USER=postmaster@your-domain.mailgun.org
SMTP_PASS=your-mailgun-password
```

## AWS SES (Simple Email Service)
```
SMTP_HOST=email-smtp.region.amazonaws.com  (e.g., email-smtp.us-east-1.amazonaws.com)
SMTP_PORT=587
SMTP_USER=AKIAIOSFODNN7EXAMPLE  (SMTP Username from AWS)
SMTP_PASS=BIE5K... (SMTP Password from AWS)
```
**Setup:**
1. Request SES sandbox access removal
2. Create SMTP credentials in SES console
3. Verify sender email address

## Brevo (Sendinblue)
```
SMTP_HOST=smtp-relay.brevo.com
SMTP_PORT=587
SMTP_USER=your-email@example.com
SMTP_PASS=your-brevo-smtp-key
```

## Postmark
```
SMTP_HOST=smtp.postmarkapp.com
SMTP_PORT=587
SMTP_USER=your-api-token
SMTP_PASS=your-api-token (same as username)
```

## Mailtrap (Testing Only)
```
SMTP_HOST=live.smtp.mailtrap.io
SMTP_PORT=587
SMTP_USER=api
SMTP_PASS=your-mailtrap-password
```
**Note:** Mailtrap is for testing - emails don't actually go to users

## Common Issues & Solutions

### "Authentication failed" Error
- ✓ Double-check username and password
- ✓ For Gmail: Use App Password, not your regular password
- ✓ Ensure credentials are copied exactly (no extra spaces)

### "Connection refused" Error
- ✓ Check SMTP_HOST is spelled correctly
- ✓ Verify SMTP_PORT is correct (usually 587 for TLS)
- ✓ Check firewall isn't blocking SMTP port
- ✓ Try port 465 if 587 doesn't work (SSL instead of TLS)

### "Relay access denied" Error
- ✓ For Gmail: Enable "Less secure app access" (if not using App Password)
- ✓ For SendGrid: Verify sender domain
- ✓ For AWS SES: Request production access

### Emails Going to Spam
- ✓ Authenticate domain (DKIM, SPF, DMARC)
- ✓ Use professional from email address
- ✓ Avoid spam keywords in subject line
- ✓ Add unsubscribe link (for newsletters)

## Testing Your Configuration

```bash
# Test with curl after setting up .env
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "TestPass123!",
    "name": "Test User",
    "role": "user"
  }'

# Check backend logs for success message:
# "✓ Verification email sent to test@example.com"
```

## Migration Path

1. **Development:** Start with Gmail + App Password
2. **Testing:** Use Mailtrap for sandbox testing
3. **Pre-Production:** Test with SendGrid/Mailgun
4. **Production:** Use dedicated service (SendGrid, AWS SES, Brevo)

---

For more info: Edit backend/.env with your provider's credentials
