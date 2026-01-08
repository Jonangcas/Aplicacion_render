import os

SECRET_KEY = 'A0Zr98j/3yX R~XHH!jmN]LWX/,?RT'
PWD = os.path.abspath(os.curdir)

DEBUG = True # En despliegue esto pasa a FALSE
#SQLALCHEMY_DATABASE_URI = 'sqlite:///{}/dbase.db'.format(PWD)
#SQLALCHEMY_TRACK_MODIFICATIONS = False

# Ejemplo basico de postgresql
# Comparalo con ejemplo de Mysql
SQLALCHEMY_DATABASE_URI= 'postgresql://db_ejemplo_jwbx_user:CiAeHsMVQVsIBEqLYeyKRwpAhKziIiVI@dpg-d5fllhs9c44c738md1m0-a.oregon-postgres.render.com/db_ejemplo_jwbx'
SQLALCHEMY_TRACK_MODIFICATIONS=False

