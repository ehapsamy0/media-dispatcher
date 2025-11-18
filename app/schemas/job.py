from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import AnyUrl, BaseModel, ConfigDict, Field

from app.models.job import JobStatus


class JobCreate(BaseModel):
    source_url: AnyUrl = Field(..., description="Input media location")
    operation: str = Field(..., min_length=1, max_length=100)


class JobRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    status: JobStatus
    source_url: AnyUrl
    operation: str
    output_url: Optional[AnyUrl] = None
    error_message: Optional[str] = None
    created_at: datetime
    updated_at: datetime


class ProviderJobStatus(str, Enum):
    completed = "completed"
    failed = "failed"


class JobProviderUpdate(BaseModel):
    job_id: str
    status: ProviderJobStatus
    output_url: Optional[AnyUrl] = None
    error_message: Optional[str] = None
