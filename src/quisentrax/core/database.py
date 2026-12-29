from sqlmodel import create_engine

from quisentrax.core.config import Settings

settings = Settings()
engine = create_engine(settings.database_url, echo=settings.debug)

