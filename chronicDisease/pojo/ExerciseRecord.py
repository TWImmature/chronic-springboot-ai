from datetime import datetime, time
from dataclasses import dataclass
from typing import Optional


@dataclass
class ExerciseRecord:
    """运动记录类"""
    id: Optional[int] = None  # 主键标识
    health_record_id: Optional[int] = None  # 逻辑关联主记录表
    exercise_type: Optional[str] = None  # 运动类型
    duration_minutes: Optional[int] = None  # 运动时长 分钟
    intensity: Optional[int] = None  # 运动强度 1(低) ~ 5(高)
    description: Optional[str] = None  # 运动描述
    exercise_time: Optional[time] = None  # 运动时间
    create_time: Optional[datetime] = None  # 记录创建时间