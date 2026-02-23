@echo off
echo 🚀 Starting Production-Ready Flask Application...
echo.

echo 📁 Changing to project directory...
cd /d "%~dp0"

echo 🔧 Setting up environment...
if not exist .env (
    echo 📝 Creating .env file from template...
    copy .env.example .env
    echo ✏️  Please edit .env file with your configuration
)

echo 🐳 Starting Docker containers...
docker-compose -f docker/docker-compose.yml up -d

echo ⏳ Waiting for services to start...
timeout /t 10 /nobreak >nul

echo 🔍 Checking service status...
docker-compose -f docker/docker-compose.yml ps

echo.
echo ✅ Services started successfully!
echo.
echo 🌐 Access points:
echo    Application: http://localhost:8000
echo    Health Check: http://localhost:8000/health
echo    API Metrics: http://localhost:8000/metrics
echo    Database Admin: http://localhost:8080
echo.
echo 📋 Useful commands:
echo    View logs: docker-compose -f docker/docker-compose.yml logs -f
echo    Stop services: docker-compose -f docker/docker-compose.yml down
echo    Restart services: docker-compose -f docker/docker-compose.yml restart
echo.
pause
