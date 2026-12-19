"""FastAPI application factory and entry point."""

from fastapi import FastAPI

from shiva_ai import __version__
from shiva_ai.api.routes import build_router
from shiva_ai.config import Settings
from shiva_ai.core.engine import ShivaCore
from shiva_ai.core.store import TaskStore


def create_app(settings: Settings | None = None) -> FastAPI:
    resolved = settings or Settings.from_env()
    store = TaskStore(resolved.database_path)
    core = ShivaCore(store)

    app = FastAPI(
        title="Shiva AI",
        summary="Shiva AI — Infinity World personal assistant core",
        version=__version__,
    )
    app.state.shiva_core = core
    app.include_router(build_router(core))

    @app.get("/health")
    def health() -> dict:
        return {
            "status": "ok",
            "product": "Shiva AI",
            "ecosystem": "Infinity World",
            "core": "Shiva Core",
            "version": __version__,
            "environment": resolved.app_env,
        }

    return app


app = create_app()
