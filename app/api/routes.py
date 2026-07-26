from fastapi import APIRouter

from app.api.health import router as health_router
from app.schemas.request import TransformRequest
from app.schemas.response import TransformResponse
from app.services.transformer import transform_text

router = APIRouter()
router.include_router(health_router)


@router.post("/transform", response_model=TransformResponse)
async def transform(payload: TransformRequest) -> TransformResponse:
    transformed = transform_text(payload.message)
    return TransformResponse(
        instagram=transformed,
        facebook=transformed,
        linkedin=transformed,
        x=transformed,
        reddit=transformed,
        threads=transformed,
    )

