# Security Practices

## Environment Variables

This project uses environment variables to manage sensitive configuration:

- **DATABASE_URL**: Database connection string
- **SECRET_KEY**: JWT token signing key

### Setup

1. Copy `.env.example` to `.env`
2. Update with your actual credentials
3. Never commit `.env` to version control

### Production Deployment

For production:
- Use strong, randomly generated SECRET_KEY (32+ characters)
- Store credentials in secure environment variable management (AWS Secrets Manager, Azure Key Vault, etc.)
- Enable HTTPS/TLS for all API endpoints
- Implement rate limiting on authentication endpoints
- Regular security audits and dependency updates

## Authentication

- JWT-based authentication with 30-minute token expiration
- Bcrypt password hashing with automatic salt generation
- Protected endpoints require valid JWT token

## Data Security

- SQL injection prevention via SQLAlchemy ORM
- Input validation using Pydantic schemas
- CORS configured for specific origins only

## Recommendations for Production

1. Enable HTTPS only
2. Implement API rate limiting
3. Add request logging and monitoring
4. Regular dependency updates (`pip-audit`)
5. Database connection pooling
6. Implement refresh tokens
7. Add 2FA for sensitive operations
