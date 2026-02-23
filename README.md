# 🚀 Production-Ready Flask Application Deployment

## 📋 Prerequisites
- Docker and Docker Compose installed
- Python 3.11+ (for local development)
- Git

## 🛠️ Quick Start Commands

### 1. Development Environment

```bash
# Navigate to project directory
cd "week-11production ready Application Deployment"

# Start development environment
docker-compose -f docker/docker-compose.yml up -d

# View logs
docker-compose -f docker/docker-compose.yml logs -f

# Stop services
docker-compose -f docker/docker-compose.yml down
```

### 2. Production Environment

```bash
# Create environment file
cp .env.example .env
# Edit .env with your production values

# Start production environment
docker-compose -f docker/docker-compose.prod.yml up -d

# View logs
docker-compose -f docker/docker-compose.prod.yml logs -f

# Stop services
docker-compose -f docker/docker-compose.prod.yml down
```

### 3. Local Development (without Docker)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set environment variables
export FLASK_ENV=development
export DATABASE_URL=sqlite:///dev.db
export SECRET_KEY=your-secret-key

# Initialize database
flask db init
flask db migrate -m "Initial migration"
flask db upgrade

# Run application
python -m flask run --host=0.0.0.0 --port=8000
```

## 🌐 Access Points

### Development Environment
- **Application**: http://localhost:8000
- **API Health**: http://localhost:8000/health
- **API Metrics**: http://localhost:8000/metrics
- **Database Admin**: http://localhost:8080 (Adminer)

### Production Environment
- **Application**: https://your-domain.com
- **API Health**: https://your-domain.com/health
- **API Metrics**: https://your-domain.com/metrics
- **Grafana Dashboard**: http://localhost:3000
- **Prometheus**: http://localhost:9090

## 📊 API Endpoints

### User Management
- `GET /api/users` - List all users (with pagination)
- `POST /api/users` - Create new user
- `GET /api/users/<id>` - Get specific user
- `PUT /api/users/<id>` - Update user
- `DELETE /api/users/<id>` - Delete user

### System
- `GET /health` - Health check endpoint
- `GET /metrics` - Prometheus metrics
- `GET /` - Application info

### Audit
- `GET /api/audit-logs` - View audit logs

## 🔧 Environment Configuration

### Required Environment Variables

```bash
# Application
FLASK_ENV=development|production|testing
SECRET_KEY=your-secret-key-here
APP_VERSION=1.0.0

# Database
DATABASE_URL=postgresql://user:pass@host:5432/dbname
DB_USER=postgres
DB_PASSWORD=your-db-password
DB_NAME=myapp

# Redis
REDIS_URL=redis://localhost:6379/0
REDIS_PASSWORD=your-redis-password

# Security
JWT_SECRET_KEY=your-jwt-secret-key
CORS_ORIGINS=http://localhost:3000,https://yourdomain.com

# Monitoring
GRAFANA_PASSWORD=your-grafana-password
SENTRY_DSN=your-sentry-dsn
```

## 🚀 Deployment Steps

### 1. Setup Environment
```bash
# Clone repository
git clone <repository-url>
cd week-11production-ready-deployment

# Configure environment
cp .env.example .env
# Edit .env with your values
```

### 2. Deploy to Production
```bash
# Build and start production services
docker-compose -f docker/docker-compose.prod.yml up -d --build

# Run database migrations
docker-compose -f docker/docker-compose.prod.yml exec web flask db upgrade

# Create initial data (optional)
docker-compose -f docker/docker-compose.prod.yml exec web python -c "
from src.app import create_app, db
from src.models import User
app = create_app('production')
with app.app_context():
    user = User(username='admin', email='admin@example.com')
    db.session.add(user)
    db.session.commit()
"
```

### 3. Verify Deployment
```bash
# Check service status
docker-compose -f docker/docker-compose.prod.yml ps

# Check health endpoint
curl http://localhost:8000/health

# View application logs
docker-compose -f docker/docker-compose.prod.yml logs web
```

## 🔍 Monitoring and Logging

### Prometheus Metrics
- Request count by endpoint
- Request duration histogram
- Database connection pool metrics
- Redis connection status

### Grafana Dashboard
Access at http://localhost:3000
- Default credentials: admin / (your GRAFANA_PASSWORD)
- Pre-configured dashboards for application metrics

### Log Locations
- Application logs: Docker container logs
- Nginx logs: `/var/log/nginx/`
- Database logs: PostgreSQL container logs

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific test file
pytest tests/test_api.py

# Run with verbose output
pytest -v
```

## 🔒 Security Features

- Rate limiting (10 requests/second for API)
- CORS configuration
- Security headers (HSTS, XSS protection, etc.)
- SSL/TLS termination via Nginx
- Audit logging for all actions
- Non-root Docker user
- Environment variable management

## 📈 Performance Optimization

- Redis caching for frequently accessed data
- Database connection pooling
- Gunicorn WSGI server with multiple workers
- Nginx static file serving
- Gzip compression
- HTTP/2 support

## 🔄 CI/CD Pipeline

The GitHub Actions workflow (`.github/workflows/ci.yml`) includes:
- Code quality checks (black, isort, flake8, mypy)
- Automated testing with coverage
- Security scanning (safety, bandit)
- Docker image building and testing
- Deployment to staging/production

## 🛠️ Troubleshooting

### Common Issues

1. **Database Connection Error**
   ```bash
   # Check database status
   docker-compose -f docker/docker-compose.prod.yml exec db pg_isready
   
   # View database logs
   docker-compose -f docker/docker-compose.prod.yml logs db
   ```

2. **Redis Connection Error**
   ```bash
   # Check Redis status
   docker-compose -f docker/docker-compose.prod.yml exec redis redis-cli ping
   
   # View Redis logs
   docker-compose -f docker/docker-compose.prod.yml logs redis
   ```

3. **Application Won't Start**
   ```bash
   # Check application logs
   docker-compose -f docker/docker-compose.prod.yml logs web
   
   # Check environment variables
   docker-compose -f docker/docker-compose.prod.yml exec web env | grep FLASK
   ```

### Health Check
```bash
# Comprehensive health check
curl -f http://localhost:8000/health || echo "Health check failed"
```

## 📚 Additional Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Docker Documentation](https://docs.docker.com/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Redis Documentation](https://redis.io/documentation)
- [Prometheus Documentation](https://prometheus.io/docs/)
- [Grafana Documentation](https://grafana.com/docs/)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and ensure they pass
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.
