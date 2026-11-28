import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from app.database import init_db
from app.routes import auth, profile, assessment, analysis, roadmap, dashboard
from app.core.config import settings


def create_app() -> FastAPI:
    app = FastAPI(
        title="SkillMap AI API",
        description="Intelligent Career Guidance & Personalized Skill Development Platform",
        version="1.0.0",
        docs_url="/docs",
        redoc_url="/redoc",
    )

    # Allow all origins for seamless development and hackathon demos
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Include REST API routers
    app.include_router(auth.router)
    app.include_router(profile.router)
    app.include_router(assessment.router)
    app.include_router(analysis.router)
    app.include_router(roadmap.router)
    app.include_router(dashboard.router)

    @app.on_event("startup")
    def startup():
        init_db()

    @app.get("/health")
    def health():
        return {"status": "healthy"}

    # Determine frontend build directory
    base_dir = os.path.dirname(os.path.abspath(__file__))
    frontend_dist = os.path.abspath(os.path.join(base_dir, "../../frontend/dist"))
    if not os.path.exists(frontend_dist):
        frontend_dist = os.path.abspath("frontend/dist")

    if os.path.exists(frontend_dist):
        assets_dir = os.path.join(frontend_dist, "assets")
        if os.path.exists(assets_dir):
            app.mount("/assets", StaticFiles(directory=assets_dir), name="assets")

        @app.get("/{full_path:path}")
        async def serve_spa(full_path: str):
            if full_path.startswith(("api", "docs", "openapi.json", "redoc", "health")):
                return {"detail": "Not Found"}
            index_file = os.path.join(frontend_dist, "index.html")
            if os.path.exists(index_file):
                return FileResponse(index_file)
            return {"app": "SkillMap AI", "status": "running", "docs": "/docs"}

    return app


app = create_app()
