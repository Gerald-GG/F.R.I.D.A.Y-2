from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.features.system.models import SystemMetricHistory
import psutil

# ⚠️ Changed prefix from "/system" to "/api/v1/system" to bypass main.py mapping discrepancies
router = APIRouter(prefix="/api/v1/system", tags=["System Telemetry"])

@router.get("/status")
async def get_current_status(db: AsyncSession = Depends(get_db)):
    cpu = psutil.cpu_percent(interval=None)
    ram = psutil.virtual_memory().percent
    net = (psutil.net_io_counters().bytes_sent + psutil.net_io_counters().bytes_recv) / (1024 * 1024)
    
    # Log snapshot directly to local DB storage
    metric_entry = SystemMetricHistory(
        cpu_usage=cpu, 
        memory_usage=ram, 
        network_throughput_mb=net
    )
    db.add(metric_entry)
    await db.commit()
    
    return {
        "cpu_usage": cpu,
        "memory_usage": ram,
        "network_io": round(net, 2),
        "skills": {"voice": True, "weather": True, "news": True, "time": True, "jokes": True, "system": True}
    }
