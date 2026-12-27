# what_to_watch/settings.py
import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / '.env')


class Config(object):
    SECRET_KEY = os.getenv('SECRET_KEY')
    if not SECRET_KEY:
        raise RuntimeError('SECRET_KEY не найден')
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{BASE_DIR /
                                           'instance' /
                                           'db.sqlite3'
                                           }"
