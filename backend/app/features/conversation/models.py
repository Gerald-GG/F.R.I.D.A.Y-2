from sqlalchemy import Column, Integer, String, Text, Float, DateTime
from datetime import datetime
from app.database import Base

class ConversationLog(Base):
    __tablename__ = "conversations"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    sender = Column(String, nullable=False) # "user" or "friday"
    message = Column(Text, nullable=False)
    intent_matched = Column(String, nullable=True)
    confidence_score = Column(Float, nullable=True)
