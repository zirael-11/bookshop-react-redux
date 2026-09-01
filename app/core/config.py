from typing import Optional
from pydantic import Field,PostgresDsn, field_validator
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    #App
    app_name: str = Field("Book shop")
    debug: bool = True
    testing: bool = False

    #Database
    postgres_host: str
    postgres_port: int = Field(5432)
    postgres_user: str
    postgres_password: str
    postgres_db: str

    #TEST Database
    test_postgres_host: str
    test_postgres_port: int = Field(5432)
    test_postgres_user: str
    test_postgres_password: str
    test_postgres_db: str

    database_url: Optional[PostgresDsn] = None

    @field_validator("database_url", mode="before")
    @classmethod
    def assembly_database_url(cls, v:Optional[str], info):
        if v:
            return PostgresDsn(v)
        #DSN для тестовой базы
        if info.data.get("testing"):
            return PostgresDsn.build(
                scheme="postgresql+psycopg2",
                username=info.data.get("test_postgres_user"),
                password=info.data.get("test_postgres_password"),
                host=info.data.get("test_postgres_host"),
                port=info.data.get("test_postgres_port"),
                path=info.data.get("test_postgres_db")
            )
        return PostgresDsn.build(
            scheme="postgresql+asyncpg",
            username=info.data.get("postgres_user"),
            password=info.data.get("postgres_password"),
            host=info.data.get("postgres_host"),
            port=info.data.get("postgres_port"),
            path=info.data.get("postgres_db")
        )

settings = Settings()