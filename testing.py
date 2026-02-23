from . import TestingConfig

# Testing-specific overrides
class Config(TestingConfig):
    """Extended testing configuration"""
    
    # Testing database
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    
    # Testing Redis (use separate database)
    REDIS_URL = 'redis://localhost:6379/15'
    
    # Testing logging (minimal)
    LOG_LEVEL = 'ERROR'
    LOG_TO_STDOUT = False
    LOG_FILE = None
    
    # Testing security (disabled)
    WTF_CSRF_ENABLED = False
    SECRET_KEY = 'test-secret-key'
    JWT_SECRET_KEY = 'test-jwt-secret-key'
    
    # Testing performance
    SQLALCHEMY_ENGINE_OPTIONS = {
        'pool_size': 1,
        'pool_recycle': 1,
        'pool_pre_ping': False,
        'max_overflow': 0
    }
    
    # Testing features
    FEATURE_FLAGS = {
        'NEW_UI': True,
        'ADVANCED_SEARCH': True,
        'ANALYTICS': False
    }
