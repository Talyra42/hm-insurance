from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .models import Product


class ProductRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def query_by_category(self, category: str | None) -> list[Product]:
        # 动态条件查询，产品必须激活
        conditions = [Product.status == "active"]

        # 如果查询不为空，才进行分类查询
        if category:
            conditions.append(Product.category == category)

        result = await self.session.execute(
            select(Product).where(*conditions).order_by(Product.id.asc())
        )

        return list(result.scalars().all())
