class Config(object):
    SECRET_KEY = 'clave_secreta_pizzeria'
    SESSION_COOKIE_SECURE = False

class DevelopmentConfig(Config):
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:root@127.0.0.1/examenpizzas'
    SQLALCHEMY_TRACK_MODIFICATIONS = False