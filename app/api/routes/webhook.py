from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db_session
from app.core.security import require_provider_token
from app.schemas.job import JobProviderUpdate, JobRead
from app.services import jobs as jobs_service

router = APIRouter(prefix="/webhook", tags=["webhook"])


@router.post("/provider", response_model=JobRead)
async def provider_webhook(
    payload: JobProviderUpdate,
    _: None = Depends(require_provider_token),
    session: AsyncSession = Depends(get_db_session),
) -> JobRead:
    job = await jobs_service.update_job_from_provider(session, payload)
    if job is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Job not found")
    return JobRead.model_validate(job)
