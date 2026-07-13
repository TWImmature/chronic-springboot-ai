from dataclasses import dataclass
from datetime import date
from typing import Optional

@dataclass
class HealthRecord:
    """健康记录类"""
    id: Optional[int] = None           # 主键标识
    patient_id: Optional[int] = None   # 逻辑关联的患者
    record_date: Optional[date] = None  # 记录日期
    create_time: Optional[date] = None  # 记录创建时间
    update_time: Optional[date] = None  # 最后更新时间
    remark: Optional[str] = None      # 备注信息

