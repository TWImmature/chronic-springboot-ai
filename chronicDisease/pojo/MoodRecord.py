from datetime import datetime, time
from dataclasses import dataclass
from typing import Optional


@dataclass
class MoodRecord:
    """心情记录类"""
    id: Optional[int] = None  # 主键标识
    health_record_id: Optional[int] = None  # 逻辑关联主记录表
    score: Optional[int] = None  # 心情评分 -3(差) ~ 3(佳)
    description: Optional[str] = None  # 心情描述
    description_time: Optional[time] = None  # 心情描述时间
    create_time: Optional[datetime] = None  # 记录创建时间