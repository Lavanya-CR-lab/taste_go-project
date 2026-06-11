"""
Application configuration.
"""

import os
from pathlib import Path
import pymysql


def load_env():
    env_path = Path(__file__).resolve().parent / ".env"

    if env_path.exists():
        with open(env_path) as f:
            for line in f:
                line = line.strip()

                if line and not line.startswith("#") and "=" in line:
                    key, _, value = line.partition("=")
                    os.environ.setdefault(
                        key.strip(),
                        value.strip().strip('"').strip("'")
                    )


load_env()


class Config:
    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "dev-secret-key"
    )

    DEBUG = True

    # Database Configuration
    DB_HOST = "localhost"
    DB_PORT = 3306
    DB_USER = "root"
    DB_PASSWORD = "lavanya@cr12"
    DB_NAME = "tastego"


def get_connection(config):

    return pymysql.connect(
        host=config["DB_HOST"],
        port=int(config["DB_PORT"]),
        user=config["DB_USER"],
        password=config["DB_PASSWORD"],
        database=config["DB_NAME"],
        cursorclass=pymysql.cursors.DictCursor,
        autocommit=False,
    )