from . import DevelopmentConfig

# Development-specific overrides
class Config(DevelopmentConfig):
    """Extended development configuration"""
    
    # Enable debug features
    DEBUG_TB_ENABLED = True
    DEBUG_TB_INTERCEPT_REDIRECTS = False
    
    # Development database
    SQLALCHEMY_DATABASE_URI = 'sqlite:///dev.db'
    
    # Development Redis
    REDIS_URL = 'redis://localhost:6379/0'
    
    # Development logging
    LOG_LEVEL = 'DEBUG'
    LOG_TO_STDOUT = True
    
    # Development security (relaxed)
    WTF_CSRF_ENABLED = False
    SESSION_COOKIE_SECURE = False
    
    # Development CORS (allow all)
    CORS_ORIGINS = ['*']
