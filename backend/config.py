import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'liangcang_secret_key_2024'
    
    # PostgreSQL配置
    DB_CONFIG = {
        'host': os.environ.get('DB_HOST') or 'localhost',
        'database': os.environ.get('DB_NAME') or 'liangcang',
        'user': os.environ.get('DB_USER') or 'postgres',
        'password': os.environ.get('DB_PASSWORD') or 'postgres',
        'port': os.environ.get('DB_PORT') or '5432'
    }
    
    # JWT配置
    JWT_EXPIRATION_DAYS = 7
    
    # 分页配置
    DEFAULT_PAGE_SIZE = 20
    MAX_PAGE_SIZE = 100

class DevelopmentConfig(Config):
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False

class TestingConfig(Config):
    DEBUG = True
    TESTING = True
    DB_CONFIG = {
        'host': 'localhost',
        'database': 'liangcang_test',
        'user': 'postgres',
        'password': 'postgres',
        'port': '5432'
    }

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
