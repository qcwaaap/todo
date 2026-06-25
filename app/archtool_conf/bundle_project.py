import pathlib

from archtool.dependency_injector import DependencyInjector
from fastapi import FastAPI
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.pool import StaticPool

from web_fractal.building_utils import import_all_models, initialize_controllers_api
from web_fractal.db import Base

import app.config as settings
from app.archtool_conf.custom_layers import APPS, app_layers

BACKEND_ROOT = pathlib.Path(__file__).resolve().parents[2]


def init_deps(injector: DependencyInjector) -> AsyncEngine:
    # SQLite needs StaticPool + check_same_thread=False for aiosqlite
    connect_args = {}
    poolclass = None
    if "sqlite" in settings.SQLALCHEMY_DATABASE_URI_ASYNC:
        connect_args = {"check_same_thread": False}
        poolclass = StaticPool

    kwargs = dict(echo=False, connect_args=connect_args)
    if poolclass:
        kwargs["poolclass"] = poolclass

    engine = create_async_engine(settings.SQLALCHEMY_DATABASE_URI_ASYNC, **kwargs)
    session_maker = async_sessionmaker(
        bind=engine, class_=AsyncSession, expire_on_commit=False
    )

    injector.register(key=AsyncEngine, value=engine, inject_into=False)
    injector.register(key=async_sessionmaker, value=session_maker, inject_into=False)
    return engine


async def create_tables(engine: AsyncEngine) -> None:
    """Create all tables if they don't exist (dev convenience, use Alembic in prod)."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


def bundle(app: FastAPI) -> tuple[DependencyInjector, AsyncEngine]:
    injector = DependencyInjector(
        modules_list=APPS,
        layers=app_layers,
        project_root=BACKEND_ROOT,
    )

    engine = init_deps(injector)

    import_all_models(Base=Base)

    injector.inject()

    initialize_controllers_api(injector=injector, app=app)

    return injector, engine
