from datetime import date
from dataclasses import dataclass
from decimal import Decimal
from typing import Optional


@dataclass
class BodyMeasurement:
    """身体测量类"""
    id: Optional[int] = None  # 主键标识
    health_record_id: Optional[int] = None  # 逻辑关联主记录表
    height: Optional[Decimal] = None  # 身高 cm
    weight: Optional[Decimal] = None  # 体重 kg
    waist: Optional[Decimal] = None  # 腰围 cm
    temperature: Optional[Decimal] = None  # 体温 ℃
    create_time: Optional[date] = None  # 记录创建时间
