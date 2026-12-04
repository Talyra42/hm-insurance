from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI

from app.core.config import settings
from app.core.logging import configure_logging, get_logger
from app.modules.product.router import router as product_router

# 日志配置
configure_logging(settings.logging.level)

# 获取日志记录器
logger = get_logger(__name__)


# 初始化生命周期 Hook
@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info(f"【{settings.app.name}】应用启动中...")
    from app.infra.database import check_database, close_database

    try:
        await check_database()
        yield
    finally:
        logger.info("应用关闭中... ")
        await close_database()


# 初始化 FastAPI
app = FastAPI(
    title=settings.app.name,
    debug=settings.app.debug,
    lifespan=lifespan,
)

# 导入路由
app.include_router(product_router)


# 测试结构 健康检查
@app.get("/healthy", summary="健康测试接口")
async def healthy():
    logger.info("健康检测接口调用。")
    return {"status": "ok"}


# 启动
if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host=settings.app.host,
        port=settings.app.port,
        reload=True,
    )
