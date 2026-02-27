

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-595b5fc39b32499c8a508246a8fd69d1-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzIxNzMzOTEsInAiOnsicm9hIjp7Im5zIjpbIjAxOWM5ZGMzLWRhMDEtNzg2OS04MjRjLTg4NjMzYjYwMjMyZSJdfSwicnciOnsibnMiOlsiMDE5YzlkYzMtZGEwMS03ODY5LTgyNGMtODg2MzNiNjAyMzJlIl19fSwicmlkIjoiMjU0ZDVlMTMtYzA4Ny00ZWQ5LWJlOGEtN2IxNzQzNWI0MzgxIn0._CoqawNxYJ4sFA7P9v1vucCiIkYnfA2CQlBGphFKdgHSTceyon4ktUHw72zwjgS0fVYVDRUuNAVKf7-SVQrkAQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

