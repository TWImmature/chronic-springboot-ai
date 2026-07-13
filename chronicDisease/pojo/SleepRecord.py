from datetime import datetime
from dataclasses import dataclass, field
from decimal import Decimal
from typing import Optional


@dataclass
class SleepRecord:
    """睡眠记录类"""
    id: Optional[int] = None  # 主键标识
    health_record_id: Optional[int] = None  # 逻辑关联主记录表
    sleep_start: Optional[datetime] = None  # 入睡时间
    sleep_end: Optional[datetime] = None  # 起床时间
    quality: Optional[int] = None  # 睡眠质量 -3(差) ~ 3(佳)
    duration_hours: Optional[Decimal] = None  # 实际睡眠时间 特殊情况时需要记录的实际睡眠时间（小时）
    awake_count: Optional[int] = None  # 夜间醒来次数
    other_content: Optional[str] = None  # 拓展描述
    create_time: Optional[datetime] = None  # 记录创建时间

    # 计算睡眠时间
    @property
    def calculated_duration_hours(self) -> Optional[Decimal]:
        if self.duration_hours is not None:
            return self.duration_hours

        if self.sleep_start is None or self.sleep_end is None:
            return None

        # 计算时间差（小时）
        duration = (self.sleep_end - self.sleep_start).total_seconds() / 3600
        return Decimal(str(round(duration, 2)))