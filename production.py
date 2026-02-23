from . import ProductionConfig
import os

# Production-specific overrides
class Config(ProductionConfig):
    """Extended production configuration"""
    
    # Production database (from environment)
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL')
    
    # Production Redis (from environment)
    REDIS_URL = os.environ.get('REDIS_URL')
    
    # Production logging
    LOG_LEVEL = 'WARNING'
    LOG_FILE = '/var/log/app/app.log'
    LOG_TO_STDOUT = True
    
    # Production security
    SECRET_KEY = os.environ.get('SECRET_KEY')
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY')
    
    # Production CORS (restrict to specific domains)
    CORS_ORIGINS = os.environ.get('CORS_ORIGINS', '').split(',') if os.environ.get('CORS_ORIGINS') else []
    
    # Production performance
    SQLALCHEMY_ENGINE_OPTIONS = {
        'pool_size': 20,
        'pool_recycle': 3600,
        'pool_pre_ping': True,
        'max_overflow': 30,
        'pool_timeout': 30,
        'echo': False
    }
    
    # Production monitoring
    SENTRY_DSN = os.environ.get('SENTRY_DSN')
    
    # Production features
    FEATURE_FLAGS = {
        'NEW_UI': os.environ.get('FEATURE_NEW_UI', 'false').lower() == 'true',
        'ADVANCED_SEARCH': os.environ.get('FEATURE_ADVANCED_SEARCH', 'true').lower() == 'true',
        'ANALYTICS': os.environ.get('FEATURE_ANALYTICS', 'true').lower() == 'true'
    }
