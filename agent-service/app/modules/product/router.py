from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.infra.database import get_session

from .schemas import ProductResponse
from .service import ProductService

router = APIRouter(prefix="/api/v1/products", tags=["产品管理的相关接口"])


# 通过依赖注入 Service，后续就可以方便的使用 service，不需要一直依赖注入 session 了
def get_product_service(session: AsyncSession = Depends(get_session)):  # noqa: B008
    service = ProductService(session)
    yield service


@router.get("", response_model=list[ProductResponse])
async def list_products(
    category: str | None = None,
    service: ProductService = Depends(get_product_service),  # noqa: B008
):
    products = await service.list_products(category)
    return products
