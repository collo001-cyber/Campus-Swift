import os
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(BASE_DIR, 'campusswift.db')
SECRET_KEY = os.environ.get('CAMPUSSWIFT_SECRET', 'dev-secret-key')
