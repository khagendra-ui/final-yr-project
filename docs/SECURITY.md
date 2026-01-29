# Security recommendations for backend

This document provides quick, deployable recommendations for hardening the backend before production.

## Quick wins

- **Rotate secrets**: Change `SECRET_KEY` used for JWTs before deploying to production.
- **Use TLS**: Terminate TLS at the load balancer or reverse proxy (e.g., nginx) and enable HSTS.
- **Limit request body size**: `BACKEND_MAX_BODY_SIZE_BYTES` can be configured to a safe limit (default: 2MB).
- **Rate limiting**: Basic in-memory rate limiting is included for development. Use a durable store (Redis) for production.
- **Security headers**: `Content-Security-Policy`, `X-Frame-Options`, `X-Content-Type-Options`, `Referrer-Policy`, and `Strict-Transport-Security` are added by middleware.
- **Change seeded admin password**: The repo seeds `admin@nepsafe.com / admin123`; change this in production.

## Production notes

- Replace the in-memory rate limiter with a distributed store (Redis) and a proper library (e.g., `slowapi`) for reliability.
- Use a WAF and monitor logs for suspicious activity.
- Ensure proper backups and secure credentials for DB access.
- Consider dependency scanning (Snyk, GitHub Dependabot) and periodic vulnerability reviews.

