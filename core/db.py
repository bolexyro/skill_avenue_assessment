from sqlmodel import SQLModel, create_engine

from core.config import settings
from core.models import User

engine = create_engine(settings.database_url, echo=False)
SQLModel.metadata.create_all(engine)
