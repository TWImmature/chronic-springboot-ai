from datetime import datetime, time
from dataclasses import dataclass
from typing import Optional


@dataclass
class DietRecord:
    """饮食记录类"""
    id: Optional[int] = None  # 主键标识
    health_record_id: Optional[int] = None  # 逻辑关联主记录表
    content: Optional[str] = None  # 饮食描述
    meal_time: Optional[time] = None  # 饮食时间
    create_time: Optional[datetime] = None  # 创建时间