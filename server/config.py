import os

class Config:
    SQLALCHEMY_DATABASE_URI = (
        "postgresql+psycopg2://postgres:password@localhost:5432/accodyn"
    )
SQLALCHEMY_TRACK_MODIFICATIONS = False