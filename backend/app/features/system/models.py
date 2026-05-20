from sqlalchemy import Column, Integer, Float, DateTime
from datetime import datetime
from app.database import Base

class SystemMetricHistory(Base):
    __tablename__ = "system_metric_history"

    id = Column(Integer, primary_key=True, index=True) # 👈 Fixed 'primaryKey' to 'primary_key'
    cpu_usage = Column(Float, nullable=False)
    memory_usage = Column(Float, nullable=False)
    network_throughput_mb = Column(Float, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow)
