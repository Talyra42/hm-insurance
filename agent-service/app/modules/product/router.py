from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.infra.database import get_session

from .schemas import ProductResponse
from .service import ProductService

router = APIRouter(prefix="/api/v1/products", tags=["产品管理的相关接口"])


@router.get("", response_model=list[ProductResponse])
async def list_products(
    category: str | None = None,
    session: AsyncSession = Depends(get_session),  # noqa: B008 依赖注入
):
    # 创建 service 并执行查询
    service = ProductService(session)
    products = await service.list_products(category)
    return products
