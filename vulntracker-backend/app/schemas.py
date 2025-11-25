from pydantic import BaseModel, HttpUrl
from typing import Optional
from datetime import datetime
from enum import Enum


class SeverityEnum(str, Enum):
    critical = "Critical"
    high = "High"
    medium = "Medium"
    low = "Low"
    
class StatusEnum(str, Enum):
    open = "Open"
    in_progress = "In Progess"
    closed = "Closed"

class VulnerabilityBase(BaseModel):
    title: str
    cwe: Optional[str] = None
    severity: SeverityEnum
    status: StatusEnum
    affected_url: Optional[HttpUrl] = None

class VulnerabilityCreate(VulnerabilityBase):
    pass

class VulnerabilityUpdate(BaseModel):
    title: Optional[str] = None
    cwe: Optional[str] = None
    severity: Optional[SeverityEnum] = None
    status: Optional[StatusEnum] = None
    affected_url: Optional[HttpUrl] = None

class Vulnerability(VulnerabilityBase):
    id: int
    created_at: datetime
    updated_at: datetime


