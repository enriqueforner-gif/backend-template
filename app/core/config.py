import os

DB_ENGINE = os.getenv("DB_ENGINE", "sqlite")

DATABASES = {
    "sqlite": f"sqlite:///{os.getenv('SQLITE_PATH')}",
    "postgres": f"postgresql://{os.getenv('POSTGRES_USER')}:{os.getenv('POSTGRES_PASSWORD')}@postgres/{os.getenv('POSTGRES_DB')}",
    "mysql": f"mysql+pymysql://root:{os.getenv('MYSQL_ROOT_PASSWORD')}@mysql/{os.getenv('MYSQL_DATABASE')}"
}

DATABASE_URL = DATABASES[DB_ENGINE]
