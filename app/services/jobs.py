from __future__ import annotations

from typing import Optional

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.job import Job, JobStatus
from app.schemas.job import JobCreate, JobProviderUpdate, ProviderJobStatus


async def create_job(session: AsyncSession, data: JobCreate) -> Job:
    job = Job(
        source_url=str(data.source_url),
        operation=data.operation,
        status=JobStatus.pending,
    )
    session.add(job)
    await session.flush()

    job.status = JobStatus.running
    await session.commit()
    await session.refresh(job)
    return job


async def get_job(session: AsyncSession, job_id: str) -> Optional[Job]:
    result = await session.execute(select(Job).where(Job.id == job_id))
    return result.scalar_one_or_none()


async def update_job_from_provider(session: AsyncSession, data: JobProviderUpdate) -> Optional[Job]:
    result = await session.execute(select(Job).where(Job.id == data.job_id))
    job = result.scalar_one_or_none()
    if job is None:
        return None

    if job.status not in {JobStatus.pending, JobStatus.running}:
        return job

    new_status = JobStatus(data.status.value)
    job.status = new_status

    if data.status == ProviderJobStatus.completed:
        job.output_url = str(data.output_url) if data.output_url else job.output_url
        job.error_message = None
    else:
        job.error_message = data.error_message or "Unknown error"
        job.output_url = str(data.output_url) if data.output_url else None

    await session.commit()
    await session.refresh(job)
    return job
