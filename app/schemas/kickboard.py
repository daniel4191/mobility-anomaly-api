from pydantic import BaseModel
from datetime import datetime

# 킥보드가 서버로 보낼 데이터의 형태를 정의합니다.
class KickboardStatus(BaseModel):
    device_id: str
    timestamp: datetime
    latitude: float
    longitude: float
    speed_kmh: float
    battery_percent: float
    shock_level: float